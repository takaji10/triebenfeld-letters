# III. HA MdA, III Nr. 12765 (GStA PK)

Twenty-four documents (thirty until 2026-11-23, below) on 48 pages, plus the
cover as front matter, 1814-1820: the Prussian foreign ministry's file on the
Prince of Hohenlohe's claim to be compensated for the Trąbczyn estates.
Imported, read, summarised and translated on 2026-10-01.

## Documents joined and renumbered (2026-11-23)

The editor: a page is shown once; a reply written on a letter's sheet is a
second voice of that letter's document, and an enclosure follows the letter's
pages in the same document; the holding is renumbered where documents are
joined (docs/DOCUMENT_MERGE_PLAN.md). Carried out by
`pipeline/review/merge_documents.py` from `intake/merges.yml`; the map is
`intake/merge_map.json`. **Everywhere below this section, numbers are the OLD
ones.**

| new | old | what |
|---|---|---|
| 1 | 1 + 2 + 3 | Triebenfeld's letter of 25 Oct 1814; Hardenberg's draft reply of 25 Nov 1814 beneath it (second voice); the enclosed copy of Hardenberg's letter of 14 May 1814 |
| 2-5 | 4-7 | |
| 6 | 8 + 9 + 10 | the Prince's letter of 12 May 1815; on its sheet the chancery's drafts of 6 June 1815 to the Prince and to Zerboni (one second voice: they share page 0012_a2) |
| 7-16 | 11-20 | |
| 17 | 21 + 22 | the ministry's drafts of 22 June 1816 to the widow von Brehmer and to Schöler, one after the other on page 0030_a2 |
| 18-21 | 23-26 | |
| 22 | 27 + 28 | Alopeus's note of 31 Jan 1820 and the copy of Prince Zajączek's report it encloses |
| 23-24 | 29-30 | |

What the joined-in parts' own records said, no longer a document's metadata
(the main part's date, place, type and correspondents stand): old 2 a draft,
Hardenberg to Triebenfeld, Wien 25 Nov 1814; old 3 Hardenberg to Triebenfeld
(a copy), Paris 14 May 1814; old 9 a draft, Hardenberg to the Prince, Wien 6
June 1815; old 10 a draft, Hardenberg to Zerboni, Wien 6 June 1815; old 22 a
draft, the ministry to Schöler, Berlin 22 June 1816; old 28 Zajączek to Emperor
Alexander (a copy), Warsaw 4 June 1819. Their relations inside the joined
documents (2 answers 1, 1 transmits 3, 9 answers 8, 10 transmits 8, 27
transmits 28) are dropped; their other relations are kept under the new
numbers. The summaries of the joined documents are the parts' checked
summaries joined (`intake/merges.yml`, `summaries:`).

## Provenance

Geheimes Staatsarchiv Preußischer Kulturbesitz, Berlin, III. HA Ministerium der
auswärtigen Angelegenheiten, III Nr. 12765 (older marks on the cover: AA. III
Rep. 8 Nr. 4096; R. XI n. 175 a 2). 46 scans, each an opening of the file
photographed flat; the cover (0001) is a single page.

- **Blank, left out** (no transcription; two carry the archive's slip "Es folgen
  leere Seiten"): 0002, 0009, 0017, 0024, 0034, 0035, 0038, 0045, 0046.
- **Pages.** Only a written side of an opening is a page. `_a1` is the left
  side, `_a2` the right. The editor places the fold on every opening
  (`review_folds.py`); unwritten halves go to `processed/_blank_halves/`.
  - both sides written: 0008, 0012, 0013, 0019, 0022, 0023, 0027, 0029, 0040,
    0041, 0042
  - left only: 0014, 0031, 0043
  - right only: the other 22 openings
- The ruler and dark border are left on the images.

## Transcription

The editor's files, one per scan, stay in `<raw_dir>/transcription/`.
`intake/build_pages.py` turned them into `transcriptions/<page id>.txt`,
`office_notes.yml` and `review/<slug>/document_boundaries.csv`, and records
which source line went where. It was run once; corpus.txt has been corrected
since, so do not run it with `--write` again.

- The source marks the change of side with a blank line on six scans. On five
  more (0019, 0022, 0023, 0027, 0029) both sides are written with no blank
  line; where the text crosses the fold was read off the scan.
- **By paragraph, not by line** (rulings.yml `pages: by_paragraph:`): the
  French pages 0007, 0008, 0010, 0016, 0039-0041 and the left of 0042. Each
  corpus line is a paragraph of the manuscript; the site says so on the page.
- The received mark at the head of several letters ("C. 558 pr. 31. Dec.
  1814", "C. 1527 pr. 24 Mai 1815") is on the scan but not in the
  transcription, and was not added.

## Office text

The file keeps incoming letters with the ministry's work written on them.

- **A reply drafted on the page is its own document** (2, on Triebenfeld's
  letter 1; 9 and 10 beside the end of the Prince's letter 8).
- **Shorter marks by the receiving office** are listed in `office_notes.yml`
  and shown under "Written by the receiving office". They stand at the end of
  their document's part of the page (editor, 2026-10-01), wherever they are on
  the sheet. Nine blocks: on documents 1, 4, 6, 14, 19, 23, 25, 27, 30. The
  longest is the opinion written down the margin of Zerboni's report (14).
- A draft's own registry marks (journal number, "mund.", "abg.", paraphs) are
  part of the draft and are not marked.
- In document 2 the two paraphs the source gives after the salutation of
  letter 1 were moved under the draft, where they stand on the page.

## The documents

| No. | Pages | What it is |
|---|---|---|
| front | 0001 | The file's cover |
| 1 | 0003 | Triebenfeld to Hardenberg, Vienna, 25 Oct 1814 |
| 2 | 0003 | Draft reply to Triebenfeld, Vienna, 25 Nov 1814, written beneath 1 |
| 3 | 0004 | Copy: Hardenberg to Triebenfeld, Paris, 14 May 1814 (enclosed in 1) |
| 4 | 0005 | Triebenfeld to Hardenberg, Vienna, 2 March 1815 |
| 5 | 0006 | Draft reply to Triebenfeld, Vienna, 17 March 1815 |
| 6 | 0007-0008 | The Prince to Stein, Sławięcice, 12 April 1815, French |
| 7 | 0010 | Draft reply to the Prince, Vienna, May 1815, French |
| 8 | 0011-0012 | The Prince to Hardenberg, Sławięcice, 12 May 1815 |
| 9 | 0012 | Draft reply to the Prince, Vienna, 6 June 1815 |
| 10 | 0012-0013 | Draft to Zerboni, Vienna, 6 June 1815, asking for a report |
| 11 | 0013-0014 | Earlier draft reply to the Prince, May 1815, cancelled ("cessat") |
| 12 | 0015 | Fair copy of 11, not sent |
| 13 | 0016 | Fair copy of 7, French |
| 14 | 0018-0019 | Zerboni's report to Hardenberg, Poznań, 2 Nov 1815 |
| 15 | 0020 | Decree on the report, 20 April 1816 |
| 16 | 0021-0022 | Draft to the Prince, Berlin, 20 April 1816 |
| 17 | 0022-0023 | Draft instruction to Schöler at St Petersburg, 29 April 1816 |
| 18 | 0025 | Registry note, 3 and 5 May 1816 |
| 19 | 0026-0027 | The widow von Brehmer to Hardenberg, Sommerfeld, 26 April 1816 |
| 20 | 0028-0029 | Minute: resolution for her and a further instruction to Schöler, June 1816 |
| 21 | 0030 | Draft to the widow von Brehmer, Berlin, 22 June 1816 |
| 22 | 0030-0031 | Draft to Schöler, Berlin, 22 June 1816 |
| 23 | 0032 | The widow von Brehmer to the ministry, Sommerfeld, 25 July 1816 |
| 24 | 0033 | Draft to her, Berlin, 10 Aug 1816 |
| 25 | 0036 | Schöler to the ministry, St Petersburg, 23 Nov 1816: the refusal |
| 26 | 0037 | Draft to the Prince, Berlin, 22 Dec 1816 |
| 27 | 0039-0041 | Note of the Russian envoy Alopeus to Ancillon, Berlin, 31 Jan 1820, French |
| 28 | 0041-0042 | Copy: Prince Zajączek's report to the Tsar, Warsaw, 4 June 1819, French |
| 29 | 0042-0043 | Draft to Minister von Schuckmann, Berlin, 13 May 1820 |
| 30 | 0044 | Schuckmann to the ministry, Berlin, 19 May 1820 |

Dates are the documents' own datelines (`dates.read` where the parser could not
reach them). Senders and recipients are in `correspondents.json`, each with its
reason. 12 and 13 are recorded as duplicates of 11 and 7.

**Links to 9454.** No letter here is also in 9454. The widow von Brehmer's
5,000 rt is entry 66 of the creditors' register (9454 document 303), and the
Seehausen debt is named in 9454 letters 24, 179a and 191. Triebenfeld's letters
from Vienna in 9454 (286, 288, 290, 6) report the same business to the Prince.

## Corrections (2026-10-01)

Twelve, each with a witness, in `transcription_decisions.csv`:
Staegemann -> Stägemann (twice); Küsler -> Küster; "M. S. S.[?]" -> "Ns. S. D.";
[?]tlope[?] -> Alopeus; Schuermann and Scheuermann[?] -> Schuckmann; "[18]16" ->
"[18]20" under the letter of May 1820; Schoder -> Schoeler; Szettleiver ->
Szettlewek; Sagen -> Eugen.

The ministry's drafts are in a hurried chancery hand and are badly read; nine
are marked `rough` in rulings.yml (5, 9, 10, 15, 16, 20, 22, 26, 29).

## The correction pass (2026-10-01)

193 words corrected (187 from the list, 2 at line ends, 4 edited directly), each with
its witness, listed with reasons in
`review/<slug>/rulings_corrections.py` and logged in
`transcription_decisions.csv`. What counted as a witness here:

- **The file's own twins.** Draft 11 against its fair copy 12; the French
  draft 7 against its fair copy 13; the minute 20 against the drafts 21, 22 and
  24 written from it in the same words; decree 15 against draft 17; draft 29
  against Schuckmann's answer 30, which repeats its phrases; draft 10 against
  Zerboni's report 14.
- A fixed formula (the closings, "anheim geben", "nach Lage der Umstände",
  "vorzulegen"), a non-word one slip from the only word that fits, or a
  sentence with one reading.
- Approved patterns: Ewr/Ew. before Durchlaucht (four times).
- Line ends: `¬` on words broken at a line end, and eight line-break decisions
  held by hand where the resolver took one word for two.

Four changes span more than one word and were edited directly: the cover's
"Besetzungen" -> "Besitzungen" (L8, as at L1037); "un venable" -> "convenable"
(L154, the word is broken over a line in the manuscript); "im mittelbar" ->
"unmittelbar" (L510); "du Sa Majesté" -> "de Sa Majesté" (L945).

**The editor's check (2026-10-01).** A random spot sheet of 20 of the 173
corrections that can be checked on the page: all 20 correct. Eight changes where
one real word replaced another (komme -> Konin, sich -> lieh, Südpreuß ->
Einspruch, Gesellschaft -> Gesandschaft, Euern -> Innern, immer -> einer, fund ->
sind, Hochhaltung -> Hochachtung): all eight confirmed. Of nine words left as
written, the editor read six on the scan, now applied: Uebereinkunft (L38),
Erfolg (L512), ingrossirten (L637), ersehen (L889), Note (L909) and the treaty
year 1815 for "1813" (L1001). Three the editor could not tell and they stand:
"Wort" (L37), "en[?]ire" (L173), "Magistel" (L271).

Left alone: the writers' own spelling and grammar, figures and dates, the
French and Polish forms of names in French text (Trąpczin, Prussiemski), and
every passage too garbled to have a witness. Those are listed in
`review/<slug>/unresolved.md`.

## Signatures and paraphs

Read on the scans against the file's own names and the offices held.

| As transcribed | Where | Reading | Standing |
|---|---|---|---|
| Küsler | 1, office note | Küster, of the Chancellor's chancery at Vienna | applied |
| [?]tlope[?] | 27 | Alopeus, the Russian envoy at Berlin | applied |
| Scheuermann[?] | 30 | Schuckmann, minister of the interior | applied |
| Fr. von Schöler | 25 | as read: the envoy at St Petersburg | confirmed |
| Ns. S. D., N. S. D., M. S. S.[?] | 5, 9, 10, 11, 16 | not a name: "Namens Seiner Durchlaucht", in His Serene Highness's name | applied |
| M. v. Z. M. Y[?]S., M. d. a. A[?]. HS., M. v. St[?]. 3[?] S. | 22, 24, 26 | not a name: "M. d. a. A. 3te S.", the ministry and its third section, written out on 17 | applied (editor, q08: 3te S.) |
| [H?], Hy[?], [Hy?], H[?], H., Hoym[?] (1814-16) | 2, 4, 5, 11, 16, 17, 26 | Hbg: Hardenberg's paraph, each time with the day and month | applied (editor, q01, on 5; the rest by comparison, hand 1) |
| [V?], [?]. (1814-15) | 2, 5 | Stg.: Stägemann's paraph | applied (editor, q02, on 5; the same mark on 2) |
| Hoym, Hoym[?] with a date (1816-20) | 22, 24, 29, 30 | Hoffm.: an official Hoffmann, probably the counsellor Johann Gottfried Hoffmann. Not Minister Hoym, who died in 1807 | applied (editor, q03, on 22; the same mark on the others) |
| Ba[?] | 29 | Bal[an]: the editor reads Bal, and after the comparison confirmed the hand as Balan | applied (q09, confirmed) |
| B. standing alone, St., H[?]. | 20, 22, 23, 24, 26 | B[alan].: the two-stroke initial that closes the decrees and initials the drafts; written out Bal on 29, so Balan | "St." and "H[?]." changed to B. by comparison, hand 4; the editor confirmed hand 4 is Balan |
| B. before a date | 20, 23, 25, 30 | not a name: Berlin, as in "B. 18. Juny 16." | as read |
| Stein[?], 7 May 1816 | 19, office note | Stgm: Stägemann (the editor: "Htgm, Hgm, Stgm?"). Not Jordan, as I first guessed | applied by comparison, hand 2 |
| [Unterschrift] | 14, office note | Stg.: the same hand (the editor saw it matches 19) | applied by comparison, hand 2 |
| Bever, Strenger | 18 | registry clerks; Bever also signs in Rep. 7 C Nr. 3570 | as read |

The editor answered the questions on 2026-10-01 (`review/<slug>/open_queries.csv`,
answers in `query_answers.json`). Thirteen lines changed, logged in
`transcription_decisions.csv`, except the three closing-formula lines, which were
edited directly because they change several words at once: "M. v. Z. M. Y[?]S.",
"M. d. a. A[?]. HS." and "M. v. St[?]. 3[?] S." all now read "M. d. a. A. 3te S.".

**The comparison (2026-10-01).** The editor could not tell four marks alone, so
every paraph in the file was cropped and laid side by side:
`review/<slug>/signatures/index.html`, built by `intake/signature_sheet.py`.
They sort into four hands, and each unread mark falls into one:

1. A tall initial with a day and month: Hardenberg (the editor's Hbg.). Ten
   times, on every draft written in his name from 1814 to 1816, and on neither
   draft of 1820.
2. "St" in one stroke, then g: Stägemann (the editor's Stg.). Beside
   Hardenberg's at Vienna, and under both marginal opinions of 1816.
3. Hoffm and a date, 1816 and 1820.
4. Two tall strokes joined, once written out "Bal": Balan, the official the
   papers were assigned to. It follows the place and date of each decree.

Eight more lines were changed on that evidence, each logged with its reason.
The editor looked at the sheet and agreed with all four hands, with Alopeus,
and with "B." before a date being Berlin (2026-10-01). The paraphs are therefore
expanded in brackets in the text: H[arden]b[er]g, St[ä]g[emann] and
St[ä]g[e]m[ann], Hoffm[ann], B[alan], and B[erlin] before a date. No "Hoym"
remains in this unit. Decrees 15 and 20 are recorded as Balan's and the registry
note 18 as Bever's. Two of Balan's paraphs are on the scans but not in the
transcription (under decree 15 and at the right of document 30) and were not
added. The general lessons are in `docs/GOVERNMENT_FILES.md`.

## The reading (2026-10-01)

Every document was read whole and the reading written to `reading.json`
(`intake/reading_record.py` holds it in editable form): notes in English on who
writes to whom about what, legibility, 113 statements each tied to its lines,
and 99 words still suspected of being misread. It was made in the working
session, not by the paid `read_letters.py` run, so it has not had that tool's
second, independent check of each statement; the line references and every
figure were checked by script. The German summaries were written from it (below).

Worth knowing from the reading:
- **Triebenfeld was dead by 13 April 1816.** Stägemann's opinion in the margin
  of Zerboni's report calls him "der verstorben v Triebenfeld" and says Leixner
  "auch" has died. His last letter in 9454 is of 31 January 1816 (letter 301).
  **The note's "13 April" has no year; it is 1816** (the editor, t125, 2026-12-01).
  Not earlier: the report reached Paris on 18 November 1815, and Triebenfeld was
  writing from Blizanów until 31 January 1816 (letter 301, the last of a run of
  letters since 19 December 1815; it congratulates the Prince "an den heut
  wichtigen Tage", his birthday, which letter 229 of 27 January 1812 also fits;
  in the winter before he was in Vienna). Not later: the decree that acts on the
  report is of 20 April 1816 (document 11), the drafts it orders were signed on
  28 April (12, 13), and the report was passed to the third section on 3 May 1816
  (14). The "Paris 18 Nov 1815" above the note is another thing, the chancery's
  mark of receipt. Stägemann's lines read "Bln 13 April" on the scan.
  **His note was read again on the scan and corrected** (the editor's yes, t952,
  2026-12-01; `intake/changes.yml`): the reading of 2026-10-01 had already
  suspected "Hauptbank", "intabulirten Capitalien" and "für den Fürsten".
- The Prince is "verstorben" in the papers of 1820; his heirs make the claim.
- Zerboni thought the claim nearly worthless (Trąbczyn run down and loaded
  with debt), and the ministry passed it to St Petersburg only as a matter of
  grace, "without pressing it"; the draft to the Prince says it was supported.
- The transcription left out words the scans have. In document 6 the clause
  with the sum the Prince paid to redeem the estates was added at the editor's
  wish (2026-10-01): "et 6000 écus de fraix, de payer une somme de 55000 écus".
  The figure is read on the scan and proved by the letter's own sum: 55000 and
  6000 are "ces deux sommes ensemble 61,000". Still not added: in document 7
  "mais je l'engage à attendre", in document 17 a struck-out passage about
  Sokolnik.

**Metadata and authorities (2026-10-01).** Sender, recipient, date, place,
language, type, relations and estates in focus are set for all thirty documents
(rulings.yml, correspondents.json). People and places named are tagged from the
authorities; added for this unit: people Stein, Schöler, Balan, Küster, Alopeus,
Ancillon, Zajączek, von Brehmer, Seehausen, Eugen von Württemberg, Hoffmann,
Sobolewski, Strenger, with identities for Zastrow and Simon and the Tsar's and
Miączyńska's forms in this file; places Sommerfeld, Boleslawice, Nowawies, Łazy,
and the spellings Brzyze, Osziny, Miedzeris. In document 19 "Michaelis" was
corrected to "Michaline" from the scan: it had tagged the merchant Michaelis.
Themes are the editor's to assign and none is set.

**German summaries (2026-10-01).** Drafted from the reading
(`intake/summaries_draft.py`), then checked by the paid second call
(`read_letters.py --verify`, 30 checks, $1.22), which may only cut or weaken.
`summaries_de.yml` holds the checked text. It changed eight summaries:
- the kind of paper was cut where the text itself does not state it ("Entwurf"
  in 2, "Reinschrift" in 12 and 13); the page still shows the type;
- a name the text does not spell out was cut (Stein in 9, where the line is
  garbled; Hardenberg in 15, where the text has only "S. Durchlaucht");
- a promise was weakened to what is written (11: it would be a pleasure to find
  an occasion; 21: should the Emperor declare himself inclined);
- 23: the direction on the widow's letter was cut to its legible part.
Fifteen statements in `reading.json` carry the check's verdict and reason. Two
of mine it caught were corrected: in 27 it is the envoy, not the Emperor, who
asks the ministry to inform the petitioners; in 14 the King is "inclined" to
compensate the donees, no more. The English summaries were translated from
these (next section).

## Translation and English summaries (2026-10-01)

- **Translation:** all 30 documents, tag v2, run live (at most $4.25 by the
  tool's readout). The mechanical check blocks nothing. The translator was
  given each document's reading notes and doubtful words, and a label line
  before office text, which the English carries as "[Written by the receiving
  office:]" (`translate.py`, OFFICE_MARK).
- **Edited in the cache, not re-translated:** Balan's title where it came out
  wrong ("Decree: Mr Privy Councillor Balan" -> "Assigned to: Councillor of
  Legation Balan"; "Councillor of the High Court" -> "Councillor of Legation");
  the widow's style ("the widow of Colonel von Brehmer"); "Grand Duchy of
  Posen" kept as the name of the state (document 28 had Poznań).
  `uncanonical_names.py` still reports that phrase twice; it stands.
- **English summaries:** translated from the checked German ones
  (`summarise.py --from-german`, $0.55).
- **The translator's proposals for the German** (`transcription_fixes.py`): 94
  open, nearly all the same words already listed in `unresolved.md`, with the
  same readings. They rest on sense or on chancery formulas, in the rough
  drafts; none was applied. A dozen formula readings ("erwiedere ich auf",
  "Zurückgabe der Beilagen", "geehrtesten", "behalte mir vor") would be worth
  a spot sheet if the editor wants the drafts improved; applying them makes
  those documents' English stale.

## Still to do

- The words logged in `review/<slug>/unresolved.md`, should the editor want
  to read any of them on the scan.

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

Twelve documents are drafts of outgoing letters, bearing the paraphs of the officials who approved them [[2, 5, 7, 9, 10, 16, 17, 21, 22, 24, 26, 29]]. Three drafts are written on the incoming letter to which they reply [[2, 9, 10]]. One reply to Hohenlohe-Ingelfingen exists as a cancelled draft and its fair copy, which was not sent [[11, 12]]. The paraphs are those of Hardenberg, the Councillor of State Stägemann, and the officials Hoffmann and Balan; they are expanded in square brackets [[5, 22, 29]]. The documents are in German, except five in French [[6, 7, 13, 27, 28]]. The drafts are written in a cursive chancery hand, and several are transcribed imperfectly; this is noted on the page of each document concerned.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive photographed the file as 46 openings, two facing pages at a time. Nine blank openings were left out. Every other opening was cut at its fold, and only a side with writing on it became a page: 48 pages and a cover. The editor placed each fold line.

### Transcription

The German and French text was transcribed by an AI system and supplied by the editor, one file for each scan.

### Division into documents

Each letter, draft or note is one document, thirty in all. A reply drafted on an incoming letter counts as a document of its own. Shorter marks made by the office that received a letter, such as who it was passed to or what should be answered, stay with that letter and are shown at its end under a label, "Written by the receiving office". Dates are taken from each document's own dateline.

### Corrections

An AI model (Claude) went through the transcription and proposed corrections. A word was changed only where something other than the model's sense of the sentence supported the change. These were a second copy of the same text elsewhere in the file, a fixed formula of the chancery, or a misspelling one letter away from the only word that fits. 193 words were corrected this way. Each change is logged with its reason. The editor checked a random twenty against the scans and found all twenty right, then ruled on the doubtful ones by looking at the page. A passage too garbled to settle was left as it stands. Nine drafts are still rough and are marked as such.

### Paraphs

Officials initialled drafts instead of signing them, and the transcription read these marks badly. Every one was cropped from the scans and laid side by side. They sort into four hands, which the editor confirmed as Hardenberg, Stägemann, Hoffmann and Balan, and the names are filled out in square brackets. An earlier reading of one mark as "Hoym" was dropped: a minister of that name had died in 1807.

### Addition from the scan

In the letter of Hohenlohe-Ingelfingen to Stein the transcription had left out a clause giving the sum he paid to free the estates from debt. It was read on the scan and added at the editor's wish, and the letter's own arithmetic confirms the figure [[6]].

### Reading and summaries

The model read each document whole and recorded who writes to whom, what is said, how legible it is and which words it doubts. German summaries were written from that reading and then checked by a second, separate run of the model, which was allowed only to cut or weaken a statement the text does not bear out. It changed eight summaries. The English summaries are translations of the checked German ones.

### Translation

The model translated each document with its reading notes and doubtful words in front of it. An automatic check then confirms that every figure, every name and every mark of doubt in the German has survived into the English. A few titles and names were then corrected by hand in the English. A translation can only be as good as the transcription under it: where a draft is badly read, its English is uncertain too.

### Open points

Some words remain unread and are listed for the editor. A few clauses and office marks that are on the scans but not in the transcription have not been added. No themes have been assigned to these documents.

## The scan check of 2026-12-02 (docs/SCAN_CHECK_PLAN.md, group 2)

Every page but Stägemann's note of 1815 (corrected 2026-12-01) was read against the scans by Claude and two
Sonnet readers (one led, one blind) and corrected where the page is plain: 120 places, the record in
`transcription_decisions.csv` and `intake/changes.yml`; the English (53 corrections in
`reference/english_corrections.yml`) and the summaries follow. The worst page was Hardenberg's draft of
6 June 1815 (0012_a2), whose transcription was barely German ("Ihrer geringsten Schreibes", "Vorhaus"); the
Minister of State there is Stein ("H. St. M. Frhr. v. Stein ... vom 12 April", as the cover to Zerboni below
it and the French draft say). Skipped words put back: "mais je l'engage à attendre" (0010_a2), "zur
Kenntniß" (0033_a2), "auf" (0037_a2). Struck words taken out (laut, the first nicht, sich, ergebensten,
wor-den, "ich daher von"). The figure 55000 écus (0008_a1) stands against a reader's 53000: the letter's
own sum, 6000 + 55000 = 61,000, proves it. The date of the decree of June 1816 is the 15th, as the rulings
already had it. Kept as the edition's: the standardised Trąbczyn (EDITORIAL_RULES), the Polish names.

Not a gap: in Hardenberg's draft of 20 April 1816 (0021_a2, 0022_a1) a passage in the main column ("da
dieselbe dem königlichen Gesandten vorerst nur im Allgemeinen hat angekündigt werden können, wird es mir
jedoch zu einem besondern Vergnügen gereichen ... förderlich werden zu können") is struck through with
vertical strokes and replaced by the insertion E in the margin; both readers reported it as skipped lines.
The catchword "einem" at the foot of 0021_a2 belongs to it.

The registry marks and receipt stamps in the margins (C. 558. pr. 31. Dec. 1814, Z. 23/11, the numbers
5034, 8003, 805 and others) were left out by the transcription and are not added; the editor is asked
(to-do t956). Left with the editor (t956): "geneigtesten[?]" (0012_a2), "hiesige" (0012_a2), the pencilled
"3" in the fair copy's date (0015_a2), "zu erneuern[?]" (0022_a1), "Szettlebeck" as the widow writes it
(0026_a2, 0027_a1), "betrachten muss" (0023_a1).

### The editor's spot sheet of 2026-12-02 (to-do t955, t956)

Readings: "auch hierin[?] Ihren Wünschen" (0012_a2; the editor reads "hierin", not certain; the "in"
before it is struck with "diese Angelegenheit"); "Szettlebeck" twice in the widow von Brehmer's
petition, as she writes it (the place pattern of Szetlewek takes the form); confirmed: the blank day of
the fair copy of May 1815, "betrachten muss", "Schroener"; not settled: "geneigtesten[?]", "zu
erneuern[?]".

**The registry marks added** (the editor: "Add the marks where they stand"): every mark and stamp the
two readers found in the margins, read by Claude on the crops: the receipt marks at the head of the
letters ("C. 558. pr: 31. Dec. 1814.", "C. 605. pr: 10. März 1815.", "C. 1094. pr: 23. April 1815."
with "Vom Minister Stein erhalten." and Hardenberg's "Hg. 28/4."), the red pencil "Warschau." on
Triebenfeld's letter, the drafts' journal marks ("J 23/11.", the oval stamp "Z. 23/11.", "abgez
25/11.", "C. 16/3.", "17/3. ind.", "Z. 4/6.", "abg. 15/6 c. alt.", "md.", "2961."), "cessat." with
"St." on both fair copies of May 1815 (the two letters were not sent; the draft says why: "Ceſsat et
vid. die anderweite Verfügung vom 6. Juny 1815"), and the registry numbers at the feet of the later
drafts (5034, 8003, 1893, 805). A receiving office's mark joins its document's block in
`office_notes.yml`; a draft's marks stand with the draft. Left out: the diagonal note in the margin of
the draft of 13 May 1820 ("in Abschrift ..."), only partly legible, and a paraph beside the address of
the draft of 6 June 1815. Uncertain letters keep their [?] ("Mund.[?] 16/3.", "W[?]. 12. md.",
"Z[?]. P. mit 16."). The English carries the marks, "pr." as "received".

## Document 12: the struck-out passage (2026-12-14)

Read on the page while checking to-do t976 (not part of the transcription: struck text is not
transcribed). The draft to Hohenlohe first went on, after "zu verfolgen": "da dieselbe dem Königlichen
Gesandten vorerst nur im Allgemeinen hat angekündigt werden können, wird es mir jedoch zu einem besondern
Vergnügen gereichen noch fernerhin Gelegenheit zu finden, der Erfüllung von Ew. Durchlaucht Wünschen
förderlich werden zu können." It is struck through; the margin supplies the wish for success, and, after
"zu bringen", the promise "und Ihre desfallsigen Anträge bestens zu unterstützen". The draft and the
instruction to the envoy (document 13) both carry the signing note "28/4".

## The writers of documents 1 and 6 (2026-12-19)

- **Document 1** (the letter of 25 October 1814, 0003_a2): the main text is Triebenfeld's (writer 1). The registry marks at the foot ("C. 558. pr: 31. Dec. 1814", "Warschau", "No. 569", "J 23/11", "Z. 23/11", "abgez 25/11", with the delivery note "abgegeben ... Küster") are the receiving office's: one routine block (`office_notes.yml`, 9 lines). Stägemann's reply, "Wien d. 25 Nov [18]14" to the initials "St[ä]g[emann]" and "H[arden]b[er]g" (12 lines, `hand_notes.yml`), is writer 2 ("Stägemann's reply"); before this the first four marks had been lumped into the reply and its last three lines had stayed in the main text. The two initials under it are signatures, not a third writer.
- **Document 6** (the letter of 1815 with the chancery's drafts): the two draft replies on 0012_a2 and its continuation on 0013_a1 are one hand (same slant, letter forms and ink at the same scale), a draftsman who signs nothing: writer 2 in both blocks, untitled ("Writer 2:").
