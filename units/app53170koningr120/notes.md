# 53/17/0/-/Konin Gr.120 (APP)

Two documents on three pages: entries of the Konin municipal court register,
14 March 1785 (a showing of injuries) and late 1786 (a report of citation).
Latin. Added on 2026-10-07 in the fifth Prusimski-era batch. Status
`translated`. Built and verified locally, **not published**.

**Read the docstring of `intake/holding.py` first.**

- Both entries read whole. Document 2: four skipped words restored; the
  wood is oak ("quercineae"), as in Prusimski's protest of 1778.
- Document 1 does not name Prusimski: it is in the edition because the man
  is a Trąbczyn subject and the editor transcribed it. Sarzyński is not
  identified.
- Document 2 dated to the year 1786 (November or December; basis shown).
- Six struck-out lines at the head of document 2 are not transcribed.

## Still to do

- Publishing, at the editor's word. (The folds are the editor's: reviewed on
  the fold page on 2026-10-07, 2 scan(s), 0 of them turned; saved in
  `intake/folds.json` and the pages cut again from it.)

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

Each entry stands among others on its page; the pages are shown whole and the other entries are not transcribed. Near the head of the second entry the clerk began another text and struck six lines through; they are not transcribed. The second entry has no dated heading on the photographed pages and is dated from the citation it reports.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The folder has two photographs of this book, each showing two facing pages. Each was cut at the fold; three of the four halves carry a transcribed entry and are shown whole. The photographs are from Skanoteka, the scanning project of the Polish genealogical society (skanoteka.genealodzy.pl), and carry its watermark across the middle of the image.

### Transcription

The editor transcribed the two entries and supplied them by paragraph, with the Latin written out. Six lines that the clerk struck out are not transcribed.

### Check against the scans

An AI model (Claude) read both entries whole against the scans and corrected 16 readings. Those that change the sense: Kinos "showed the bruises written below"; the wood sold to Tracholz is an "oak" wood, where a letter had been left unread and the English had pine; what Prusimski is to produce is a "document"; and four words that had been passed over near the end are restored. Each change is logged with its reason.

### Division and dating

Each entry is a document. The first is dated by the line "Actum in Conin" above it. The second has no heading on the photographed pages; the citation it reports is of 2 October 1786 and was served "on the second day of the month" of the entry, so the entry is of November or December 1786, and the document says so.

### Translation

The English is the editor's own translation and was not made again. It was changed in seven places where the text had been corrected.

### Summaries

The summaries were written in German from the Latin and translated into English. Each of their 7 statements was then checked against its document. All held.

## The Latin audit (2026-11-27)

Read by a Sonnet led reader on the original scans; Claude settled. Corrected the slip "Miniterialis". Ten of the cloud's eleven prepared expansions applied; "Actt~" was left with its tilde: "Act[oris]" would drop a t the clerk wrote, and the doubled consonant is written once only for a plural (`intake/unresolved.md`). Not changed: "a Judiciis Condescensoriali" on 624 verso (the two readers disagree between -iis and -io), the blotted day of the Piotrków date, "hippercausti".

**Nothing dropped: the king's titles** (the editor, 2026-11-27, on the audit's spot sheet: "Write the titles out in every royal citation if they were there to begin with ... You should not be considering dropping anything in the transcribed text, ever!"). Every "etc.", "&c" and "…" of the court books was read on the scan by two Sonnet readers, each place settled by Claude on the band (`intake/latin_audit_titles.json`, logged in transcription_decisions.csv). Leaf 624: the titles written out in full where the transcription had "Rex Poloniae etc."; the English of document 2 gives them.

## The headings of the sittings (2026-11-27)

The editor photographed and transcribed the heading of the sitting ("Actum in
...") that each undated entry stands under, with its page (to-do t915).
`sitting_headings.yml` keeps each heading as the editor wrote it, its page and
its English; the site shows it at the head of the entry's first page in every
view, marked "[p. ...]", set apart from the entry's own text (it is not on the
entry's page image). The entries are dated by them (`dates: sitting:` in
`rulings.yml`). Every heading's feast reckoning agrees with the weekday and the
day of the month it states, which checks the readings; where an entry's date
was a month or a year, it is now the day of its sitting.

- Document 2 was "the end of 1786"; its sitting is 5 October 1786.

## Document 1, two words (2026-12-26)

Read again on enlarged crops for the court-books guide by Claude and two blind Sonnet readers. The man's name is
"Andreas" in the body (the first line has "Andraeas"), and the abbreviated word before "praeterito" ends in -e:
"proxime praeterito" ("last"), not "proximo". Both corrected; the English does not change. The raised sign after 1785
in the heading, probably the ending of the Latin number, is not read.
