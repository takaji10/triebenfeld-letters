# I. HA Rep. 74, Nr. 4680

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

- 42 scans; 60 pages cut (the cover and 59 written sides).
- Left out: blank sides; the archive's slip (0041); 0002, a second photograph
  of the cover (its inner strip carries the numbers "10463" and "7129/13");
  0030, which repeats the upper margin of 0028 under a loose sheet; the back
  cover (0042).
- 0013 left is the address panel of the report, to Hardenberg, photographed
  upside down: the page image is turned 180 degrees (holding.py).
- The page edges are a fixed distance inside the scan (30 px left, 150 px from
  the right, short of the ruler): measuring the dark ground failed on openings
  with a black backing sheet.
- On some left pages the facing leaf covers the last letters of the lines. They
  are not in the photograph; nothing is to be supplied there by guess.

The fold page (review/iharep74nr4680/folds/index.html) is with the editor. No text yet.

### The editor's instructions for the reading (2026-12-13)

- Pages that carry only a line or a small label, of no consequence to the
  documents, are left out. (A page whose few lines finish a text's sentence is
  kept.)
- Where a rough draft precedes a fair copy of the same letter, the fair copy is
  transcribed first and the draft then read with its help.
- intake/french_editor.md is the editor's transcription of the French: a second
  witness to check against the images, not the final text (it has slips such as
  "bouté" for "bonté").
- 0013 left, the address panel to Hardenberg, is left out under the first rule.
- The French file notes a back side not photographed (after "C'est avec ces
  sentimens, que"): it is in the scans, 0029 left ("nous attendons la décision
  de notre sort ...", dated "Le 20 7bre 1817").
- The French file dates Louise's letter "2 de Septembre"; the page (0033 right)
  has "2 de 9bre 1817", 2 November.

### Where the reading stands (2026-12-13)

- Settled in intake/reading/ (31 pages): 0004; 0005, 0006 left (French); 0007 right to 0011 left
  (the Justice Minister's report); 0014 right to 0020 left (memoir extract, the Posen president's
  letter); 0028 right, 0029, 0033 right to 0035, 0037, 0038 left (French letters).
- intake/readers/ holds the readers' files; m5 (petition, 0020 right to 0023 left) and m6 (0023
  right to 0026 left) may be partial and are not settled.
- Not read: the petitions 0031-0033 left, 0040, the drafts 0003, 0006 right, 0007 left, 0026 right,
  0027, 0028 left, 0038 right, 0039, and the cover.
- For the spot sheet: the sum on 0019 right ("100,000" or "109,000").

### All pages read (2026-12-13, after the limit)

Every page has a settled reading in intake/reading/ (cover, 58 pages; 0027 left
and right are struck through, only a catchword stands on the left). Struck
passages of the drafts 0026 right, 0027, 0028 left and 0039 right are not
transcribed (the standing rule); offered to the editor. Still to do: the
documents (which paper was sent with which), the spot sheet, corpus.txt, the
English, summaries and claim check, the site pieces; then push both holdings.

### The documents (Claude, 2026-12-13, the editor's rule: decide from what was sent with what)

1. 0003 right: Hardenberg to the Justice Minister, 10 July 1817 (draft).
2. 0004 right: Kircheisen's answer, 15 July 1817.
3. 0005 right, 0006 left: Michalina to Hardenberg, 5 July 1817 (French).
4. 0006 right, 0007 left: Hardenberg to Michalina, Nuernberg, 28 August 1817 (draft).
5. 0007 right to 0011 left, 0014 right to 0016 left: Kircheisen's report of
   6 September 1817 with the memoir extract he says he sends with it.
6. 0016 right to 0020 left: Zerboni di Sposetti's report, 28 June 1817.
7. 0020 right to 0026 left: Michalina's petition, 18 June 1817. It went to
   Zerboni and Kircheisen with covering orders, but is her own paper: its own
   document.
8. 0026 right, 0027 left, 0028 left: the draft of Pyrmont, 26 September 1817.
9. 0028 right, 0029 left: Michalina to Hardenberg, 20 September 1817 (French).
10. 0031 right, 0032 left: her petition to the King, 31 October 1817.
11. 0032 right, 0033 left: her petition to Hardenberg, 1 November 1817.
12. 0033 right to 0035 left, 0037 right, 0038 left: Luise Radziwill's letter of
    2 November 1817 with Michalina's letter to her, which she says she encloses.
13. 0038 right, 0039 left: Hardenberg to Michalina, 31 January 1818 (draft).
14. 0039 right: Hardenberg to Princess Radziwill, 28 February 1818 (draft).
15. 0040 right: the Princess to Hardenberg, 14 March 1818.
The dates above are as read from the headings; check each against its page
when rulings.yml is written.
- 2026-12-13: the text is assembled (intake/assemble.py, 15 documents, 57 pages
  with text; 0027 right is wholly struck) and the spot sheet of 12 rows put to
  the editor (intake/spot_sheet.py). Next: apply the answers, unit.yml and
  rulings.yml, English, summaries, claim check, site pieces, push both holdings.
- 0027 right is struck through from top to bottom and is not a page of the
  holding (2026-12-13; it has no transcribed text). Offered to the editor with
  the other struck passages.

### Claim check (2026-12-13; intake/claim_check.yml)

71 statements, 6 overstated, 1 unsupported; all applied. Document 13 is a cabinet
order in the King's name, not Hardenberg's letter (correspondents, type,
summary, about, timeline and era page corrected). Left as written: "Nous n'avons
fais" (a pencil "ui" above corrects it to "fuis"); "vom 5. d. M.[?]" in the
letter of 28 August; "quoiqu'elle n'aye par". Disagreement to know about:
Kircheisen has Prusimski die at Dresden in October 1803; Michalina and Zerboni
have him die in Italy the year after his wife.


## Michalina's account of her father (2026-12-13)

The editor asked for the description to give the discrepancy and the possibility
that she misrepresented facts. Kircheisen (document 5) had made the argument in
1817, quoting Prusimski's and Jezierski's petition of 1803 ("Nous n'avons fais[fuis]
a l'etranger"); her petitions of 1796 and 1798 (Nr. 1413, documents 5 and 13) are
set beside it.
