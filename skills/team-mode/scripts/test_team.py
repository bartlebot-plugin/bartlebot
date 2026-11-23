#!/usr/bin/env python3
"""Tests for team.py. Standard library only. Run: python3 -I -B test_team.py

Every test builds a fictional firm in a temporary folder; nothing outside it is touched.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM = os.path.join(HERE, "team.py")

PROFILE = """---
name: {name}
initials: {initials}
email: {email}
firm_role: {firm_role}
away_until: {away}
inbox_folder: C:/Users/x/BartleBot Inbox
---

| Case | Role |
|---|---|
{rows}
"""


def run(*args, ok=(0,)):
    r = subprocess.run([sys.executable, "-I", "-B", TEAM] + list(args), capture_output=True, text=True)
    if r.returncode not in ok:
        raise AssertionError("exit %s: %s %s" % (r.returncode, r.stdout, r.stderr))
    return r


class TeamTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "_system", "users"))
        with open(os.path.join(self.root, "_system", "firm-settings.md"), "w") as f:
            f.write("---\nteam:\n  mode: team\n---\n")
        for case in ("Smith-v-Acme", "Roe-v-Widget"):
            os.makedirs(os.path.join(self.root, case))
            open(os.path.join(self.root, case, "00-master-summary.md"), "w").close()
        self.profile("Jane Roe", "JR", "jane@example.com", "firm-manager",
                     "| Smith-v-Acme | manager |\n| Roe-v-Widget | manager |")
        self.profile("John Doe", "JD", "John@Example.com", "none",
                     "| Smith-v-Acme | backup |\n| Roe-v-Widget | subscriber |")

    def tearDown(self):
        self.tmp.cleanup()

    def profile(self, name, initials, email, firm_role, rows, away=""):
        with open(os.path.join(self.root, "_system", "users", initials + ".md"), "w") as f:
            f.write(PROFILE.format(name=name, initials=initials, email=email, firm_role=firm_role, rows=rows, away=away))

    def queue_item(self, case, name="2026-11-20_0900_JD_chronology_new-row.md"):
        q = os.path.join(self.root, case, "_queue")
        os.makedirs(q, exist_ok=True)
        with open(os.path.join(q, name), "w") as f:
            f.write("---\nsuggested_by: John Doe (JD)\ntype: chronology\ntarget_file: 02-chronology.md\n---\n\n## Proposed change\nrow\n")
        return name

    # --- queue-move --to ignored -------------------------------------------------
    def test_queue_move_to_ignored_from_pending(self):
        name = self.queue_item("Smith-v-Acme")
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", "ignored",
            "--note", "ignored by JR on 2026-11-23")
        dest = os.path.join(self.root, "Smith-v-Acme", "_queue", "_ignored", name)
        self.assertTrue(os.path.isfile(dest))
        text = open(dest).read()
        self.assertIn("## Manager decision", text)
        self.assertIn("ignored by JR on 2026-11-23", text)
        self.assertEqual(json.loads(run("queue-list", self.root, "--case", "Smith-v-Acme").stdout), [])

    def test_queue_move_decides_a_flagged_item(self):
        name = self.queue_item("Smith-v-Acme")
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", "flagged", "--note", "replaces text")
        for to in ("ignored",):
            run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", to)
        q = os.path.join(self.root, "Smith-v-Acme", "_queue")
        self.assertFalse(os.path.exists(os.path.join(q, "_flagged", name)))
        self.assertTrue(os.path.isfile(os.path.join(q, "_ignored", name)))

    def test_queue_move_flagged_to_applied(self):
        name = self.queue_item("Smith-v-Acme")
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", "flagged")
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", "applied")
        self.assertTrue(os.path.isfile(os.path.join(self.root, "Smith-v-Acme", "_queue", "_applied", name)))

    def test_queue_move_missing_file(self):
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", "nope.md", "--to", "ignored", ok=(4,))

    # --- _ignored is enumerated with _applied and _flagged -------------------------
    def test_queue_folders_include_ignored(self):
        run("queue-name", self.root, "--case", "Roe-v-Widget", "--initials", "jd", "--type", "contacts", "--slug", "new clerk")
        q = os.path.join(self.root, "Roe-v-Widget", "_queue")
        for sub in ("_applied", "_flagged", "_ignored"):
            self.assertTrue(os.path.isdir(os.path.join(q, sub)), sub)

    def test_ignored_items_are_not_pending_or_stale(self):
        name = self.queue_item("Smith-v-Acme", "2020-01-01_0900_JD_chronology_old.md")
        self.assertIn(name, run("stale", self.root, "--case", "Smith-v-Acme").stdout)
        run("queue-move", self.root, "--case", "Smith-v-Acme", "--file", name, "--to", "ignored")
        self.assertEqual(run("stale", self.root, "--case", "Smith-v-Acme").stdout.strip(), "")

    def test_queue_list_carries_fingerprint(self):
        name = self.queue_item("Smith-v-Acme")
        items = json.loads(run("queue-list", self.root, "--case", "Smith-v-Acme").stdout)
        self.assertEqual(items[0]["fingerprint"], name)

    # --- problems skips ignored fingerprints ---------------------------------------
    def problems(self):
        return json.loads(run("problems", self.root, "--json").stdout)

    def test_problems_skip_ignored_fingerprint(self):
        users = os.path.join(self.root, "_system", "users")
        open(os.path.join(users, "JD (John Doe's conflicted copy 2026-11-20).md"), "w").close()
        before = self.problems()
        conflict = [p for p in before if p["problem"].startswith("Sync conflict")]
        self.assertEqual(len(conflict), 1)
        fp = conflict[0]["fingerprint"]
        self.assertRegex(fp, r"^[A-Za-z0-9_.-]+$")
        self.assertEqual(self.problems()[0]["fingerprint"], before[0]["fingerprint"])  # stable from run to run
        run("ignore-problem", self.root, "--fingerprint", fp, "--initials", "jr")
        after = self.problems()
        self.assertNotIn(fp, [p["fingerprint"] for p in after])
        self.assertEqual(len(after), len(before) - 1)
        self.assertNotIn("Sync conflict", run("problems", self.root).stdout)
        log = open(os.path.join(self.root, "_system", "manager-runs", "ignored-problems.md")).read()
        self.assertIn("| %s | JR |" % fp, log)
        run("ignore-problem", self.root, "--fingerprint", fp, "--initials", "jr")  # second time: no duplicate row
        self.assertEqual(open(os.path.join(self.root, "_system", "manager-runs", "ignored-problems.md")).read().count(fp), 1)

    def test_other_problems_still_reported(self):
        os.makedirs(os.path.join(self.root, "Orphan-v-Nobody"))
        open(os.path.join(self.root, "Orphan-v-Nobody", "00-master-summary.md"), "w").close()
        fps = {p["fingerprint"]: p["problem"] for p in self.problems()}
        self.assertIn("problem-unmanaged-case--Orphan-v-Nobody", fps)
        run("ignore-problem", self.root, "--fingerprint", "problem-unmanaged-case--Orphan-v-Nobody", "--initials", "JR")
        self.assertNotIn("Orphan", run("problems", self.root).stdout)
        self.assertIn("Unmanaged case: Orphan-v-Nobody.", run("roster", self.root).stdout)  # the roster still shows it

    # --- deciders ------------------------------------------------------------------
    def test_deciders_acting_manager_and_backup(self):
        import hashlib
        d = json.loads(run("deciders", self.root, "--case", "Smith-v-Acme").stdout)
        self.assertEqual(d["deciders"], [{"initials": "JR", "email_sha256": hashlib.sha256(b"jane@example.com").hexdigest()}])
        self.profile("Jane Roe", "JR", "jane@example.com", "firm-manager",
                     "| Smith-v-Acme | manager |\n| Roe-v-Widget | manager |", away="2999-01-01")
        d = json.loads(run("deciders", self.root, "--case", "Smith-v-Acme").stdout)
        self.assertEqual(d["deciders"][0]["initials"], "JD")
        self.assertEqual(d["deciders"][0]["email_sha256"], hashlib.sha256(b"john@example.com").hexdigest())
        self.assertEqual(json.loads(run("deciders", self.root, "--case", "Roe-v-Widget").stdout)["deciders"], [])

    def test_deciders_firm_and_solo(self):
        d = json.loads(run("deciders", self.root, "--case", "_firm").stdout)
        self.assertEqual(d["deciders"][0]["initials"], "JR")
        with open(os.path.join(self.root, "_system", "firm-settings.md"), "w") as f:
            f.write("---\nteam:\n  mode: solo\n---\n")
        self.assertEqual(json.loads(run("deciders", self.root, "--case", "Smith-v-Acme").stdout)["deciders"], [])

    def test_fingerprint_is_path_safe(self):
        out = run("fingerprint", "stale--Smith v. Acme/2026 item (2).md").stdout.strip()
        self.assertRegex(out, r"^[A-Za-z0-9_.-]+$")


if __name__ == "__main__":
    unittest.main()
