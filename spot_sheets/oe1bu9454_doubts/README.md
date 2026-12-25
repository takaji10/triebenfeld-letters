# Doubtful readings of Oe 1 Bü 9454 (to-do t1016)

413 places the scan check could not settle, from the holding's `notes.md`: dates, figures, names, words.
`items.txt` is the list; `build.py` makes `doubts.csv` from it. Serve it (Claude does, not the editor):

    python pipeline/review/queries.py --unit oe1bu9454 --dir spot_sheets/oe1bu9454_doubts --sheet doubts.csv --port 4111

http://127.0.0.1:4111/. Answers save to `doubts_answers.json` here; `--read` prints them. Commit that file
when the answers are applied. Each row links to the whole page (`site/assets/scans/`). No image was read to
make the sheet: the readings offered are the ones the scan check recorded.
