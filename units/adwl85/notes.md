# ADWł 85

Two documents on nine pages from the volume of the visitation of the Konin
deanery of 1790 and 1791, Diocesan Archive in Włocławek, signature 85: the
parish of Trąbczyn (document 1, leaves 23v to 25v and 28v to 29v) and the
table of the souls of the parish of Zagórów (document 2, leaf 34a). Added
on 2026-10-15 at the editor's request: the editor's transcript read in,
the passages it left out of these pages transcribed in session at the
editor's word, every page read against the scans, translated and
summarised in session, the summaries claim-checked, with the holding's page.
The editor answered the spot sheet on 2026-10-16, said the reference has no
series name, and gave the word to publish: **published 2026-10-16**.

Everything about how the holding was made is in the docstrings of
`intake/holding.py` and `intake/text85.py`.

## Provenance

The editor's folder `Archiwum Diecezjalne we Włocławku/Wizytacja` has fifty
photographs of the volume, one page each, named by leaf
(`Wizytacja_0385_k_24.jpg`, `..._k_25_v.jpg`, `..._k_34a.jpg`; leaves 14v,
23v to 46), and their transcript `Akta wizytacji dekanatu konińskiego
1790-1791, sygn. 85.md`, copied as `intake/editor_transcript.md`. Only the
nine pages the transcript covers are in the edition (editor, 2026-10-15).
The archive and its signature are as the editor gave them; the archive is
new to the edition (`reference/repositories.yml`, `site/_data/rights.yml`,
no website of its own found, so no link).

Page ids: `0023_b` (leaf 23 verso), `0024_a`, `0024_b`, `0025_a`, `0025_b`,
`0028_b`, `0029_a`, `0029_b`, and `0034_c` for leaf 34a (34 recto and verso
being `_a` and `_b`). Single pages, nothing cut: `holding.py --crop` copies
them to `processed/`.

## Decisions (editor, 2026-10-15)

- **The gaps transcribed.** The transcript left out parts of the pages it
  covers; the editor chose to have them transcribed in session. Left out:
  the top of 23v (the end of the parish before Trąbczyn) and, on 34a, the
  description of the church of Zagórów under the table, which runs on to
  34a verso (as the option the editor chose said).
- **Two documents**: Trąbczyn, and the Zagórów table.

## The text

- By paragraph, as the editor's transcript was; the edition's text is
  `intake/text85.py`. The editor's expansions of abbreviations are not
  kept ("Jego Wysokość Magnifici" for JWo Mści was wrong); abbreviations
  stand as written (EDITORIAL_RULES).
- **The tables are lines of text** with cells parted by " | ", not the
  site's table view: `unitlib.table_of` needs a number in the first cell of
  every entry, and these tables have none; and the two Trąbczyn tables stand
  inside a page of prose. Figures without the scribe's stops.
- **Catchwords** stand on a line of their own. On leaf 29 the scribe wrote
  "te=" with "raz" below and began 29v with "teraz": `catchwords.yml` drops
  the "raz" so the reading text does not say "teraz" twice.
- A phrase dropped between two occurrences of "Miasta" (leaf 24, "na mil 5
  od Konina") is restored: the editor's text gave Kalisz the 2 miles of
  Konin. What changed for the editor is in `intake/changes.yml`.
- 12 marks of doubt, all on the spot sheet `readings.csv`
  (`intake/spot_sheet.py`), each with a picture. The editor answered
  (2026-10-16; `intake/spot_answers.py` says how each was taken): nine
  settled (obok, trumną, Bogusławskiego, Golinską, Dręzgi, Illust:,
  Gralewska, 58, rozrządzonę), three kept with doubt (Kozierog[?],
  Uła[?], podciorze[?]). Their note "Maybe Ułazwany" was taken as "Uła"
  and the separate word "zwany", called: in this hand ł is a t with a bar.

## The figures

- The Trąbczyn table of 1791 adds up in every column to the scribe's totals
  and to 760, the number in the text. The register extract of 1790 has no
  totals.
- The Zagórów table: the women's column adds up to 1040 against the clerk's
  1030, and his eight totals to 2740 against his 2734. Every figure was
  looked at on the scan (his 8 is a loop with a stroke inside, like a θ).
  The boys of the town: the digit looks like his 6, but 270 comes out
  only with 58, and the editor read 58.
- All figures of both tables agree with the editor's transcript.

## People and places

- The Chamberlain's wife who enlarged the church, "Pani z Rozrazeskich
  Prusimska Szambelanowa", is Katarzyna Prusimska, born Rozdrażewska, widow
  of the chamberlain Paweł Prusimski (people.yml, `prusimska-katarzyna`).
- New people: Józef Zurkowski, Teodor Czartoryski, Ignacy Augustyn
  Kozierowski, Paprocki, Dorposki, Stefan Wardencki, Strzałkowski; after
  the spot sheet, Bogusławski and Golińska (not shown to be the Teresa
  Golińska who married Krzysztof Prusimski, nor the Anna Golińska, born
  Bojanowska, of the decree of 1775).
- Patterns added for this holding's spellings: Trąmbczyn/Trambczyn,
  Maryanton, Skokom, the parish's Nowa Wieś, Łazy and Olędry; "po Swięcie"
  (the feast) shut out of Swięcia; "Komornikow" (cottagers) shut out of the
  glossary's court officer and the termbase's komornik. The Trambczyn
  pattern also finds Trąbczyn in Breyer's notebook (APP 53/968/0/-/669,
  document 2), correctly.

## Still to do

- The reference stays "ADWł 85": the archive's holdings have no series
  name to put before it (editor, 2026-10-16).
- The editor's look at the spot sheet of the pages added on 2026-11-28
  (to-do t935).
- The editor read this holding's entry on the page of changes and agrees
  with it (2026-11-27).

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

Polish, in one clear hand, in the spelling of its time (iest, ktorey, Dyecezyi), with the usual abbreviations of titles (JWo, JMść, X.) and a few Latin phrases. The two tables of Trąbczyn and the table of Zagórów are drawn with ruled lines; the column headings stand upright and are cut short in the narrow columns. Leaf numbers are written in the top right corners.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The editor photographed fifty pages of the volume, each a single page, named by leaf. Only the nine pages their transcription covers are included: leaves 23 verso, 24, 24 verso, 25, 25 verso, 28 verso, 29 and 29 verso, and leaf 34a. Leaf 34a is a leaf added after leaf 34.

### Transcription

The editor transcribed the parts of the nine pages that concern Trąbczyn and the Zagórów table. That transcription left out some passages of the same pages (the souls of the parish and the register extract of 1790, the second half of leaves 25 and 25 verso, and parts of leaves 28 verso to 29 verso). At the editor's request these were transcribed from the scans by an AI model (Claude). Every page was then read against the scans, the editor's text with it, word by word. The words and figures checked in this way and the passages added are listed for the editor separately.

Two passages on these pages are not transcribed, because they belong to other parts of the visitation: the top of leaf 23 verso, the end of the record of the parish before Trąbczyn; and on leaf 34a the description of the church of Zagórów under the table.

The text keeps the spelling of the page (iest, ktorey, Dyecezyi), and the scribe's abbreviations as he wrote them (JWo, JMści, X., Rku); a colon marks a word he cut short. Each line of the transcription is a paragraph of the page. The word the scribe wrote at the foot of a page to announce the next stands on a line of its own and is not repeated in the reading text. The tables are given row by row, their cells separated by an upright stroke ( | ); the column headings, which the scribe cut short in narrow columns, are given as far as he wrote them. A word read with doubt is marked "[?]". The editor looked at all twelve such words on the scans and settled nine of them; three remain.

### Checking the figures

The table of the souls of Trąbczyn checks itself: every column adds up to the scribe's total, and the totals to his 760, the number the text gives above the table. The Zagórów table does not: the women's column adds up to ten more than the scribe's total, and his grand total is six short of his own column totals. The figures are given as the scribe wrote them. One digit, among the boys of the town of Zagórów, looks like the scribe's 6, but the column comes out at his total only with 5, and the editor read it as 58.

### Division and dating

The pages are two documents: the record of the parish of Trąbczyn, and the table of the parish of Zagórów. Both are dated 1791, the year of the tables; the record of Trąbczyn speaks of 1790 as the past year.

### Summary and translation

The summaries were written in German from the Polish and translated into English; each of their 34 statements was then checked against the text. The English translation was made in the same session from the Polish as checked. It gives the names of the places in the forms used here (Trąbczyn, Mariantów, Nowawies, Zagórów, Oleśnica, Skokum, Kopojno) and leaves the others as written; Latin titles of books stay in Latin.

## The rest of the visitation added (2026-11-28, to-do t918)

The editor's word of 2026-11-27 ("Add them"): the rest of the visitation of
Trąbczyn and the description of the church of Zagórów under its table.

- **Pages.** Document 1 gains leaves 26, 26v, 27, 27v, 28 (the altars, the
  services and sacraments, the confraternity of the Scapular, the inventory
  of the church) and 30, 30v, 31, 31v, 32, 32v, 33 (the parsonage and its
  farm, the farm stock, the fields strip by strip, the income and
  outgoings with the tax table of 1786-1788, the decree of reformation); it
  ends on leaf 33, where the visitation of Zagórów begins. Document 2 gains
  the text under the table on leaf 34a, leaf 34a verso and the head of leaf
  35, to the end of the paragraph on the patronage. The Zagórów visitation
  itself (leaves 33 to 34 verso, and leaf 35 on from "W tym Kościele iest
  Ołtarzy 7") stays out: the editor named only the church description. Its
  continuation is there if wanted.
- **Method.** Two Sonnet readers per page, blind (batches of four to six
  pages), agreeing on 67-85% of the words; Claude settled every difference
  on the photograph, band by band, against both readings. 58 words stay
  marked "[?]" and 6 places "[...]"; they are on the spot sheet
  `review/adwl85/added_pages_2026-11-28.csv` (t935).
- **Readings that matter.** The scribe's sign for 1 (the "it." shape, read
  "1." on leaf 28v in October) and "1o" for 10 are figures. His ł looks like
  a t: "Pułrolnika" (the half-holder), "Małolepszy" (a surname), "łamany"
  (a mansard roof), "łatwością". "Sakrament Pokuty" (penance) on leaf 27,
  where both readers had another word. Leaf 25 verso ends "sre-" with the
  catchword "brnemi": the October text had completed "srebrnemi" while leaf
  26 was missing; it now ends as written.
- **Catchwords.** Four the line-break pass does not take are in
  `catchwords.yml` ("bla:", "ka", "na.", "z szu:"); the entry for "raz" moved
  to page 12, line 72. A word broken over a page still reads with a space in
  the reading text ("Matusz ka", "zwa na", as the older "Ochrzczo nych"):
  a limit of the pass, not new.
- **The tax table of leaf 32 verso** is kept as written; its sums do not all
  add up (rye 56 + 60 + 42 = 158 against 166; groschen 19 x 3 = 57 against 27).
- The English, the summaries of both documents (claim-checked) and the
  holding's page follow.

## The visitation of Zagórów added (2026-11-28, the same evening)

The editor's answer to t935: "I want the rest of the Zagórów visitation."
Document 2 is now the whole visitation of the parish of Zagórów, leaves 33 to
46: the heading on leaf 33 (the page is shared with document 1, whose
Trąbczyn ends above it), the priest Paweł Wybieralski and his vicars, monks of
Ląd; the villages and souls with the 1790 extract; the table of 1791 (34a);
the church; the seven altars; the services; the confraternity of the Rosary;
the inventory; the documents of 1463 to 1783; the founded sums; the
parsonage, hospital, fields, tithes and income with the table of 1785-1788;
the commissioners; the decree of reformation; the chapels at Łukom,
Myszaków, Drzewce and Kopojno. It stops on leaf 46 before "Parafia
Królików".

- **Photographs.** Leaf 36 recto was not photographed: k_36.jpg and
  k_36_v.jpg are both leaf 36 verso (two shots of one page); leaf 35 verso
  ends in the choir and leaf 36 verso begins "chizmy". Leaves 38, 43 and 44
  were photographed upside down; holding.py turns them (`TURN`,
  courtbook.placed's new `turn`).
- **Method** as for the other added pages: ten Sonnet readers (two per
  five pages), agreeing on 70-93% of the words; every difference settled on
  the photograph. 45 words "[?]" and 3 "[...]" are on the same spot sheet
  (46 rows with pictures; t935).
- **Readings that matter**: Skokum in the parish list ("Sko-kom", the readers
  had Dłokom and Klokom); "z Młynem Tarszewo"; "3 Krowy" for the hospital's
  poor (the readers had "z Hrowy"); "Xięzy" (the priest's plot); the
  founded sum's priest "Zagorowiusz" (not Zagorowicz) on leaf 38 and leaf 41
  alike (settled on leaf 41 in the 2026-12-02 audit); "Szetlewo Mnieysze" (Szetlew Mniejszy) as the seat of
  the second sum. The Primate's reduction is "Mszy 35 w Roku 1783" on leaf 38
  as on leaf 41. Both readers and Claude had read "36" and "1703" on leaf 38,
  and it was published so until 2026-12-14, when the discrepancy comparison
  set it against leaf 41 and the photograph was read again.
- **Summary** of document 2 rewritten for the whole visitation (German and
  English, 22 statements claim-checked); the holding's pages describe it.

## Doubtful-readings audit (2026-12-02, to-do t935)

At the editor's request, all 107 doubtful readings on the added pages
(`added_pages_2026-11-28.csv`) were audited using the Latin-audit method: two
independent readers (one context-aware, one blind with the target word blanked
out) on crops from the web scans (`site/assets/scans/ADWl_85_*.jpg`, 1100 x
1816 px, as the `J:` drive was not mounted), followed by direct inspection of
crops for every non-unanimous item, crop miss, figure, name and context fix.

- **86 resolved** and applied to `intake/text85.py` and `intake/english85.py`
  (with `catchwords.yml` kept in sync). Notable corrections from the ink:
  - Leaf 26: `pociemz[?]` -> `pocienty` (across a line break, `pocien=/ty`),
    `ustawiony[?]` -> `wstawiony`.
  - Leaf 26v: `140[?]` -> `40` parishioners confirmed at Ciążeń.
  - Leaf 28: `1[?]` -> `7.` twice (7 white solemn rich chasubles; 7
    gold-embroidered altar cloths); `2do dla [...] 6.` -> `2do clasis 6.`;
    `Sublorcostow[?]` -> `subkorporałow`.
  - Leaf 30: `zbudowane[?]` -> `zdezelowane` (dilapidated henhouses);
    `zypanie[?]` -> `sypanie`.
  - Leaf 30v: `Zaiąc[?]` -> `Zaciąg` (labour service); `Tarzma[?]` ->
    `Jarzma` (yokes); `połurywai[?]` -> `pokrywą i` (brandy still with lid
    and pipes).
  - Leaf 31v: `lakowskiey[?]` -> `laskowskiey`; `Krzeusiny[?]` -> `Krzewiny`;
    `potoku[?]` -> `połowy`.
  - Leaf 32: `Jasey[?]` -> `Garcy` (4 garnce of millet); `Słuzdensu[?]
    Kościelnego ex Jurebg[?] Zola[?]` -> `Akcydensu Kościelnego ex Juribus
    stola`; `Expens Inwentarza[?]` -> `Expens Gruntowa`; `Subsidij Charitativi
    Zło [...]` -> `45.`; `Zomałowi[?]` -> `Fornalowi`.
  - Leaf 34: `Morowilkiego[?]` -> `Morowskiego` (confirmed by plain
    `Morowskiego` on leaf 42v).
  - Leaf 34a & 34av: `[...]toya[?]` -> `podłoga`; `ozowemi[?]` -> `osowemi`
    (aspen shingles, matching leaf 42).
  - Leaf 40v & 41: `tychkaterych[?]` -> `tych czterych`; `niezony[?]` ->
    `rzeczony`; `[...]iego` -> `kiego` (completing `Opata Lędz=` / `kiego`
    from leaf 40v's catchword); `Zagorowicza[?]` -> `Zagorowiusza`;
    `Re[...]ku` -> `Szetlewku`.
  - Leaf 42: `Kamniki[?]` -> `karmniki` (pigsties).
  - Leaf 44: `Tercyana[?]` -> `Fory siana` (2 or 3 cartloads of hay, broken
    across a line end); `nawiozne[?]` -> `nawiosnę` (in spring).
  - Leaf 45: `nio[?] z pochwały` -> `niosą pochwały`; `zyskowane[?]` ->
    `zrysowane` (cracked vault over the choir); `[...]ani` -> `obrani`.
- The editor answered the 21-row spot sheet on 2026-12-02. Sixteen readings
  were adopted: `Bursie`, `11`, `Kukoły`, `Kukuły` (twice), `Ciswickiego`,
  `Zwieszka`, `łąki` (twice), `zrysowane`, `Chałmicki`,
  `przysztukowanych`, `Pamięcińskiego`, `Cystercyińskiego`, `pułna` and
  `Kurkowy`. The answer `metesierne` remains `metesierne[?]`, and
  `blisku?` is recorded as `blisku[?]`.
- Three readings remain unresolved and marked in the transcription:
  `Hołompilich[?]` (the editor notes a possible corrected form ending
  `okompskich`), `staroświecki[?]`, and `Szulakowskiego[?]`. The answer
  `Orczykowskiego` does not resolve the last reading: the line separately
  names `Konstantego Orczykowskiego` and `Jana Szulakowskiego`.
- The supported English readings were updated in `intake/english85.py`, and
  the relevant catchword `next` texts in `catchwords.yml` now reflect the
  eleven-drawer, meadow and Chałmicki readings. The three unresolved words remain
  flagged in the English where they affect the translation. The two
  references to the Kalisz and Pyzdry municipal courts now use the glossary's
  rendering, clearing the translation's blocking forbidden-render check.
  The answer sheet is complete; no further editor review is requested.

