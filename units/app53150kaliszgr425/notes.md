# 53/15/0/-/Kalisz Gr.425 (APP)

One document on three pages: the adjournment of 28 September 1776 by five
commissioners in the boundary cause, with the record of its entry at Kalisz
on 30 September. Polish with Latin. Added on 2026-10-07 in the fourth
Prusimski-era batch. Status `translated`. Built and verified locally, **not
published**. How it was made is in the docstring of `intake/holding.py`.

- **Who these five are.** None signed the decree of the commission (Konin
  Gr.145: Dąmbski, Brzeziński, Stanisław Dąmbski, Kwilecki, Umiński,
  Gurczyński). Radoński is the surveyor to whom the other part of the
  divided court gave the pen in 1775 (same decree, English page 8). The
  holding's page says so and no more; that they are "Chełmski's side" is
  the natural reading but the document does not say it.
- **Folds** set by eye (the finder was off on these photographs).
- **Left as the editor has them:** "kłodamy Limituiemy", "przysztym",
  "Zieździe Mieli".
- Stanisław Otto-Trąmpczyński, commissioner, is of the family in the
  index (`trampczynski`); this document is added to that entry.
- Photograph 504 (the docket and a register note) is on the list of
  questions held for the editor.

## Still to do

- Publishing, at the editor's word. (The folds are the editor's: reviewed on
  the fold page on 2026-10-07, 2 scan(s), 2 of them turned; saved in
  `intake/folds.json` and the pages cut again from it.)

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

Leaf 497 is the original, a smaller sheet than the book, written on both sides, signed and sealed; leaf 498 has the office's Latin record. The Polish is in the spelling of the writer. One word at the end of a line runs into the fold of the book and its ending is supplied in square brackets. The back of the sheet has a docket, and the next leaf a register note, which are not transcribed.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The folder has three photographs of the book, each showing two facing pages. Two were cut at the fold, and three of their four pages belong to the document. The third photograph has nothing that is transcribed and is not used. The photographs are from Skanoteka, the scanning project of the Polish genealogical society (skanoteka.genealodzy.pl), and carry its watermark across the middle of the image.

### Transcription

The editor transcribed the document and supplied it by paragraph.

### Check against the scans

An AI model (Claude) read against the scans the closing line and the five signatures and the whole of the Latin record, and corrected six readings. The body of the adjournment, about 170 words of clear Polish, was not compared. Two corrections matter: two commissioners bear the arms-name Leszczyc, where the first reading had expanded it to Leszczyński; and the act is dated "at our residences", where the first reading took the word for an unread place name. Each change is logged with its reason.

### Division and dating

The original and the record of its entry are one document, dated 28 September 1776, the day of the act; it was brought to Kalisz on 30 September.

### Translation

The English is the editor's own translation and was not made again. It was changed in five places where the text had been corrected.

### Summary

The summary was written in German from the Polish and Latin and translated into English. Each of its six statements was then checked against the document. All held.

## The Latin audit (2026-11-27)

Read by a Sonnet led reader on the original scans. Nothing was proved against the transcription: the reader's findings were "unsure" readings of abbreviation strokes and of names, struck words rightly left out, and (Kalisz Gr.425) one Polish word, "kładamy" for "kłodamy", kept for the later Polish audit. The text stands as it was. The findings are in review/latin_audit/app53150kaliszgr425/reader_a.json (not committed).

## The scan check of 2026-12-01 (docs/SCAN_CHECK_PLAN.md, group 1)

The body of the adjournment, not compared before, was read against the scans by Claude and two Sonnet
readers: "Miesiąca", "Uczynioney", "kładamy" corrected; otherwise the transcription stands. Left with the
editor (to-do t955): "Limituiemy" (two readers see Limiduiemy). The signatures' "manu propria" is the
expansion of "mppria", for the Latin audit.

### The editor's spot sheet of 2026-12-02 (to-do t955, t956)

The editor confirmed "Limituiemy".
