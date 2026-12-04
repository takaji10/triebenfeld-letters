@echo off
rem Opens the spot sheet of the scan check, group 4 (21 questions on Oe 1 U 199, 53/71/0/-/57 and Nr. 3570).
cd /d "%~dp0..\.."
start "" http://127.0.0.1:4110/
python pipeline\review\queries.py --unit oe1u199 --dir spot_sheets\scan_check_group4 --sheet sheet.csv --port 4110
