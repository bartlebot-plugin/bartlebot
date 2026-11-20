#!/usr/bin/env python3
"""
Build/refresh the canonical timesheet template at
<BartleBot folder>/_system/templates/timesheet-template.xlsx from cm-lookup-data.json.

The skill copies this template to the working file at the start of each
timesheet run. The template is only rebuilt when the lookup data *content*
actually changes (tracked via a sidecar .sha256 hash file) -- not merely when
the lookup file's timestamp changes -- or when the template/sidecar is missing.

Usage:
    python3 build-template.py [TEMPLATE_PATH] [LOOKUP_JSON_PATH]

Defaults:
    TEMPLATE_PATH:    <BartleBot folder>/_system/templates/timesheet-template.xlsx
    LOOKUP_JSON_PATH: <BartleBot folder>/_system/cm-lookup-data.json

Exit codes:
    0  template already fresh (skipped) or successfully rebuilt
    1  error
"""
import hashlib
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Protection
from openpyxl.worksheet.protection import SheetProtection
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.workbook.defined_name import DefinedName

DEFAULT_TEMPLATE = Path("_system/templates/timesheet-template.xlsx")  # relative to the BartleBot folder
DEFAULT_LOOKUP   = Path("_system/cm-lookup-data.json")  # relative to the BartleBot folder

METADATA_LABELS = [
    "submitted_by", "submitted_by_email", "timekeeper", "timekeeper_email",
    "date_range_start", "date_range_end", "generated_at", "entry_count",
    "total_hours", "mode",
]

SHEET1_WIDTHS = [12, 16, 28, 40, 7, 50, 9, 11, 28]

# Draft sheet Date column: date only, no time. A date-and-time value in a
# General cell takes a date-time format that overflows the column and shows
# "#####"; a cell that already has a date format keeps it when filled.
DATE_FORMAT = "mm/dd/yyyy"

# Bump when the template's layout or formats change, so templates built by an
# earlier version are rebuilt once even though the lookup data is unchanged.
TEMPLATE_LAYOUT = 2
SHEET2_WIDTHS = [22, 9, 11, 10, 10, 10, 50, 9]
SHEET3_WIDTHS = [22, 45]
SHEET4_WIDTHS = [18, 35, 11, 10, 6, 45, 11]

# Sheet 1 data cells: all top-left aligned. F (Description) and I (Source)
# also wrap; other columns don't need wrap since their contents are short.
TOP_LEFT      = Alignment(horizontal="left", vertical="top")
TOP_LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)


def _hash_path(template: Path) -> Path:
    """Sidecar recording the lookup content hash the template was built from."""
    return template.with_name(template.name + ".sha256")


def _data_hash(data: dict) -> str:
    """Hash of the lookup content the template is built from (projects + services).
    Volatile fields like generated_at/_source are excluded so a no-op daily sync
    does not force a rebuild."""
    relevant = {
        "projects": data.get("projects", []),
        "services": data.get("services", []),
        "people": data.get("people", []),
        "layout": TEMPLATE_LAYOUT,
    }
    blob = json.dumps(relevant, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def lookup_content_hash(lookup: Path) -> str:
    return _data_hash(fetch_lookup(lookup))


def is_fresh(template: Path, lookup: Path) -> bool:
    """Return True iff the template exists and was built from the current lookup
    content. Compares a stored content hash (sidecar) against a hash of the
    current projects/services. Fail-safe: any uncertainty -> rebuild."""
    if not template.is_file():
        return False
    if not lookup.is_file():
        # No lookup file — can't rebuild, so keep the current template.
        return True
    sidecar = _hash_path(template)
    if not sidecar.is_file():
        return False
    try:
        return sidecar.read_text().strip() == lookup_content_hash(lookup)
    except Exception:
        return False


def fetch_lookup(lookup_path: Path) -> dict:
    if not lookup_path.is_file():
        raise RuntimeError(
            f"Lookup file not found: {lookup_path}\n"
            "Expected location: <BartleBot folder>/_system/cm-lookup-data.json\n"
            "This file is kept in sync by the firm's sync workflow "
            "(billing.sync in _system/firm-settings.md). Run it manually to populate the file."
        )
    data = json.loads(lookup_path.read_text())
    if isinstance(data, list) and len(data) == 1 and isinstance(data[0], dict):
        data = data[0]
    return data


def _to_int(v):
    if v is None or v == "":
        return None
    try:
        return int(v)
    except (TypeError, ValueError):
        return v


def build(data: dict, out_path: Path) -> None:
    projects = data.get("projects", [])
    services = data.get("services", [])
    if not projects or not services:
        raise RuntimeError(
            f"Lookup data has no projects ({len(projects)}) or no services ({len(services)})."
        )

    wb = Workbook()
    header_font = Font(bold=True)
    header_fill = PatternFill(start_color="C8DCF0", end_color="C8DCF0", fill_type="solid")

    ws4 = wb.active
    ws4.title = "Lookup Reference"
    ws4.append(["ShortName", "FullName", "ProjectID", "ClientID",
                "Code", "ServiceName", "ServiceID"])
    for i, p in enumerate(projects, start=2):
        ws4.cell(row=i, column=1).value = p.get("ShortName") or p.get("shortName")
        ws4.cell(row=i, column=2).value = p.get("FullName") or p.get("fullName")
        ws4.cell(row=i, column=3).value = _to_int(p.get("ProjectID") or p.get("projectId"))
        ws4.cell(row=i, column=4).value = _to_int(p.get("ClientID") or p.get("clientId"))
    for i, s in enumerate(services, start=2):
        ws4.cell(row=i, column=5).value = s.get("Code") or s.get("code")
        ws4.cell(row=i, column=6).value = s.get("FullName") or s.get("fullName")
        ws4.cell(row=i, column=7).value = _to_int(s.get("ServiceID") or s.get("serviceId"))
    # People block (cols I, J): used by the identity_id formula on the
    # FreshBooks Upload sheet (VLOOKUP timekeeper_email -> PersonID).
    people = data.get("people", [])
    ws4.cell(row=1, column=9).value = "Email"
    ws4.cell(row=1, column=10).value = "PersonID"
    for i, person in enumerate(people, start=2):
        ws4.cell(row=i, column=9).value = person.get("Email") or person.get("email")
        ws4.cell(row=i, column=10).value = _to_int(person.get("PersonID") or person.get("personId"))
    for col in list(range(1, 8)) + [9, 10]:
        c = ws4.cell(row=1, column=col)
        c.font = header_font
        c.fill = header_fill
    for i, w in enumerate(SHEET4_WIDTHS, start=1):
        ws4.column_dimensions[get_column_letter(i)].width = w
    ws4.freeze_panes = "A2"

    svc_last = 1 + len(services)
    wb.defined_names["ServiceNames"] = DefinedName(
        "ServiceNames", attr_text=f"'Lookup Reference'!$F$2:$F${svc_last}")
    proj_last = 1 + len(projects)
    wb.defined_names["ProjectNames"] = DefinedName(
        "ProjectNames", attr_text=f"'Lookup Reference'!$B$2:$B${proj_last}")

    ws1 = wb.create_sheet("Draft Time Entries", 0)
    ws1.append(["Date", "Attorney", "Project", "Service", "Hours",
                "Description", "Status", "Confidence", "Source"])
    for i, w in enumerate(SHEET1_WIDTHS, start=1):
        ws1.column_dimensions[get_column_letter(i)].width = w
    for col in range(1, 10):
        c = ws1.cell(row=1, column=col)
        c.font = header_font
        c.fill = header_fill
    ws1.freeze_panes = "A2"
    for r in range(2, 101):
        for c in range(1, 10):
            if c in (6, 9):
                ws1.cell(row=r, column=c).alignment = TOP_LEFT_WRAP
            else:
                ws1.cell(row=r, column=c).alignment = TOP_LEFT
        ws1.cell(row=r, column=1).number_format = DATE_FORMAT

    dv = DataValidation(type="list", formula1="=ServiceNames",
                        allow_blank=True, showDropDown=False)
    dv.error = "Select a Service from the dropdown."
    dv.errorTitle = "Invalid Service"
    dv.prompt = "Pick a service code from the dropdown."
    dv.promptTitle = "Service"
    ws1.add_data_validation(dv)
    dv.sqref = "D2:D100"

    dvp = DataValidation(type="list", formula1="=ProjectNames",
                         allow_blank=True, showDropDown=False)
    dvp.error = "Select a Project from the dropdown."
    dvp.errorTitle = "Invalid Project"
    dvp.prompt = "Pick a project from the dropdown."
    dvp.promptTitle = "Project"
    ws1.add_data_validation(dvp)
    dvp.sqref = "C2:C100"

    ws2 = wb.create_sheet("FreshBooks Upload", 1)
    ws2.append(["started_at", "duration", "project_id", "client_id",
                "service_id", "identity_id", "note", "is_logged"])
    for i, w in enumerate(SHEET2_WIDTHS, start=1):
        ws2.column_dimensions[get_column_letter(i)].width = w
    for col in range(1, 9):
        c = ws2.cell(row=1, column=col)
        c.font = header_font
        c.fill = header_fill
    ws2.freeze_panes = "A2"
    # Each Upload row is DERIVED from the matching Draft Time Entries row via
    # formulas, so a human editing the Draft sheet automatically updates what
    # gets posted. IDs resolve through the Lookup Reference sheet. Rows self-blank
    # when the Draft row is empty (including the bottom TOTAL row, Date blank).
    for r in range(2, 101):
        Dt = f"'Draft Time Entries'!A{r}"
        Pj = f"'Draft Time Entries'!C{r}"
        Sv = f"'Draft Time Entries'!D{r}"
        Hr = f"'Draft Time Entries'!E{r}"
        Ds = f"'Draft Time Entries'!F{r}"
        ws2.cell(row=r, column=1).value = (
            f'=IF({Dt}="","",IF(ISNUMBER({Dt}),TEXT({Dt},"yyyy-mm-dd"),{Dt})'
            f'&"T09:00:00.000Z")')
        ws2.cell(row=r, column=2).value = f'=IF(OR({Dt}="",{Hr}=""),"",ROUND({Hr}*3600,0))'
        ws2.cell(row=r, column=3).value = (
            f"=IF({Pj}=\"\",\"\",IFERROR(VLOOKUP({Pj},'Lookup Reference'!$B:$D,2,0),\"\"))")
        ws2.cell(row=r, column=4).value = (
            f"=IF({Pj}=\"\",\"\",IFERROR(VLOOKUP({Pj},'Lookup Reference'!$B:$D,3,0),\"\"))")
        ws2.cell(row=r, column=5).value = (
            f"=IF({Sv}=\"\",\"\",IFERROR(VLOOKUP({Sv},'Lookup Reference'!$F:$G,2,0),\"\"))")
        ws2.cell(row=r, column=6).value = (
            f"=IF({Dt}=\"\",\"\",IFERROR(VLOOKUP(Metadata!$B$4,'Lookup Reference'!$I:$J,2,0),\"\"))")
        ws2.cell(row=r, column=7).value = f'=IF({Ds}="","",{Ds})'
        ws2.cell(row=r, column=8).value = f'=IF({Dt}="","",TRUE())'
        ws2.cell(row=r, column=7).alignment = TOP_LEFT_WRAP

    ws3 = wb.create_sheet("Metadata", 2)
    for i, label in enumerate(METADATA_LABELS, start=1):
        c = ws3.cell(row=i, column=1)
        c.value = label
        c.font = Font(bold=True, name="Consolas")
    for i, w in enumerate(SHEET3_WIDTHS, start=1):
        ws3.column_dimensions[get_column_letter(i)].width = w
    # Pre-bake auto-calculating formulas so they're guaranteed present regardless
    # of what the model writes. entry_count (row 8) and total_hours (row 9) read
    # directly from the Draft Time Entries sheet. The SUMIF excludes the bottom
    # "TOTAL" row (Service column == "TOTAL") so it never double-counts.
    ws3.cell(row=8, column=2).value = '=COUNTA(\'Draft Time Entries\'!A2:A100)'
    ws3.cell(row=9, column=2).value = "=ROUND(SUMIF('Draft Time Entries'!D2:D100,\"<>TOTAL\",'Draft Time Entries'!E2:E100),1)"

    wb._sheets = [wb["Draft Time Entries"], wb["FreshBooks Upload"],
                  wb["Metadata"], wb["Lookup Reference"]]

    # --- Idiot-proofing: lock structure so a stray row insert/delete can't
    # break the Upload formulas. The reviewer edits/clears Draft entry cells
    # freely, but cannot insert or delete rows/columns, and cannot sort
    # (sorting reorders Draft rows under the fixed Upload formulas). The
    # three derived sheets are fully locked.
    # OOXML sheetProtection semantics: attribute True/"1" = action BLOCKED
    # while the sheet is protected; False/"0" = allowed. (Verified against
    # the XML Excel emits; openpyxl maps attributes directly. v3.3.1 had
    # these inverted, which silently allowed the blocked operations.)
    for r in range(2, 101):
        for c in range(1, 10):
            ws1.cell(row=r, column=c).protection = Protection(locked=False)
    ws1.protection = SheetProtection(
        sheet=True, password=None,
        insertRows=True, deleteRows=True,         # blocked
        insertColumns=True, deleteColumns=True,   # blocked
        sort=True, autoFilter=True,               # blocked
        formatCells=False, formatColumns=False, formatRows=False,  # allowed
        selectLockedCells=False, selectUnlockedCells=False)        # allowed
    for wsx in (ws2, ws3, ws4):
        wsx.protection = SheetProtection(
            sheet=True, password=None,
            insertRows=True, deleteRows=True,
            insertColumns=True, deleteColumns=True,
            selectLockedCells=False, selectUnlockedCells=False)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)
    # Record the content hash so is_fresh() skips until the lookup data
    # actually changes (not merely its file timestamp).
    try:
        _hash_path(out_path).write_text(_data_hash(data))
    except Exception:
        pass


def main(argv: list[str]) -> int:
    template = Path(argv[1]) if len(argv) > 1 else DEFAULT_TEMPLATE
    lookup   = Path(argv[2]) if len(argv) > 2 else DEFAULT_LOOKUP

    if is_fresh(template, lookup):
        print(f"Template up to date: {template}")
        return 0

    data = fetch_lookup(lookup)
    build(data, template)
    print(f"Rebuilt template: {template}  ({template.stat().st_size} bytes)")
    print(f"  projects:  {len(data.get('projects', []))}")
    print(f"  services:  {len(data.get('services', []))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
