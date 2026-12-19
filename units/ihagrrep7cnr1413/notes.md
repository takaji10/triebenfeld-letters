# I. HA GR, Rep. 7 C, Nr. 1413

TODO: how many documents, how many pages, what date span.

## Provenance

Geheimes Staatsarchiv Preußischer Kulturbesitz (GStA PK). TODO: how many archival scans, how they were photographed, and what
the cropping produced.

## Transcription

TODO: how the text was produced, and what that means for reading it.

## Quirks worth knowing

TODO: numbering that is not chronological, bundled numbers, duplicates,
languages other than German, archival numbers with no surviving text.

## Damage

TODO, or "none recorded".

## Added 2026-12-13

The editor's rulings: the title and the GStA link as in unit.yml; the era; the
covers are kept as front matter; the transcription is Claude's to make from the
scans; the editor files the scans (on J:) themselves, so `raw_dir` still points
at Downloads and is to be moved when they say where. `Auftragsblatt_0001.jpg`
in the order's folder is ignored.

### Pages (intake/holding.py)

- 33 scans; 38 pages cut (the cover and 37 written sides).
- Left out: blank sides; the archive's slips (0009, 0031) and use sheet (0002);
  0008 right and 0009, where a flap covers a page that 0008 left and 0010 show;
  the back cover (0033).
- 0032: a flap shows a few words on three lines that Claude could not match to a page.
  Left out for now; put to the editor.
- The page edges are a fixed distance inside the scan (30 px left, 150 px from
  the right, short of the ruler): measuring the dark ground failed on openings
  with a black backing sheet.
- On some left pages the facing leaf covers the last letters of the lines. They
  are not in the photograph; nothing is to be supplied there by guess.

The fold page (review/ihagrrep7cnr1413/folds/index.html) is with the editor. No text yet.

### The editor's instructions for the reading (2026-12-13)

- Pages that carry only a line or a small label, of no consequence to the
  documents, are left out. (A page whose few lines finish a text's sentence is
  kept.)
- Where a rough draft precedes a fair copy of the same letter, the fair copy is
  transcribed first and the draft then read with its help.
- intake/french_editor.md is the editor's transcription of the French: a second
  witness to check against the images, not the final text (it has slips such as
  "bouté" for "bonté").

### The reading (intake/reading/, one file per page, settled by Claude)

Two Sonnet readers per page from overlapping strips, independent of each other;
Claude settles each difference on an enlarged crop.
- Test pages 0006 right to 0008 left (Michalina's petition, 19 December 1796):
  the readers differed in one phrase of the petition ("läßt auch mir", read on
  the crop) and in several words of the decree written beside it.
- 0015 right to 0018 left (the Thorn guardianship court's report, February
  1797): the readers agreed on the body and every sum; Claude settled the
  signatures, the office marks and a few spellings. The signatures other than
  Kloeber stay doubtful.
- 0022 right to 0024 left (the Pupillen-Collegium's report of 14 March 1798):
  agreed but for one figure ("13ten", read on the strip) and one name. The
  third signature and the office marks stay doubtful.
- 0003, 0005 (Hoym to Goldbeck) and 0011 right to 0013 left (Brinckman's
  letter): differences in a few names, settled on the strips. "Trąbzyn",
  "Trąbzinski", "Prusiemsky", "Pruszinski" kept as each writer has them. The
  name in Brinckman's letter, "von Ingeström[?]", stays doubtful. "Ad Spec."
  seen beside the small letter sheet belongs to the leaf beneath it.
- 0025 right to 0026 right (office copy of the order of October 1797) and
  0029 right to 0030 left (petition of 22 March 1798): settled on the strips.
  The money sign is written "fl." / "fl. pol.". On 0026 right the writer put
  "b." over "habt" and "a" over "Ihr", to be read "Ihr habt"; the text keeps
  the written order.
- 0027 right to 0028 right (the French petition of 17 February 1798): a blind
  Sonnet reading and the editor's (french_editor.md), compared word by word;
  the page decides. The writer's mistakes stand ("conffiée", "risource",
  "soutient", "Quelque soit", "négligeance").

### Where the reading stands (2026-12-13)

- intake/readers/: the sub-agents' files as they wrote them (two per set of
  pages; pilot = test pages, g1 to g3, g2a/g2b, fr_reader, d1 and d2 = drafts).
  A file there is not settled text.
- intake/reading/: the settled pages, one file each, notes in <page>_note.txt.
- Settled: all written pages but the nine drafts (0002, 0004, 0010 right, 0011
  left, 0014, 0019, 0020, 0021, 0030 right) and the cover. A page with no file
  in intake/reading/ is not read.
- To settle a set: compare the two files line by line (intake/compare.py), cut
  strips (intake/bands.py) and read the disputed lines from the page images.
- Nr. 4680: pages cut; nothing read.
- Drafts 0002 right and 0004 right: the two readers agreed closely. On 0002
  the family name is written so that both read "v Niadzynszkisch-" (the same
  hand writes a clear "Pruszinska" on 0004). Kept as read, marked [?]: for the
  spot sheet.
- Drafts 0010 right, 0011 left and 0014 right: settled. 0014 is stained and
  keeps several doubtful words, among them the family name ("Prudzinska[?]"
  in the first line, "Prusinska" lower down).
- Drafts 0019, 0020, 0021 and 0030 right: settled. 0020 is faint; its
  signature is not Goetz's and stays doubtful.

Every written page of Nr. 1413 now has a settled reading. Still to do: the
cover (0001), the spot sheet of doubtful words, the division into documents,
and the joining of intake/reading/ into corpus.txt.
- Draft and fair copy (the editor's point of 2026-12-13): the decree beside the
  petition (0006) is written out on 0010 and 0011; 0020 is the draft of 0021.
  The fair copy shows that the clerk's "Pr" looks like "N": "Prusinska" in the
  note, and "Pruszynszk..[?]" on 0002 where both readers gave "Niadzyn..".

## Documents (Claude's proposal, 2026-12-13; intake/assemble.py)

15 documents, in file order. 0014 (reply of 18 February 1797) stands before
the report of 10 February, as in the file. 0020 and 0021 are one document.
0025 and 0026 (copy of the order of 25 October 1797) are kept with the report
of 14 March 1798, which names it as an enclosure.

### The spot sheet answered (2026-12-13; intake/spot_sheet_answers.json)

All 14 answered and applied (intake/apply_sheet.py, then assemble.py).
"Prudzynskischen" (also the same word elsewhere on 0002), "Smilowice",
"Engeström", "Rebellien"; the official read as "Goetz" or "Goed..." who signs
the drafts is Goldbeck. Left open: the word after "ungeachtet" on 0014 (the
editor: "wird" or "und"?), "Küchler[?]", "vGaldenberg[?]", "Jaronowek[?]".

### The documents (the editor, 2026-12-13)

"Decide if a report was attached to a specific letter, etc. to determine the
document count." Claude decided from the text's own references: the only paper
in the file sent with another is the copy of the orders of 25 October 1797
(0025, 0026), which the report of 14 March 1798 encloses; it stays in that
document. The French petition (0027, 0028) was sent to Posen with the order of
1 March and returned with the report, but it is her own letter, with its own
date, and filed apart: its own document. Fifteen documents.

### Translation, summaries and claim check (2026-12-13)

English in intake/translation/ (english.txt), summaries in intake/summaries.txt,
the claim check in intake/claim_check.yml (Sonnet: 78 statements; 10 overstated,
5 unsupported, all weakened or cut). The check found the sense reversed in two
places: "nicht anzurathen" on 0014 and 0019 is "nicht unzurathen" on the page
("u" read as "a"); corrected.


## Other hands and catchwords (2026-12-17)

Checked against the page images with `pipeline/review/voice_audit.py`.

- Five catchwords listed in `catchwords.yml` (doc 5 p.1 "[...]", doc 7 "die", doc 12 "Remittirung", "erstattetes", "In"); the English pages break where the German pages do.
- 0006_a2: `S. 3029.` is at the foot of the page, at the left, and belongs to the office's marks, not the petition (`intake/assemble.py`). The decree beside the petition is signed Goldbeck; the note in the left margin and the date at the top right are the office's.
- The English now carries `[Written by the receiving office:]` and `[Written in another hand:]` lines (20 office blocks, 1 hand block).
- "Ad mandat." lines in the drafts are the drafts' own formula, not a second voice (`voice_audit_ignore.yml`); five further "Ad Mandatum." lines in documents 6, 10, 11 and 15 were not looked at on the images.
- Open: on 0002_a2 the stamp-duty note "6 gl. Stpl." stands in the left margin twice; the reading has it once.
