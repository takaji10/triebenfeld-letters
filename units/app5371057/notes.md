# 53/71/0/-/57 (APP)

One court file: 1 document on 21 pages, plus the title page, 1806-1811. The
hereditary-lease contract between the Prince of Hohenlohe-Ingelfingen and the
settler Christoph Erbet over one Magdeburg Hufe of the Trąbczyn forest, with
what was filed with it.

## Provenance

Archiwum Państwowe w Poznaniu (State Archive in Poznań), signature
53/71/0/-/57; the first holding in this edition from Poznań. 22 scans, one page
each (0001-0019, 0021-0023); capture 0020 is not among them, and the text runs
on from 0019 to 0021 without a gap, so it was a blank page or was not
photographed. The scans need no cropping (editor, 2026-09-30): they were copied
unchanged into raw_dir/processed/ as <capture>_a.jpg and staged from there,
without crop_scans.py or split_spreads.py.

## Transcription

One file per page, matched to the scans by the editor, named <seq>_<capture>.txt
and kept here as <capture>_a.txt (0020_0021.txt -> 0021_a.txt). Imported with
the pairing declared, so every page carries its [PAGE] marker.

## Documents

One document (editor, 2026-09-30: split further it gets too granular). The
title page (0001) is front matter. The package, in the order it is bound:

- pages 1-12 (0002-0013): the protocol of the Trąbczyn patrimonial court, Actum
  Marianton, 31 March 1806 (the date written out in words). Triebenfeld, for
  the Prince, lets the Hufe to Erbet for 100 rt entry money and 30 rt a year,
  in sixteen paragraphs. It ends with the court's order of 23 May 1806 to
  engross it.
- pages 13-14 (0014-0015), in Polish: Hawich to the peace court of the Konin
  district, Drzewce, 28 March 1811, handing over the file on the Tribunal's
  order, with a bill of costs (9 Tal. 18 dgl.) to be recovered from Erbet.
- pages 15-19 (0016-0021): the powers of attorney filed as Triebenfeld's
  legitimation. A blank special power of attorney, and a copy of the Prince's
  general power of attorney (Guhrwitz, 19 February 1805), certified at
  Marianton on 31 March 1806.
- pages 20-21 (0022-0023): the engrossment of the contract and its two
  covering notes, Marianton, 23 May 1806.

Dated by the contract that heads it (31 March 1806), as 14526 dates its
packages. Recorded as German; the Polish pages are named in the translation
note. It was first built as four documents with relations between them, and
merged the same day.

## Quirks worth knowing

- Marianton, where the court sat, is Mariantów (gmina Zagórów, powiat
  słupecki), in the area of the former gmina Trąbczyn. It is in places.yml as
  `mariantow`. The same name in 9454 (letter 136) and 14526 is now indexed too.
  It had been in the name seeds as a person; that seed is dropped.
- 14526's Trąbczyn lease contracts (documents 6-16) use the same formulas, from
  the same court, in the same weeks, and are the witness for most corrections.
- The contract's paragraph numbers read VII twice and had no IX. The editor
  read the scan (2026-09-30): the second is §. VIII, and §. IX is on the page;
  the missing heading line was added, and the numbering now runs I-XVI.

## Corrections (2026-09-30)

52 fixes, each with a witness (transcription_decisions.csv): formulas from the
14526 contracts (Mühlenzwange, Vorkaufs Recht, böser Leute, Verzicht, fremdes
Getränke, verzinset, unurbaren, wohlbedächtig, dawider, listigen …); same-document
forms (Christoph, Einsaaßen, Trąbczyn, Sr Durchlaucht); line-end ¬ marks; one
compound written as a dash (real-Anspruch); pp read as zz in Wap¬pens; the
Polish closing formula (uszanowaniem). Three of the editor's [?] settled by a
witness (Kruge, dawider, Hochlöbl.). The words left as written are in
review/app5371057/unresolved.md.

## Index

People added: Christoph Erbet (`erbet`). Places: `mariantow`; Konin and
Drzewce now also match their Polish forms (Konińskiego, z Drzewiec).

## Damage

None recorded.

## Reading, translation and summaries (2026-09-30)

- Read whole by read_letters.py and checked by a second call ($0.30). The
  reading rated it "sound", proposed no corrections, and found no unsupported
  claim. The German summary was cut from 95 words to 79 by deletion only
  (summaries_de.yml; the reading record is in reading.json).
- Translated into English with --tag v2 ($0.42). The translator proposed two
  corrections that had a witness in the file: Piosztów -> Kosztów (the file's
  German bill is headed "Kosten Liquidation") and mualiegenden -> anliegenden
  (the file writes "anliegend"). Both were applied, and the document was
  translated again from the corrected German ($0.43). The English marks the
  garbled dues on page 5 and "Gütung" on page 6 as uncertain rather than
  smoothing them. The glossary flags were checked and are acceptable:
  General-Bevollmächtigter is "plenipotentiary", as the termbase's own gloss
  says.
- English summary: translated from the checked German summary by hand, not
  summarised afresh from the English (docs/NEW_UNIT.md 6).
- Published from v2 (`published_tag` in unit.yml).

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

The file is in German, except the letter and bill of costs of 1811, which are in Polish. One image in the archive's sequence is absent; the text continues without a gap.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive supplied 22 images, one page each. They are used as supplied, without cropping. The first is the file's title page.

### Transcription

The German and Polish text was transcribed by an AI system and supplied by the editor, one file for each page.

### Division into documents

The editor treats the whole file as one document, dated by the contract of 31 March 1806. Its parts are the court record, the letter of 1811, the powers of attorney and the issued contract, in the order in which they are bound.

### Corrections

An AI model (Claude) proposed corrections to the transcription. A word was changed only where an independent witness supported the change. Most witnesses here are the lease contracts in [[unit:oe1bu14526]], which were made before the same court in the same weeks and use the same formulas. Each change is logged with its reason. The contract's paragraph numbers were wrong at two points; the editor read the scan and the numbering was restored. Words that remain doubtful were left as transcribed.

### Summary and translation

The model read the document whole and wrote a German summary. A second, separate run of the model checked the summary against the text and shortened it. The English summary is a translation of the checked German one. The model also translated the document. Two corrections it proposed during translation had a witness in the file and were applied, and the document was then translated again from the corrected text. The English marks two garbled passages as uncertain.

## The scan check (2026-12-03)

The whole file read word by word against the scans (docs/SCAN_CHECK_PLAN.md, group 4), one holding at a
time: six pairs of Sonnet readers (a led and a blind reader, at most four pages, one pair at a time, every
band opened); Claude settled every difference on the bands. The readings of 2026-12-02 were not used.

- 33 corrections, each logged in transcription_decisions.csv: the garbled dues of § VI ("gesammten
  königlichen und andern geistlichen Abgaben"); a struck "bereits"; "mit eigenen Kosten"; the foot of p. 5
  "erhält, Je- / doch" (catchword, catchwords.yml); "aus dem Kruge" ("dem" above the line, "zu" struck); the
  catchword "tenden"; "a. u. s."; "bey E. Hochlöbl. Reg."; in the statement of costs of 1811 "2." and
  "5 Tal. 16 dgl." (the page's arithmetic); "Erbert"; "durch[?]" above the line on the printed form.
- **The power of attorney of 19 February 1805** (pp. 17-19) read also against Albert Breyer's copy of it
  (53/968/0/-/801, document 1): "in meinem Nahmen", "auseinander zu setzen", "am angemeßensten finden",
  "unverbrüchlich", "Kriegs". The copies differ on the patrimonial court's certificate: this one reads
  **31** March 1806 on the page, Breyer's 21 March. Kept as the page has it.
- **Added**: the court's fee notes in the margins of pp. 20-21 (office_notes.yml, one line per paper,
  Nro 1730-1733), at the editor's ruling of 2026-12-02; "exped" under Schenck's signature on p. 12.
- **Not changed, put to the editor (spot sheet review/app5371057/scan_check_57.csv): one Hufe or nine.**
  The blind reader read "neun Hufen schreiben Neun Hufen" (§ I), "die neun Hufen" (§ II) and "über neun
  Hufen" twice on p. 20; the led reader kept "eine Hufe". In this hand a final e and an n look alike; Claude
  first read "neun" on p. 2 and withdrew it: the contract's sums fit one Hufe (rent 30 Rthl a year, first
  half-year 15, the unredeemable half "15 Reichsthaler pro Hufe"), and p. 2 also has "von dieser einen
  Hufe". Erbet's biography, the summaries and the holding's page say one Hufe and wait on the answer.
- Also asked: the Protocollant's signature (p. 11, "Myrodow[...?]").
- Noted, not filled in: a vertical note in the left margin of p. 17, read in part by one reader only
  ("General[?] mit [...] 18 ggl[?] Stempel[?]"); p. 13's "Trąbczyn" may be written "Trąpczyn".
- **The spot sheet answered** (the editor, 2026-12-04, t962): **one Hufe**, in all seven places (§ I
  "eine Hufe schreibe Eine Hufe", § II, § III, § VI, "pro Hufe" on p. 5, and the court's two papers of
  23 May on p. 20). The transcription stands, and with it Erbet's biography, the summaries and the
  holding's page. The Protocollant's signature (p. 11) is "Ogrodowicz", the editor's own reading under
  "Something else", for "Myrodow[...?]"; the English follows.
