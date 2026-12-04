# The scan check: plan

The editor, 2026-12-01, after the teacher's contract of 1820 (53/968/0/-/782) and Stägemann's note
(Nr. 12765, 10) were put right from the scans: "Are there other documents that need this kind of check?
[...] Write this as a to-do with a detailed plan, and then start with group 1."

## 1. What it is

The transcriptions that were never compared with their scans in full are read against them, word by word.
What the page shows plainly is corrected; what it does not stays, with its mark of doubt, or goes to the
editor on a spot sheet. Everything that rests on a changed word follows in the same sitting. It is not
the tidying of a text: the writer's spelling, slips and abbreviations stay (docs/EDITORIAL_RULES.md).

The survey behind it: every unit.yml's `prepared:` says how its transcription was made and checked
(`c-claude-full`, `c-editor-full`; `c-claude-witness` means corrected only where a second witness proved
it), and the counts of `[?]`, `[uncertain`, `[illegible` and `[written` per holding show where the German
was not understood. No scan was opened for the survey.

Left out: Pyzdry Gr.115 (the editor ruled their transcription authoritative), the Kodeks (no page
images), and every holding already compared in full.

## 2. The groups

| Group | Holding | Pages | Why |
|---|---|---|---|
| 1 | 53/968/0/-/545, the three prose sheets (0031-0033) | 3 | kept as typed, never compared |
| 1 | 53/4/0/-/62 | 1 | 51 words, two corrected at the editor's word, the rest not compared |
| 1 | Kalisz Gr.414, the recital of the Tribunal's decrees | 2 | about 200 words not compared |
| 1 | Kalisz Gr.425, the body of the adjournment | 2 | about 170 words not compared |
| 1 | Konin Gr.136, the manor buildings (leaves 121 verso, 122) | 2 | about 540 words not compared |
| 2 | Nr. 12765, the rest | 47 | 34 `[?]`; 47 uncertain and 12 illegible places in the English |
| 2 | Nr. 3709 | 19 | 14 `[?]`; corrected only where something else proved it |
| 3 | Poznań Gr.1181 | 14 | 141 `[?]`; with the Latin audit, whose 61 open rows are ready |
| 4 | 53/71/0/-/57; Nr. 3570; Nr. 3705; Oe 1 U 199 | 21; 22; 17; 15 | corrected only where a second witness proved it |
| large | Oe 1 Bü 14525; 14526; 9454 | 165; 287; 870 | each a project of its own, planned when the editor asks |

## 3. The method, page by page

1. **Bands.** A script cuts each page into overlapping bands at full width (`scratch/scan_check/bands.py`).
2. **Two readers, Sonnet, independent** (WORKING_NOTES, "Sub-agents and token use"): the led reader has
   the transcription and reports every place where the page differs; the blind reader has only the images
   and transcribes. Each says which bands it did not open. They write to `scratch/scan_check/` only.
3. **Claude settles** every difference on the crop. A correction needs the letters on the page, plainly;
   for a word that is not plain, a second thing that proves it (a formula, the same word elsewhere on the
   page, a sentence with one possible reading). A reading only one reader gives, and that the crop does
   not show plainly to Claude, is a question. Names and figures are changed only where every letter or
   figure is plain, and always reported to the editor by name.
4. **The rest is asked**: a spot sheet per group (`pipeline/review/queries.py`) with the crop.
5. **Everything that rests on the word**: the English (and the editor's layout of it, through
   `english_layout`), the summaries in both languages in every place they are kept, the holding's page, the
   claim check, the people and place patterns, the timeline, the glossary hits, the connections.
6. **The record**: the holding's `notes.md` (what was read, what was not), `intake/changes.yml` for the
   page of changes, `prepared:` in unit.yml (so that the survey stays true), the changelog, the progress
   table below.
7. **Build, check, commit** per holding; nothing is published before the editor's word.

Free: the readers are part of the session; no paid model run.

## 4. Progress

| Holding | Read | Settled | Committed |
|---|---|---|---|
| 53/968/0/-/545 (0031-0033) | 2026-12-01, Claude and two readers | about 45 corrections; 4 questions (t955) | 2026-12-02 |
| 53/4/0/-/62 | 2026-12-01 | nothing to change | - |
| Kalisz Gr.414 | 2026-12-01, with the copies in Konin Gr.142 | 7 corrections; 3 questions | 2026-12-02 |
| Kalisz Gr.425 | 2026-12-01 | 3 corrections; 1 question | 2026-12-02 |
| Konin Gr.136 (leaves 121v, 122) | 2026-12-01 | a skipped line and word, 6 more; 5 questions | 2026-12-02 |
| Nr. 12765 (all but doc. 10, done 2026-12-01) | 2026-12-02, Claude and two readers | 120 corrections; 6 questions (t956) | 2026-12-02 |
| Nr. 3709 | 2026-12-02, Claude and two readers (docs 1-3 read again) | 30 corrections; 2 questions (t956) | 2026-12-02 |

The spot sheet for groups 1 and 2 (t955, t956; 24 rows across six holdings, each with a crop): built
2026-12-02 by `scratch/scan_check/g2/sheet_g12.py` into `review/iiihamdaiiinr12765/scan_check_g12.csv`
and `spot_img/g1*.jpg`, `g2*.jpg`; served by `python pipeline/review/queries.py --unit
iiihamdaiiinr12765 --sheet scan_check_g12.csv`; the answers go to `scan_check_g12_answers.json` beside it
(`--read` prints them). Rows from other holdings carry a `unit` column.

The editor answered the sheet on 2026-12-02 (all 24 rows); t955 and t956 are closed. Their ruling on the
marks: "Add the marks where they stand". The registry marks and receipt stamps of Nr. 12765 and Nr. 3709
are now in the transcription, and a later group's check adds them as it reads (a receiving office's marks
join its document's block in `office_notes.yml`, a draft's marks stand with the draft).

| Poznań Gr.1181 | 2026-12-02, on the Latin audit's strips and readings (Claude) | 97 corrections; 16 questions (t957) | 2026-12-02 |
| Oe 1 U 199 | 2026-12-03, Claude and four pairs of readers (four pages each, one pair at a time) | 21 corrections, a line joined, 14 catchwords; 9 questions (t959) | 2026-12-03 |
| Nr. 3705 | 2026-12-03, Claude and five pairs of readers | 23 corrections, the office marks of p. 1 added; no question | 2026-12-03 |
| 53/71/0/-/57 | 2026-12-03, Claude and six pairs of readers; the power of attorney against Breyer's copy | 33 corrections, the fee notes and "exped" added; 8 questions (t962): one Hufe or nine | 2026-12-03 |
| Nr. 3570 | 2026-12-04, Claude and five pairs of readers (pages 9-20 never transcribed, not read) | 34 corrections, 7 office-mark lines; 4 questions (t963) | 2026-12-04 |

Group 3 used the Latin audit's work of 2026-11-27 (its strips, two readers per place, the comparison
`review/latin_audit/app5320pozgr1181/compare.tsv`) rather than new readers: the audit had taken only its
readers' literal agreements, and the rest had substance in common far more often than the comparison saw.
The sheet: `review/app5320pozgr1181/scan_check_g3.csv`, served by `python pipeline/review/queries.py --unit
app5320pozgr1181 --sheet scan_check_g3.csv`; a `context` column shows the words around each place, since
this holding's lines are whole paragraphs.

The editor answered the group 3 sheet the same day (t957 closed): thirteen readings applied, three left.

**Group 4, begun 2026-12-02 and set aside 2026-12-03 (nothing applied, nothing committed).** The bands
were cut (`scratch/scan_check/g4/bands/`, 293 images) and a led and a blind reader started on all four
holdings at 13:07. By 13:09 they had written only a few pages: Nr. 3705 pp. 1-6 and U 199 pp. 5-7. The work
then stopped, it seems on the usage limit. Every other reader file is dated 16:21-16:26, after the resume.
Nothing shows that the resumed readers opened their images again, so their "bands-not-opened: none"
cannot be trusted. (Speed alone proves nothing: the new U 199 reader of 2026-12-03 opened all twelve
bands of four pages in 61 seconds, at 10-16 seconds a page. The check that counts is the agent's tool-use
count against its bands, which the completion notice gives.) Under the editor's rule of 2026-12-03 ("NEVER
make ANYTHING up", CLAUDE.md), **none of group 4's reader files is used**, and `apply_3705.py` (ten edits
resting on them) is not run. Group 4 is read again, one holding at a time and at most four pages per
reader, starting with Oe 1 U 199. Each holding is settled and committed before the next begins.

**Group 4, Oe 1 U 199 (2026-12-03).** Read again from fresh, one pair of readers at a time
(`scratch/scan_check/g4/u199/`: the briefs with the never-make-anything-up paragraph, `settled.tsv`,
`apply_u199.py`, `sheet_u199.py`). Each reader's tool-use count was checked against its bands before its
file was used. The sheet: `review/oe1u199/scan_check_u199.csv`, served by `python pipeline/review/queries.py
--unit oe1u199 --sheet scan_check_u199.csv`. Next: Nr. 3705, then 53/71/0/-/57 and Nr. 3570, each the same way.

**Group 4, Nr. 3705 (2026-12-03).** The same way (`scratch/scan_check/g4/n3705/`: briefs, `settled.tsv`,
`apply_n3705.py`). The pages are two-page openings cut into six bands each, too small to settle at band
scale: Claude settled each difference on a half-band crop. Every difference was settled on the page or kept
as transcribed, so this holding has no spot sheet. Next: 53/71/0/-/57, then Nr. 3570.

**Group 4, 53/71/0/-/57 (2026-12-03).** The same way (`scratch/scan_check/g4/b57/`). A lesson: a reading
that changes a fact (here the size of the lease, one Hufe or nine) is checked against the document's own
arithmetic before it is called plain; Claude called "nine" plain on page 2 and withdrew it when the rent
clauses fitted one. The sheet: `review/app5371057/scan_check_57.csv`, served on port 4102. Next: Nr. 3570.

**Group 4, Nr. 3570 (2026-12-04), and the group done.** The transcription was the most garbled of the
group ("in Suprensten" for "in Südpreußen", "verkauft voller" for "verdienstvoller", "Landesherrl. Neu /
ern" for "Steu- / ern"); both readers agreed on nearly every place. Pages 9-20, the other officers'
charters, were never transcribed (the holding's own choice) and were not read; a reader set on them was
stopped. The check of 2026-09-30 had standardised the scribes' names in the transcription; whether to
restore them is the editor's question (t963). Sheet: `review/ihagrrep7cnr3570/scan_check_3570.csv`, port 4103.
Group 4 is done; what remains of the plan is the large holdings (Oe 1 Bü 14525, 14526, 9454).

**The three sheets of group 4 as one** (2026-12-04, the editor's word): `spot_sheets/scan_check_group4/`
(committed; 21 questions, t959, t962, t963), served at http://127.0.0.1:4110/ by `queries.py --dir`. The
sheets in `review/` that it was built from are superseded.

**The sheet answered** (2026-12-04): applied by `scratch/scan_check/g4/apply_sheet_answers.py`. Oe 1 U 199:
"dahin", "Unserer", "Reck"; 53/71/0/-/57: one Hufe throughout, the Protocollant Ogrodowicz; Nr. 3570: two
signatures at the charter's foot, Hoym and Goldbeck. Two readings the editor could not settle stand as
transcribed (NEEDS_CONFIRMATION). t959, t962 and t963 closed. **Group 4 published 2026-12-04** (the "Build and
deploy" run of `a0454ff7` succeeded).

## 5. The plan for Oe 1 Bü 14525 (2026-12-04, the editor: "make the plan for 14525")

**Not begun; nothing here is read yet.** The method is section 3, run as in group 4 (one holding, read in
batches, each batch settled and committed before the next). What is particular to this holding:

**What there is to check.** 44 documents on 165 transcribed pages (209 page images; 43 are blank or without
text, one is front matter), about 4,140 lines, 49 `[?]` and no other marks of doubt. `prepared:` says the
transcription was gone through by Claude in three passes of the *corpus* (552 changes; Polish place names
respelled on 97 lines; surnames, the Prince's name and the King's titles standardised on 102 lines), with
the scans consulted only for single places (`notes.md`, "Transcription"). The page files were removed on
2026-11-23, so `corpus.txt` is the only text. Other copies of the same charters are the second
witness the plan can use: many charters stand in more than one copy here and in Oe 1 Bü 14526.

**Where it can be done.** The full-size originals (about 2,760 px wide an opening) are on the editor's J:
drive (WORKING_NOTES, "The full-size originals of the Neuenstein files"), so the reading is a **desktop
sitting**. The repository's 209 page images (1,100 px wide, `site/assets/scans/Oe_1_Bu_14525_*`) are too
small to settle a doubtful word and serve only to prepare and to check a band's place. A cloud session can
prepare (the batch lists, the briefs, the list of `[?]` places per page) but must not read a word it has not
seen (CLAUDE.md, "NEVER MAKE ANYTHING UP").

**Batches** (pages in brackets; 165 in all; each is four readers' pairs of four pages, more or less, and one
commit): A documents 1-3 (14), B 4-7 (21), C 8-12 (17), D 13-14 (17: the inventory and the valuation, whose
figures are checked as figures, a column at a time, against the sums the document states), E 15-17 (17),
F 18-20 (13), G 21-22 (18), H 23-25 (17), I 26-37 (17), J 38-44 (14). About 42 pairs of readers in all.
Start with A: its first page carries the grant itself, the text the later copies are read against.

**Before the first reader starts** (the editor's answers wanted, section "Questions" below): how the
standardised names are treated, and the catchwords.

**Traps particular to this holding**
- The transcription was *standardised on purpose*, so a faithful reader will report hundreds of "differences"
  that are the editor's own rulings. The led reader's brief must say which classes are known (the Polish
  place names, the surnames, the King's titles, the removed catchwords) so that they are reported once as a
  class and not page by page. `transcription_decisions.csv` gives every earlier change with the line as it
  stood.
- Nr. 3570's precedent (the editor, 2026-12-04): the scribes' own spellings of names were restored where the
  page is known to show them, and the index was taught the variants (WORKING_NOTES, "Restoring a scribe's
  spelling"). Whether 14525's 102 standardised lines are treated the same way is the first question.
- Many copies means one copy can settle another; where two copies disagree, both stand as written (the
  Gr.414 method), and a difference between copies of one charter is reported, not smoothed.
- Dates and sums that "cannot be right" (documents 1 and 22, the 1801 attestation) are the documents' own
  errors (`rulings.yml`); a reader does not correct them.
- A reading that changes a fact (a size, a sum, a year, a name) is checked against the document's own
  arithmetic before it is called plain (the Hufe of 53/71/0/-/57).
- t961 is done in the same pass: every "Ruthen" or "R[ute]" of this file is read on the scan, and the
  area-or-length question settled (the file names it 15 times with 14526).

**The record and what follows a correction**: as in section 3, steps 5-7: `intake/changes.yml`, `notes.md`
("Scan check"), `prepared:` in unit.yml, the English through `english_layout`, `summaries_de.yml` and the
English summaries, `intake/claim_check.yml` for any statement that rested on a changed word, the people and
place patterns (checked against `dataset/index/` before and after), the timeline, the glossary, the
connections and the progress table above. The sums in documents 13 and 14 are the places where a changed
figure reaches the summaries and the claim check.

**Questions for the editor (before reading)**
1. The standardised names and places: leave as they are, or restore the scribes' forms where the scan shows
   them (as for Nr. 3570)? The first is cheaper, the second a larger job (every restored form needs its
   matcher variant).
2. The catchwords, removed by the editor's word in 2026-09: leave them out, as ruled (recommended)?
3. One spot sheet at the end of all ten batches, or one per batch? (Group 4 used one per holding; here the
   whole holding has 165 pages, so per batch would be shorter to answer.)
4. The readers are Sonnet sub-agents inside the session, with no paid API run; the cost is session time and
   tokens (about 42 pairs). Is that agreed? (CLAUDE.md: no paid run without the editor's agreement.)

**Order and stopping**: the sitting can stop after any batch, since each is committed and ticked in the
table here. Nothing is published until the editor says so. 14526 (287 pages) and 9454 (870) follow, each
planned the same way once this holding's method has proved out.
