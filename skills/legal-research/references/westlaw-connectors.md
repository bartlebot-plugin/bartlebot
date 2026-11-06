# Westlaw Terms & Connectors Reference

This reference covers the query syntax for Westlaw's Terms & Connectors search. Use it when formulating queries for the user to run.

## Connectors (in order of precedence)

| Connector | Meaning | Example |
|-----------|---------|---------|
| `" "` | Exact phrase | `"no-poach agreement"` |
| `/s` | Within the same sentence | `damages /s treble` |
| `/p` | Within the same paragraph | `"per se" /p antitrust` |
| `/n` | Within *n* words | `statute /5 limitations` |
| `&` | In the same document | `antitrust & "class certification"` |
| `OR` (space) | Either term | `"no-poach" "no-hire" "anti-switching"` |
| `%` | But not | `antitrust % patent` |

Connectors bind tighter as you go up the table: phrase > /s > /p > /n > & > OR > %. Use parentheses to override precedence.

## Wildcards and Root Expanders

| Symbol | Meaning | Example |
|--------|---------|---------|
| `!` | Root expander (any ending) | `employ!` matches employ, employer, employees, employment, etc. |
| `*` | Universal character (replaces one character) | `wom*n` matches woman, women |

## Field Restrictions

Use these to search specific parts of a document:

| Field | Searches | Example |
|-------|----------|---------|
| `sy,di()` | Synopsis and digest | `sy,di("no-poach")` — finds cases where the synopsis/digest discusses no-poach |
| `ti()` | Title/case name | `ti(acme)` |
| `ju()` | Judge | `ju(posner)` |
| `da()` | Date | `da(aft 2020)` or `da(2019)` or `da(bef 01/01/2023)` |
| `co()` | Court | `co(supreme)` or `co("ninth circuit")` |
| `at()` | Attorney | `at(smith)` |

Field restrictions can be combined with connectors: `sy,di("per se") & "no-poach" & da(aft 2018)`

## Date Restriction Syntax

- `da(aft 2020)` — after 2020
- `da(bef 2025)` — before 2025
- `da(2019)` — decided in 2019
- `da(aft 01/01/2020 & bef 12/31/2023)` — date range

## Query Design Principles

### Cast a wide net, then narrow

Start with a broad query that captures the universe of potentially relevant cases. Use OR groups for synonyms and variants. Then narrow with field restrictions or additional connectors if the result set is too large.

### Use OR groups for synonyms

Legal concepts have many names. Group synonyms in parentheses:

```
("no-poach" "no-hire" "no poach" "no hire" "anti-switching" "non-solicitation" "do not hire")
```

### Layer connectors for precision

Build queries in layers — core concept, legal framework, factual context:

```
[synonym group for core concept] /p [legal framework terms] /p [cause of action] & [factual context]
```

Example:
```
("no-poach" "no-hire" "no poach" "no hire" "anti-switching") /p ("per se" "rule of reason") /p (antitrust "sherman act" "section 1") & (employ! worker! hire!)
```

### Use sy,di() to cut through noise

If a broad query returns too many results, restrict the core concept to the synopsis/digest. Cases where the no-poach issue is central enough to appear in the digest are more likely to be on point:

```
sy,di("no-poach" "no-hire") & ("per se" "rule of reason") & da(aft 2015)
```

### Narrow by procedural posture

To find cases at a specific procedural stage:

```
sy,di("motion to dismiss" demurrer) & "no-poach" & "per se"
sy,di("class certif!") & "no-poach" & antitrust
sy,di("summary judgment") & "no-hire" & "sherman act"
```

Procedural terms vary by forum; include the forum's term alongside the federal one (e.g., `demurrer` in California state court, `"special exception"` or `"rule 91a"` in Texas state court). Run the search in the forum's jurisdiction (the state's courts plus the federal courts sitting there) before going national.

### Citation Format for Requesting Cases

When asking the user to pull specific cases from Westlaw, format citations for direct input:

**Volume Reporter Page — semicolon-separated, nothing else:**
```
395 F.Supp.3d 464; 331 F.Supp.3d 786; 81 F.4th 699
```

Do not include party names, years, court identifiers, or parentheticals. The user will paste this string directly into Westlaw's "Find" feature.
