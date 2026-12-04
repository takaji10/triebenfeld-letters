# Spot sheets kept in the repository

A spot sheet asks the editor about readings the scans do not settle, each with a picture of the line.
Most sheets are generated into `review/` and stay on the desktop machine; the ones kept here are
committed so that they travel with the repository (the editor, 2026-12-04: "build and commit the spot
sheets so that I can easily access them. Serve all three as one").

- `scan_check_group4/`: the scan check of group 4 (docs/SCAN_CHECK_PLAN.md), 21 questions on three
  holdings: Oe 1 U 199 (to-do t959), 53/71/0/-/57 (t962) and I. HA GR, Rep. 7 C, Nr. 3570 (t963).
  `sheet.csv` holds the questions (each row names its holding in the `unit` column), `spot_img/` the
  pictures, and `sheet_answers.json` the answers as they are given.
  Answered by the editor and applied on 2026-12-04 (t959, t962, t963 closed).

Claude serves a sheet for the editor (CLAUDE.md, "Claude serves the spot sheets"):

    python pipeline/review/queries.py --unit oe1u199 --dir spot_sheets/scan_check_group4 --sheet sheet.csv --port 4110

and opens http://127.0.0.1:4110/. On the desktop the editor may also double-click
`scan_check_group4/open.cmd`, which does the same. The answers are applied by Claude, holding by holding,
and committed with `sheet_answers.json`.
