# Oe 1 Bü 14525

44 documents on 165 transcribed pages, 1794 to 1804: the royal grants of the
South Prussian estates to Friedrich Ludwig, Prince of Hohenlohe-Ingelfingen,
and the paperwork that carried them into effect - certified copies of the
grants, mortgage certificates, resignation briefs, a valuation of Kaemen and
Kolno, and official correspondence with the Posen and Kalisch chambers. Most
documents are copies rather than originals, which is why the date and place a
record carries are those of the attestation, not of the grant it copies.

## Provenance

Hohenlohe-Zentralarchiv Neuenstein (HZAN). 128 captures were cropped into 209
single-page images. 165 of those carry transcribed text and are paired one to
one with a page of the corpus; `match_scans.py` sets the other 44 aside as front
matter, blanks, or leaves past the last transcribed page. No image is used
twice and no page is without an image.

## Transcription

One text file per page image, 209 in all, in `processed/txt` beside the scans.
43 pages were left untranscribed on purpose, and `scan_decisions.json` records
them as such so they are not taken for missing pages. `import_pages.py`
assembled `corpus.txt` from the files on 2026-09-15, using the 44 document
boundaries set by the editor in `review/oe1bu14525/document_boundaries.csv`.

**The corpus has been corrected since and no longer matches the page files. Do
not re-run the import with `--force`: it would throw the corrections away.**

The first correction pass made 552 changes: misreadings, eleven places where
lines stood out of order, and two lines that are not on the page. The second
gave the Polish place names the edition's spelling: 97 lines, German names and
adjectives left as written. A third standardised surnames, the prince's
name, garbled place names and the king's titles: 102 lines. Every change,
with the line as it stood before, is in `units/oe1bu14525/transcription_decisions.csv`. The review sheets in
`review/oe1bu14525/` are working copies and are not kept in git.

Unlike the other holdings, this one standardises names in the transcription
itself, on the editor's instruction; see `docs/EDITORIAL_RULES.md`.

**Catchwords are not transcribed.** On the editor's instruction, 2026-09-16, the
49 catchwords - the word the scribe wrote at the foot of a page to announce the
next one - were deleted from the corpus, 4,187 lines to 4,138. The test is
whether the catchword duplicates what the next page carries; where it does, it
is scribal apparatus and goes. Each deletion is in `transcription_decisions.csv`
under the keys `cw-001`..`cw-044` and `cw2-001`..`cw2-005`, and
`review/oe1bu14525/catchwords_applied.md` holds the lines as they stood.

Seven were found by reading rather than by matching, because the transcribed
catchword does not repeat the next page's opening exactly: `fern` for *tenden*
(the word is *haftenden*), `Auf` for *Unsern*, `die` for *sie*, `um` for *und*,
`die` for *den*, `hiezu` for *hierzutreten*, and `König`, which is not even the
last line - a sheet number `1.` stands below it.

Five more are half a word, where the next page then carries the word in full:
`sti¬` + `pulirten` with *stipulirten* overleaf, and likewise `ches`, `heim`,
`minio`, `getragen`. The half-word at the foot duplicates the next page just as
a whole one does, so it goes too. What is left behind on the line above - `sti¬`,
`wel¬`, `Oppen¬`, `Do¬`, `ein¬` - is a stray syllable of the word overleaf, and
is ruled `catchword` in `linebreak_decisions.csv`: it stays in the archival text,
where it was written, and drops out of the reading text, which then runs
"...Erbpachts Contract," into "stipulirten Rechts" on the next page.

Two foot lines that look similar are NOT catchwords and stay. `ments` completes
*gouvernments* and the next page does not repeat it. In document 10 the foot line
is ordinary text and it is the next page that opens by repeating its last word,
`Ahndung.` - a repetition at the head, which is not the same device.

Removing the catchwords exposed 13 words broken across a page break, all ruled by
hand, and four places where the transcription itself was at fault. All four are
corrected, each on the corpus's own evidence rather than on the scan:

- `von Hohen¬` had lost *lohe* and now reads `Hohenlohe`, the next page opening
  *Ingelfingen* and the corpus writing the name that way throughout (`fix-001`);
- `wel` was missing its wrap sign, *welches* standing in full overleaf (`fix-002`);
- `geschlos` was missing its wrap sign: with *senen* it makes *geschlossenen*,
  which stands in full at L226 and is broken the same way in 14526 (`fix-003`);
- `mit vollen¬` is *mit voller*, written so four times in this unit and once of
  the same parties - "Mendel Oppenheim und Wolff in Berlin mit voller Würkung" -
  and `vollen` occurred nowhere else here. *Würkung* follows overleaf (`fix-004`).

## Quirks worth knowing

- **The same instrument recurs.** Documents 3 and 4, 5 and 8, 6 and 11, 43 and
  44 repeat one formulary, sometimes word for word for a page at a time. They
  are not duplicates: each is a separate copy or a separate rescript with its
  own date, attestation and signatories, and 43 and 44 are only 16% identical.
  `rulings.yml` therefore records no `duplicate_of`.
- **13 and 14 are registers**, an inventory of the estates and a forest
  valuation. They are shown one entry per line rather than flowed into prose.
- **21 is part Polish**, an official extract from the Kalisz mortgage register
  of the Duchy of Warsaw, recorded as `de,pl`. The Polish place names elsewhere
  are names inside German text, not a second language.
- **The numbering is the archive's** and does not run in date order: 1794 stands
  at 13, and 1804 at 22.
- **Two documents are wrong in the original, and stay wrong.** Ruled by the
  editor, 2026-09-17, after both were checked: neither is a misreading, so
  neither is corrected. Document 27 dates the Betsche grant "von 10ten Juny
  1797" where every other copy in the holding reads the 19th. Document 29 is
  subscribed "Breslau den 3ten Novbr 1800" and yet sets out to obey an
  "allerhöchstem Befehl vom 18 November" - the order it answers is dated a
  fortnight after the letter answering it. Both are recorded in the relation
  notes in `rulings.yml` rather than smoothed away, because a reader who
  notices the impossibility should find it already accounted for.

## Paragraphs

Where the reading text breaks into paragraphs is decided in
`paragraph_decisions.csv`, and for this unit the rules are stricter than the
edition's default (`paragraphs:` and `linebreaks:` in `unit.yml`): a line ends a
paragraph only if it is short against the page's own measure AND holds three
words or fewer, unless it closes its sentence; a page's last line counts too,
so a paragraph can begin overleaf; and a page ending in a catchword never ends
one, because the catchword says the sentence runs on. Documents 13 and 14 are
registers - an inventory and a forest valuation - and are shown one entry per
line rather than flowed.

389 breaks out of 561 candidates, none left pending: 227 were decided by hand,
the rest left to the rules. Every candidate the rules were unsure of, and every
automatic break that looked wrong, was decided on these principles:

- **Break** at a heading (`Copia`, `Hypothequen-Schein`, `Titulus
  possessionis`), at a new clause where the sentence ended without punctuation
  (`männiglich ungehindert` / `Wir befehlen…`), before a dateline, between
  separate signatures, between the items of a fee list, and before an archive
  number.
- **Run on** within a phrase: a name and its title (`Beda Ingrossator`), an
  address after `An`, an endorsement (`Verleihungs-Urkunde für den regierenden
  Fürsten…`), a list of villages that is part of a sentence, a letter's closing
  formula, and the cells of a table header.

Two machine cues were wrong often enough to be worth naming. A line ending in
an abbreviation (`des Hochfürstl.`) looks like a closed sentence; and `v.`,
`c.`, `d. J.`, a day number or a sum at the head of a line (`den | 28. Januar,
1798.`) looks like a section number. 17 such breaks were reversed by hand; the
numbered clauses of the deeds themselves are genuine and were kept.

## Summaries (written again 2026-10-08)

The first summaries were written by the model from the English translations,
and the German beside them was never checked. At the editor's word
(2026-10-08) they were written again in a working session: every document read whole in
its German text, a German summary written from that reading, the English
translated from the German, and each of the 212 statements held to the
document (`intake/summaries_draft.py`, `intake/claim_check.yml`). The script
writes `summaries_de.yml` and replaces this holding's lines in the site's two
summary files; it applies the English digit grouping itself. What the reading
found:

- **Documents 3 and 4** (copies of the grant of 1796 made in 1798 and 1802):
  the text of the deed names only Kamionna, Kolno and Brzyce; Trąbczyn and the
  other villages of the Konin district stand only in the endorsement.
  Document 1 has the full list. The scans (0010_a2, 0012_a2) show that both
  copyists wrote it so; it is not a line lost in transcription. The summaries
  say what each copy says.
- **Document 7**: the Kalisz attestation was transcribed "7. July 1804". The
  scan (0021_a2) reads 1801, as the same attestation does in document 22, and
  the copy is itself certified in 1802. Corrected in the corpus, the page file
  and the English (`transcription_decisions.csv`, key 7030ab57;
  `reference/english_corrections.yml`).
- **Two dates on the site are not the documents' own, and stay as they are**
  (editor, 2026-10-09: "keep the dates as written"): document 13 is dated 22 July 1794, which is
  the date of the West Prussian valuation principles it applies (the
  correction of the valuation is attested at Berlin on 16 May 1804); document
  21 is dated 25 January 1804, the date of a settlement it mentions, while the
  extract is certified at Kalisz on 18 September 1811 and its entries run to
  1806.
- **Document 21's bond** for Triebenfeld's 250,000 Rthl is dated "1 Juny
  1814" in the text, which cannot be (it was entered in 1804); left as
  written, and the summary gives no date for it.
- **Documents 39 to 41** (Hoym's letters of 1796 and 1797, certified copies)
  say the most about how the grants were meant: the Prusimski estates were
  burdened with debts, so the church estates were added in 1797; the handing
  over of 1797 was "a superficial ceremony", and the Chambers were told to
  examine the claimants' contracts and hand the estates to the Prince's agents.

## Damage

None recorded beyond what the transcription itself marks: 56 `[?]` readings
and 7 `[...]` gaps. Both counts are unchanged by every pass made on this unit,
which is how the apply step proves it altered no reading.

## Sweeps carried over from 9454 (2026-09-28)

- **Line-end marks.** 10 words broken with - / ‗ / = now take ¬. Of 103 ¬ the line-break resolver did not join: 37 real breaks held as `join` (Latin, Polish, names, period spellings); 22 stray ¬ between whole words and 12 compounds written as two words lost the mark (Landes Eingeborne, Real Verbindlichkeiten, Ober Amts); Bau- und Brennholtzes keeps a real hyphen; 6 lost endings supplied in brackets (seit ger[aumen] Jahren, Che[f] eines Regiments, aus Kö[niglicher] Macht); 12 misread halves or words fixed (un → und, Verleihe → Verleihung, Einschrän¬kungen, Beschleu¬nigung, Christi¬ane). Left: un¬ nicht (letter 13), Rein¬ so (18), Remo¬nern (34), Sei¬strum (38), Rech¬ B (41).
- **Nonwords.** 13 fixes after the DWDS pass (Ingrostator, Hohenlot, Nachkommn, Mescritz, Johanniy, Liebde; Zagórów, Grądzyń, Cujavien to the unit's standard). Latin and Polish forms left.
- **Watch-list.** Majestät, Summa, sign-offs, French, Johanni, Rußland, Pohlen, Posen: nothing to fix. Titles E[wr]. K[önigliche]. M[ajestät]., E[wr]. M[ajestät]., K[önigl]. Reg[ierung]. expanded.
- **Names aligned with 9454 (2026-09-28).** Glenk → Glenck, Schenk → Schenck, Radzinsky → Radzinski, Hirchel → Hirschel, Eichaust → Echaust (as he signs), wherever they occur in this unit. Place names deliberately left in this unit's own forms.

## Place names: German in the text, Polish (German) on the site (editor 2026-09-28)

The transcriptions show the German name the letters use wherever a place has one - Zagorowo, Kaemen, Peisern, Kalisch, Wittow, Betsche, Breslau - including Germanised spellings of Polish names (Kopoyno, Stalluhn, Lowin, Schartzig, Kulligowo, Swiegaszin). Places with no German form (Trąbczyn, Swięcia, Drzewce) keep their Polish spelling, and pure diacritic fixes of a Polish spelling stand (Głażewo, Stołuń, Wieluń, Przybysław). Frankfurth is the edition's spelling of Frankfurt an der Oder. The Polish names are recorded, not printed in the text: `reference/places.yml` gives each place now in Poland its Polish `display` and a `german:` field, and the site names it "Polish (German)" wherever places are listed - Zagórów (Zagorowo), Kamionna (Kaemen), Wrocław (Breslau), Poznań (Posen), Koszęcin (Koschentin). This replaces the brief "Polish everywhere" ruling of the same day: its 309 changes were reversed, and 14525's estate-spelling pass of 2026-09-15 was reversed for German forms. Bornstädt is the established form of that name; Schulze (Geheimer Finanzrat), Schulz of Strelitz and Wilhelm Daniel Schulz are separate index entries.
- In Polish documents and Polish passages (9454 letter 72e; the Polish extract in 14525 letter 21; the Polish original in 14526 letter 30 and the Polish statements in letter 9) place names stay in Polish as written: Dobr Zagorowa, w Kaliszu, Maiętnosći Zagurowskiey (editor 2026-09-28).
- **English translations use Polish place names (editor 2026-09-28).** The published translations and summaries were changed from the German place names to the Polish (Breslau → Wrocław, Posen → Poznań, Betsche → Pszczew, Kaemen → Kamionna; Warsaw kept as the English name); the German column of each segment's name list keeps the German. Future translation runs take the Polish name from places.yml through the glossary.

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

The documents are in German; the register extract for Zagórów is partly in Polish. Because most documents are certified copies, the date and place given for a document are often those of its certification and not of the instrument copied. Several charters appear more than once, as separate copies with their own certifications. The two valuations of Kamionna and Kolno are tables and are shown one entry to a line. The documents keep the archive's numbering, which does not follow their dates.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive supplied 128 images. They were cropped into 209 single pages. Of these, 165 carry text that was transcribed. The rest are covers, blank pages and pages the editor chose not to transcribe.

### Transcription

The German text was transcribed by an AI system and supplied by the editor, one file for each page.

### Division into documents

The editor set the 44 document boundaries. The documents keep the numbers the archive gave them.

### Corrections

An AI model (Claude) went through the transcription in three passes, and each change is logged with the line as it stood before. The first pass corrected misreadings, restored the order of lines at eleven places, and removed two lines that are not on the page. The later passes brought personal names and the King's titles to one spelling. On the editor's instruction this holding standardises personal names in the transcription itself. Place names stand in the German form the documents use; the lists and the English translation give the Polish name.

Many charters are present in more than one copy, and one copy was used to settle a doubtful word in another. Two documents contain a date that cannot be right. The editor checked both against the scans, found that the documents themselves are in error, and left them as written.

### Catchwords and paragraphs

A scribe often wrote the first word of the next page at the foot of a page. These catchwords repeat text and were removed from the transcription on the editor's instruction, 49 in all. Where the reading text breaks into paragraphs was decided by rule and, for 227 cases the rule could not settle, by hand.

### Summaries and translation

The model translated each document into English. The summaries were first written from those translations. In October 2026 they were written again, in German, from a reading of each document in its German text, and each of their 212 statements was then checked against the document. All held as finally worded; where a statement rested on a word not read with certainty, it was cut or left general. The English summaries are translations of the German.

## The scan check, documents 1 and 2 (2026-12-22)

Two Sonnet readers per page on the cropped originals (`processed/` in the scan folder on J:), Claude
settled on the strips. 18 lines corrected (transcription_decisions.csv). The English of five places
follows (english_corrections.yml). The summaries were not reread.

Left as transcribed although the page differs, because the editor standardised them: Prusimski (page
"Pruszinski"), Radzinski ("Radzimski", "Radziemski"), Szetlewek ("Szettlewek"), Trąbczyn ("Trobczyn",
"Trąpczin"), Trąbczyński ("Trobczynski"), Osiny ("Oszny").

The page has "die Stadt Kamiono oder Klemen," on one line; lines 58 and 59 keep two lines so that the
line numbers of the line-break and paragraph records stay.

Seen on the pages and not yet in the transcription: "2398." and a three-line fee note at the foot of
0006_a1 (abbreviations not settled), "2680." at the foot of 0007_a2, and the catchwords of documents
1 and 2 (removed in September; the later rule keeps catchwords). "Schleyer[?]" keeps its mark.

**Document 3** (the same day): 9 lines corrected; no change to the English. Names and places left in the
edition's spelling as above (also "Friederich" for Friedrich, "Sied-" for "Süd-", unsure). The catchword at
the foot of the first page is torn.

**Document 4** (the same day): 10 lines corrected, one word of the English. Left in the edition's spelling:
Trąbczyn and Trąbczyński (the page of the title, 0014_a1's copy, seems to begin with W; not settled),
Szetlewek, Brzyce, Osiny. "Allerhöchstvollzogen" is cut off at the edge.

**Document 5** (the same day): 8 lines corrected, no change to the English. The page's village names are the
clerk's own, often far from the edition's forms, and differ between the two lists on the leaves: "Zagorow",
"Skukum"/"Skakum", "Suretnik"/"Swietnik", "Kupaina", "Drzewsie", "Graniszin"/"Grenizien", "Wroczin". They are
left in the edition's spelling, as in documents 1 to 4; "Tarmowo" and "Betschen" were corrected, being the page's
reading and the form of the other copies. "Prusimski" (page "Pruszinski") and "Sonnabend" (page perhaps
"Sonnabentz") stand as the editor standardised them.

**Document 6** (the same day): 16 lines corrected, two places of the English. Left in the edition's spelling:
the village names of the list (page "Stalun", "Siwiecin" perhaps). "und Unserm" (perhaps "Unsern"),
"hochgebohren" and "daß sie weder" (very faint) stand.

**Document 7** (the same day): 19 lines corrected, one name of the English (Husarreuth). Left as the editor
approved on 2026-09-15: "Broniki" (the page of the certificate writes "Moniki" at one place, "Broniki" at the
next), the Ingrossator "Beda" (page "Meda" on one signature) and "Schleyer" (page "Schayer"). Not in the
transcription: the fee note "Copia vidim: ... cop: 8" and "z. A. 5222" in the left margin of 0021_a2.

**Documents 8 and 9** (the same day): 13 lines corrected and two lines removed that are not on the pages
("1", and "in Gestallt", which belongs to the line before). Document 9 reads "zu überweisen" where the other
copies of the grant have "zu übereignen". Its date of the grant reads "19ten" or "10ten" (June 1797); it was
taken as 19ten, the date of every other copy. The village names keep the edition's spelling (the pages have
"Zagorow", "Skukum", "Swietnik", "Kupaina", "Drzewsie", "Gronizin" or "Greniszyn", "Wroczin"), as do
"Prusimski" (page "Pruszinski") and "Reck" (page perhaps "Rek"). The catchwords "Unsre", "die" (document 8),
"Wir" and "auf" (document 9) are not in the transcription.

**Documents 10 and 11** (the same day): 17 lines corrected, no change to the English. Left as before: the
village names, "Zagorowo" (page "Zagorow"), "Prusimski" (document 10's page "Praszimsky"), and the signature
"Beugnitz", which the editor approved on 2026-09-15 and which on 0031_a2 looks like "Cagnitz" (to look at
again). Unsure and unchanged: "Friedrich Ludw.", "allen ihrem" (line of the village list), "möchten" (or
"müssen"), and a "ꝛc." after "Preussen" that one reader saw.

**Documents 12 to 14** (the same day, 22 pages): 81 lines corrected, and one line removed (a "2" that is not on
0053_a1). The changes of substance are in the valuation (documents 13 and 14): the woods the transcription
had as "Fuhr" are oaks, "Elsen" is "Espen", "Colle" is "Bollen", "Lastleute" is "Laßleute", the sum
transcribed as "16 1/2 Theil 18 3/4" is "16t Theil 68 3/4 Schfl", several money signs read as groschen
are reichsthalers (the products confirm it), and "Hauß werth" is "Kaufswerth". The place spellings follow
the page ("Kahmen", "Kaehmen", "Kollno", "Mechnaitz", "Münchel", "Glozewo", "Goruzin").

Unsure and unchanged: the day in document 12's closing date (29, one reader saw 24); "Kaemen" on 0032_a2
(looks like "Kazmen"); the signature "Diener", now marked doubtful (perhaps "Quinny" or "Zimny"); "Schmerck"
(perhaps "Schmekel"); "Beugnitz" in document 13 (as in document 11); "Keemen" at 0053_a1 (looks like
"Kema"). Not transcribed: the fee account above "No 1757." (document 12), small later sums on 0040_a2, a
paraph at the foot of 0053_a1, and the catchwords.

**Documents 15 to 17** (the same day, 17 pages): 16 lines corrected. In document 15 the decree of
entry is of the 29th, not the 20th, of March 1802. In document 16 the former owners "inne gehabt" (not
"nur gehabt") the lordship, and the Prince has "guten Fug" (not "Zug"). Left as before: the village
names (the pages have "Diermowo", "Zogorow", "Skukum", "Switnik", "Kupaina", "Drzuwsie", "Gronizÿm",
"Wroczÿn" and the like, and on page 1 of the second list "Swietnik", "Kupanica" and "Wolwa"),
"Pszczew" (also written "Pszeczew" and "Psczew") and "Prusimski" (page "Pruszimski"). Unsure and
unchanged: "Unsere" before "Kreis Justiz Rath" (perhaps "Unsern"). Not transcribed: a catchword "d.d" on
0069_a2.

**Documents 18 to 20** (the same day, 13 pages): 21 lines corrected. The royal letter of document 19
closes "Sind Euch" (not "und Euch") and writes "ehemals geistlichen"; the attestation of document 18
has "Berlin d: 19t. Juny" (not "Berliner 19. Juny") and "der übrigen abschriftlich beygefügter
Documente"; "Betschen" for "Betsche" three times. Left as before: the names ("Zagorow" on the pages
where the text has "Zagorowo", "Kopoyno" for "Kopojno", "Poncher" or "Pomher", "Glenz" for Glenck,
"Psczew", "Schleyer[?]"). "Meuser[?]" in document 20 looks like "Meeser" on the page: left until the
same signature has been read in documents 30, 31 and 42. Unsure and unchanged: "underklären"
(document 18), "noch den" or "nach den". Not transcribed: the fee notes, the numbers "2460." and
"2403." and the "Cito" below the addresses, and the stamps.

**Documents 21 and 22** (the same day, 18 pages): 41 lines corrected and one stray line ("ist")
removed. In the mortgage extract of document 21 the Prince's bond to Triebenfeld is of 1 June **1804**
(not 1814), the pledge to the Invalids' Fund was entered on 5 March **1805** (not 1803) and the fisc's
protestation on **26** (not 25) January 1803; "der ihm" (not "der schon") "zustehenden Befugniss",
"des Mandatarii fisci", "freies Kiehn Graben", "Oberhof mundschenk". In document 22 "Markgraf zu
Brandenburg", "für Uns und Unserer Nachkommen" and "höchst eigenhändig". Left as before: the names
("Peese" or "Giese", "Pietzinger" or "Gietzinger", "Dankelmann", "Pierschlag" for "Dierschlag",
"Zagurowo", "Kopoyno", the spellings of the village list). Unsure and unchanged: "[Das?]" at the head
of document 21 (the page has "Die" in the parallel certificate), "diesem Anlehe", "prae residuo" where
the page may have "pro", "Koniner District" (perhaps "Kammer District"), "Schenck", "Tituli" (perhaps
"Titulis"). Not transcribed: catchwords, stamps and the fee notes.

**Documents 23 to 28** (2026-12-23, 28 pages): 74 lines corrected. In the Szetlewek valuation (23) the
total area is 1724 Morgen **2** Ruten (not 22), the land was graded by two sworn "Boniteurs" (not
"Bautners"), and "nun" was missing before "auf die vorbeschriebene Fläche". The note of document 24
was largely misread: it is a "Supplet zu inliegender Vollmacht" naming v. Zurski (uncertain) and
Justizrath Melzer, "wegen Verlautbarung des Erbpacht Contracts über Batkowo u. Slupi"; its summary
is written again. In the mortgage certificate of Pszczew (25) the Chamber's attestation is of **14**
(not 4) January 1803, a "4" (groschen) was missing from the sum of 100 Rthl, and the certificate is
dated **9** (not 29) August 1803. In 26 "praes. d. 4ten August 1803" had been read as "Posen".
Left as before: the names ("Szettlewek"; "Grabiniec"/"Hrabiniec" and "Swiniki" where the text has
"Grabienice" and "Świątniki"; "Glenk"; "Durmowo"; "Pomcher", which may be "Pomicker"). Not
transcribed: catchwords, stamps, the fee list and the number 5833 on the margin of document 25's last
page, the fee note "Tx 18 ggl." and the number 3985 in document 27, the number 5573 and a signature
beside the seal at the end of document 23 (not read with confidence).

**Documents 29 to 44** (2026-12-23): 94 lines corrected, one stray line ("B", document 41) removed.
Document 41, Hoym's letter of 3 October 1797, had been transcribed badly, and whole clauses are read
now: "als alleiniger Herr, und Eigenthümer sämmtlicher Denenselben von Sr Majestaet verliehenen
geistlichen Güter", the monks "und Nonnen", the "pohlnischen Lustrationen", "50 pro Cent. Steuern".
In the draft of document 33 the words struck out are no longer transcribed, and the day on which the
deeds were sent is a blank followed by "May" (it had been read as "6 März" and "6 Mai"). The
postscript of Melzer's letter (38) is read to its end. Unsure: "strum[?]" (38), "alterirt[?]" and
"ereignen[?]", "an[?]" (41). The signature of the Kalisz government in documents 20, 30, 31 and 42
stays "Meuser[?]": one reader reads "Raumer", and the images do not decide it. Left as written
although odd: the petition of document 29 is dated 3 November 1800 and answers an order of 18
November; "Unterschrift" where "Unterschied" is meant (41). Names kept in the edition's spelling where
the page differs ("Prosimsky", "Prasinski", "Pruscinski", "Tromboziner", "Trapiczyner",
"Kopoyno", "Kamion", "Trombczyn", "Szettlewek"). Not transcribed: struck-out words, catchwords,
stamps, the recipient's receipt notes on originals, the fee lists and journal numbers of documents 31,
32 to 37, 42, 43 and 44.

**The doubtful readings on a sheet, and the prose audit** (2026-12-23). 41 doubtful words are on the spot sheet
/sheets/oe1bu14525/ (to-do t1012; `intake/spot_sheet.py`, rows and crop boxes in `intake/spot_sheet_rows.json`).
When the editor hands over `sheet_oe1bu14525_answers_<date>.json`, its keys are the rows' `key`; apply each
answer to the corpus line named there, then drop the answered rows and build the sheet again.

The summaries, the English and the records that cite the documents were then read against the corrected German.
Changed: eleven places of the English (english_corrections.yml; the one that altered the sense is Hoym's "most
strictly ordered" in 41, was "most conscientiously"), the English summaries of 23, 24, 38 and 41, the documents
cited for the three dates of the 1797 grant (discrepancies.yml), Kamionna's form "Klemen" also in document 1, the
estates of documents 5 and 18 (rulings.yml), and the holding's description, which called a certified copy the
original grant. The German summaries and pages were not changed (the editor, the same day: "skip the German"):
those of 24, 38 and 41 and the German holding page still say what the English said before.

**The spot sheet answered** (the editor, 2026-12-26). The editor confirmed or corrected the words they could
read and left 22 rows unsure, most of them signatures. Each change to the text is recorded in
`transcription_decisions.csv`. Editor: "Meda" (document 7, line 824; on 2026-09-15 it
had been standardised to "Beda", and the other signatures of the registrar stay "Beda"), "Kemen", "und
erklären", "Das", "pro residuo" (only line 2541; "prae residuo" stands at three other places), "Titulis".
The unsure ones were read again on larger cuts by Claude and two blind Sonnet readers. Changed on their
reading, still marked doubtful where they are: "Renk" is "Reuß"; "Rangeler" is "Dangelin" (initial D or V
or W; the flourish before it may be "Frey" rather than "Von"); "Diener" is "Quinny" (or Zinny, Zimny);
"Schmerck" is "Schmekel"; "Münling" is "Schmalen" (the ending is not read). Marks removed: "Enger"
(documents 43 and 44) and "Sie an Competentz" (41). Left as they were: "Meuser" (the two readers lean to
"Meeser"), "Danckelmann" in document 44 (the two readers, who saw only the signature, read "Raumer"; document
43, the same order, has "Danckelmann" clearly), "ereignen" in 41 (the readers, without the sentence, read
"weigern"; "dieser ... sich ereignen" refers back to "kein Fall"), "strum" (38), "alterirt", "Ek", "Grü",
"v Braunschweig", "19ten" (9), "180[?]".

**Voices and catchwords (2026-12-29).** Document 26's first line, `praes. d. 4ten August 1803.`, is the
receiving office's presentation mark before the royal rescript; it is set apart in `office_notes.yml`
and the English carries the receiving-office label. One catchword the September 2026 sweep had missed,
the `des` at the foot of document 25 page 3 (corpus line 3297), is in `catchwords.yml`: the reading
drops it and the English already says "of" once.
