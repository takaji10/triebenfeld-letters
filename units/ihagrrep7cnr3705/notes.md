# I. HA GR, Rep. 7 C, Nr. 3705 (GStA PK)

One document on 17 scans, plus the title page, 1805: Triebenfeld's petition to
the King for the sequestration of the Olesnica estate.

## Provenance

Geheimes Staatsarchiv Preußischer Kulturbesitz, Berlin, I. HA GR, Rep. 7 C,
Nr. 3705; the first holding in this edition from the Secret State Archives.
18 scans: 0001 is the file's title page ("Acta wegen des von dem Fürsten zu
Hohenlohe Oehringen verErbpachteten Guts Olesnica"); 0002-0018 are two-page
spreads photographed open.

## Transcription

One file per scan, a spread transcribed as one piece. So the scans are not
split: each was copied unchanged into raw_dir/processed/ as <capture>_a.jpg,
and a "page" here is a spread. The transcriptions came as
<seq>_I_HA_Rep_7_C_Nr_3705_<capture>.txt and are kept with _a added.

## The document

- `letter`, Breslau, 18 September 1805 (dates: read). Triebenfeld, as general
  plenipotentiary, writes to the King in the Prince's first person.
- On 22 February 1804 the Prince let Olesnica, part of the Trąbczyn and
  Zagórów lordships, in hereditary lease to Johann Giese, Johann Bagans and
  Friedrich Gietzinger: 20,000 rt entry money in two halves, 2,000 rt a year,
  sub-letting only with his consent. They paid the first half out of the
  sub-lessees' money, then stopped paying. The Chamber refused to confirm
  the contract under the new cabinet order. Three suits were brought
  (Criminal-Rath Mondro). The Kalisch government refused sequestration on
  13 and 20 August 1805, and the petition answers both resolutions point by
  point from the Allgemeines Landrecht and the Gerichtsordnung, asking the
  King to call in the files and order the sequestration.
- The marginal letters (A)-(H) are enclosures that are not in this file.

## Corrections (2026-09-30)

18 fixes with witnesses; see review/ihagrrep7cnr3705/unresolved.md for what
was left.

## Index

- People added: Johann Giese, Johann Bagans, Friedrich Gietzinger (full names
  from 14525), Cabanis (the Oberförster of 9454, never indexed before: 33
  mentions), Mondro, Winitzki. Olesnica now matches "Olesnize".
- A fix for all holdings: the catch-all "August" name candidate is dropped.
  It counted the month and Triebenfeld's middle name as a person. It is
  replaced by an entry for Fürst August, the heir, matched only after a title
  (36 mentions).

## Damage

None recorded.

## Reading, translation and summaries (2026-09-30)

- Read whole and checked ($0.27): rated "sound". The check cut the lessees'
  first names from the summary, which are known from 14525, not from this
  letter. One correction with a same-letter witness was applied
  (Erbeinsrückstand -> Erbzinsrückstand). German summary 73 words.
- Translated with --tag v2 ($0.42). Of the translator's four proposals, one
  was applied: "allerunterthänigst eben gehorsamster" -> "treu gehorsamster",
  Triebenfeld's standing closing formula (28 times in 9454). It changes one
  word, so the English was edited to match ("most faithfully obedient")
  rather than re-translated. The others (Revencie, hätte, nunmermehr) rest on
  sense or grammar and stay as written.
- English summary translated by hand from the checked German one. Published
  from v2.

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

A fair copy in German. The letters A to H in its margin refer to enclosures, which are not in the file. The file contains no reply to the petition.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive photographed the file as eighteen images: a title page and seventeen openings of two facing pages. The openings were not cut, because the transcription treats each opening as one piece. A page here is therefore one opening.

### Transcription

The German text was transcribed by an AI system and supplied by the editor, one file for each scan.

### Corrections

An AI model (Claude) proposed corrections to the transcription. A word was changed only where an independent witness supported the change, such as the same word spelled out elsewhere in the petition or a fixed formula. Each change is logged with its reason. One of them is the closing formula, which was restored from the form Triebenfeld uses in his other letters; the English was edited to match. Words that remain doubtful were left as transcribed.

### Summary and translation

The model read the document whole and wrote a German summary. A second, separate run of the model checked the summary against the text. It removed the lessees' first names, which are known from another holding and not from this petition. The English summary is a translation of the checked German one. The model also translated the document. Three corrections it proposed during translation rested on sense alone and were not applied.

## The scan check (2026-12-03)

The whole petition read word by word against the scans (docs/SCAN_CHECK_PLAN.md, group 4), one holding at
a time: five pairs of Sonnet readers (a led reader with the transcription, a blind reader with only the
images), at most four pages each, one pair at a time, every band opened (tool-use counts checked); Claude
settled every difference on enlarged crops of the bands. The readings of 2026-12-02 (written after a
usage-limit break) and the script built on them were not used.

- 23 corrections, each logged in transcription_decisions.csv. The ones that change the sense: "welcher
  **mir** durch die bisherige Weigerung" (p. 2, not "nur"); "nie be¬[richtiget]" (p. 14, not "nur": the
  lessees' title can never be entered); the Chamber's execution "17. gg. 11. pf. und **11** rt." (p. 3, a
  figure); "14. □R." (square rods, not "R[ute]."); "Schon oben habe ich erwähnt" (p. 11). The English follows
  in seven places (reference/english_corrections.yml).
- **The receiving office's marks on the first page** added as an office-notes block (office_notes.yml), at
  the editor's ruling of 2026-12-02: "d. 26. Sept[?] 1805", "antenen[?]" under the stamp, "10", and at the
  foot "[...]geschrieben[?]", "[...] eingegeben den 28[?]", "[...] 3719. Anl: von A. bis H.", "II", "708.".
  The prefix before 3719 and the first words of the foot lines are not plain and are not guessed.
  pipeline/numerals.py keeps a registry number before "Anl:" (or "Encl." in the English) ungrouped.
- "Mag¬ / deburgl." joined by hand in linebreak_decisions.csv (it was split before the check too).
- **Noted, not filled in**: on p. 7 (leaf 0008_a) a vertical stroke follows "im gesetzlichen Sinne", as if a
  word were to be inserted; no inserted word is visible on the opening.
- Kept as transcribed: one reader's readings the page does not show (among them the blind reader's
  "geringste" for "zweyte" twice on p. 13, in a passage it misread throughout); "ggl." on p. 12, its last
  letter not plain; the ą of "Trąbczyn", written with a descender.
