# The editor's notes of 2026-12-05: plan

The editor handed over a list of 48 notes on the site (`claude.txt`,
2026-12-05): the document view, the writing style, the site's look, the
People page and the person pages, the Places page and the place pages, and
one to-do item. This plan groups them into six phases, by the kind of work
each needs. Phase 1 changes templates only and can be done at once. Phases 3
and 4 rewrite prose that readers see, so they are the slow ones. Section 7
lists the questions the work waits on.

The notes are cited by section and number: "Doc 3" is note 3 under
"Document view", "People 12" note 12 under "People page", and so on.

## 1. Templates and styles (one sitting, no new prose)

| Note | What changes | Where |
|---|---|---|
| Doc 1 | The sitting's heading is shown in italics only: no "The heading of the sitting." label and no indent. | `site/_layouts/letter.html`, `site/assets/style.css` |
| Doc 2 | The line "The heading of the sitting, on p. 54 (shown above the text): ..." is removed, since the title already gives the date. | `pipeline/build/build_site_data.py` or `unitlib.py`, where the line is made |
| Doc 3 | "Related documents (x)"; the "Details (x)" toggle reads "Show", and "Hide" when it is open. | `letter.html`, `letter.js`, both languages |
| Doc 6, Site 2 | The eyebrow ("Document 3 · Protest") and the "Archival order" and "By date" controls in title case, not capitals. The "Back to top" button orange, the colour of links, with black text. | `style.css`, `totop.js` |
| People 10 | The "2 mentions in 1 document" lines are removed. | `site/_includes/people.html` |
| People 11 | "Show the others" becomes "Other people", larger. | `people.html`, `style.css` |
| People 13 | The people of each era are indented under its heading. | `style.css` |
| People 18 | A search bar on the People page, using the site's one search bar (`browse.html`/`browse.js`, SITE_OVERHAUL_PLAN). | `people.html`, `pipeline/build/search_indexes.py` |
| Person 1 | "People in the documents" becomes "‹ People", like the other back links. | `site/_layouts/person.html` |
| Person 2 | The heading "Stanisław Chełmski, Treasurer of Wschowa documented 1763-1815" is broken: the life line goes on its own line under the name. | `person.html`, `style.css` |
| Person 3 | Parents, Marriage, Children and the rest in a smaller heading than "Family". | `person.html`, `style.css` |
| Person 5 | The broken styling of the source link in Paweł Prusimski's "Family" section is fixed. | `pipeline/build/person_pages.py` |
| Place pages 2 | "Dated forms of the name" is removed: the place page shows the names on the maps, not the many spellings in the documents. | `pipeline/places/place_pages.py` |
| Place pages 1 | Each reference on a map shows the crop of the label, the form as written in italics, then a link to the map. | `place_pages.py` |

Then `verify_site.py`, and screenshots of a document, a person page, a place
page and the People page for the editor to look at before publishing.

## 2. One standard way to show references (People 1-7, Person 4)

Every list of references, on any page except the top pages of the
Literature, Manuscripts and Newspapers, is shown the same way (People 6).
The pattern is the "Related documents" list of a document page: one bullet
per reference, the link, then a sentence saying how it bears on the person or
place.

1. **One include** (`site/_includes/references.html`) takes a list of
   references grouped by type and draws it. Each type has its own heading:
   manuscripts by document type, then literature, then newspapers (People 2).
   Each group shows its first few references and a "Show more" link that
   opens only that group (People 7).
2. **The section is called "References (x)"**, x the total over every type
   (People 1). It replaces "References in documents", "References in
   literature" and "References in newspapers" on the People page and on every
   person page.
3. **A book reference** gives the author, the year, the English title and
   the page ("Breyer 1935, *The German settlements...*, p. 14"; People 4).
   **A reference to Minakowska's database** gives the section name in English
   ("Ancestors" for *Przodkowie*). Labels like "Before the first page" are
   replaced by the page or a plain "title page" (People 5). The section names
   come from a small table in the build, so they are translated once.
4. **The sentence beside each reference** follows the rules of phase 3.
   Where there is no such sentence yet (most of a person's mentions in the
   documents), the reference shows the document's title alone until one is
   written. Writing them is phase 3's work, not this phase's.
5. The rule goes into HOUSE_STYLE ("References"), and `verify_site.py`
   checks that every person page uses the include.

## 3. The sentences beside related documents and references (Doc 4, Doc 5, Style 1)

The rules (into HOUSE_STYLE, with the editor's examples):

- **Not "the"**: "A transfer of 7 September 1768 ...", not "The transfer ...".
- **First mention**: the sentence is read after the document's introduction.
  A person or term that the introduction has already introduced is named
  briefly ("Tracholz"). One that has not is introduced ("Jan Tracholz, a
  merchant of Witkowo"). A word that needs explaining ("transfer") is said
  plainly ("a deed by which ... made over ...").
- **At most about 40 words, two lines.**
- **No lists strung together with colons** (Style 1). The editor's example
  of what not to write: "He lacks the papers he needs: they are with the
  heirs of his uncle's widow, and he has sued for them but not yet received
  them." This rule holds for all prose on the site, not only these sentences.

The sentences live in three places: `reference/connections.yml` (94),
`literature/links.yml` (193) and `reference/related_sentences.yml` (17), with
the sentences of the timeline events. Each is read beside the introduction of
the document it is shown on, since the first-mention test depends on that
page. The work goes holding by holding:

1. A script lists, for each document page, its introduction and the
   sentences shown on it, with their word counts.
2. A Sonnet sub-agent drafts the new sentences to the rules, one holding at a
   time. Claude checks every one against the documents and the introduction
   before it is written in.
3. `verify_site.py` gains two checks: no sentence over 45 words, and none
   beginning "The ".

The colon rule over the whole site (summaries, bios, era pages, holding
pages, place pages) is a sweep of its own (the editor's answer, section 7):
a script lists every sentence that strings clauses together with a colon,
and they are rewritten holding by holding, page by page.

## 4. The People page and the bios (People 8, 9, 12, 14-17; Person 5)

- **Moves** (`reference/people_relevant.yml` or wherever the eras are
  assigned):
  - Xaver Jezierski goes to "The insurgency and the emigration", written
    "Jezierski, Xaver" (People 12).
  - The people of "Named only in the literature" go into their eras, and the
    section is removed (People 14).
  - Glenck; Hawich; Honricks, Martin; Zerboni di Sposetti, Joseph;
    Drucki-Lubecki, Franciszek Ksawery, Prince; and Erdmann, E., Pastor go
    into the "Other people" part of their eras (People 15).
- **Kościuszko**: the sentence on the copy of his letter of 3 September 1798
  is removed (People 16).
- **The bios read again** (349 entries in `reference/people_bios.yml`):
  - About the person, not the document. "His title reads ..." and the like
    are removed (People 8, Adratyński).
  - The heading and the bio do not repeat each other. The heading is the
    name ("Mikołaj"), without "documented" where the bio gives the date.
    Nobody is named by a role before they are introduced ("the duke's
    treasurer" before the duke) (People 9).
  - Hohenlohe and the Zelmer family are named at most twice. Most bios now
    introduce their person through the Prince's estates. The People page's
    era heading can say it once, and the bios name the estate or office alone
    (People 17).
  - No colon lists (Style 1).
  - No "the edition" (Person 5). `verify_site.py` gains a check for the words
    "the edition" and "die Edition" on readers' pages.
  
  This goes era by era: a Sonnet sub-agent drafts, Claude checks every bio
  against the documents it cites, and the editor sees one era's results
  before the next is begun.
- **The German bios** (`bio_de`) follow the same changes. HOUSE_STYLE keeps
  German summaries for later, all at once; but a bio changed in English and
  left in German would contradict itself, so the German is changed with it
  (section 7 asks).

## 5. Edit mode across the site (Site 1)

- A switch in the footer, "Edit mode", kept in the browser
  (`localStorage`) until it is switched off. While it is on, every document
  page opens as with `?edit` (`layout-editor.js`), so the editor can go
  through the documents without changing the link each time.
- **Person and place pages editable too.** The editor marks changes to a
  page's texts (the bio, the place's text), and the page exports them in a
  file, like `english_layout_<date>.json`. An import script then writes them
  into `reference/people_bios.yml` or the gazetteer, for Claude to check and
  rebuild. Section 7 asks which texts the editor wants to edit.

## 6. Places (Places 1-3) and the to-do item

- **Italics for places that no longer exist** (Places 1). The gazetteer
  already records it: `status: extant` (77 places) or `status: historical`
  (51). The lists show the historical ones in italics, with a line at the foot
  of the page: "Places in italics no longer exist." Recommended.
- **The place types** (Places 2). The gazetteer uses 26 kinds, among them
  village, hamlet, settlement, locale and isolated-dwellings, and some
  mistakes and gaps: `null` (garbin, kowaliska, posada, potaszniki),
  `unknown` (hagrowo, kuzoi, sadornicz), Michalinów Olędry and Wrąbczynkowskie
  Holendry as `village` though they are Olęder settlements, and both `mound`
  and `mounds`, `windmills` beside `windmill`. The labelling page turns
  hamlet, settlement and isolated-dwellings into "village" (`KIND2SHOWS` in
  `pipeline/maps/label_page.py`). That is why 226 of the 351 labels are
  villages.
  - **The proposal.** The gazetteer keeps the finer kinds, which record what
    the place was. A short fixed list says what a map label shows: town,
    village, hamlet (hamlet, settlement and isolated dwellings), Olęder
    settlement, folwark, mill, tavern, forest, water, field or hill, and
    other. The labelling page offers that list, the import checks it, and a
    report shows every label whose type differs from its place's kind, for
    the editor to rule on, not to be changed silently.
  - The errors are listed for the editor first: nothing is changed in their
    gazetteer text without their word.
- **"Folwark"** (Places 3). Recommended: keep *folwark*. It is already a
  glossary entry and appears 119 times on the site. No English word fits:
  "manor farm" or "home farm" loses the meaning of a farm worked by the
  villages' labour service. Its first mention on a page is glossed ("a
  folwark, the manor's own farm").
- **To-do** (To-do 1). An item to mark Białobrzeg on every map, kept until
  done. The gazetteer's Białobrzeg (on the Warta, 10 km west of Zagórów,
  gmina Pyzdry) is already in the labelling page's place list, so it can be
  chosen there now. The note says "Białobrzeg, Ląd": section 7 asks whether
  that is the same place.

## 7. Questions for the editor

1. **Białobrzeg.** Is "Białobrzeg, Ląd" the gazetteer's Białobrzeg (on the
   Warta near Pyzdry, gmina Pyzdry), or another place by Ląd that needs a
   gazetteer entry of its own?
2. **Edit mode on person and place pages.** Which texts should be editable:
   the bio, the heading, the place's text, the summaries of the references?
3. **The German.** Should the bios' German follow each English change as it
   is made (recommended), or wait for the German pass?
4. **The colon rule.** Applied as each page is next touched (recommended), or
   a sweep of all the prose now?
5. **Hohenlohe and Zelmer "max twice".** Twice on the People page as a whole,
   or twice per era section?
6. **Place types.** Accept the proposal above (finer kinds in the gazetteer,
   a short fixed list for the map labels)?
7. **Italics** for historical places and **folwark** kept: agreed?

### The editor's answers (2026-12-05)

1. Białobrzeg: the gazetteer's Białobrzeg (gmina Pyzdry) is the one meant.
2. Edit mode: every text in paragraphs on person and place pages is editable.
3. The German bios follow each English change as it is made.
4. The colon rule: a sweep of all the prose on the site now, not page by page.
5. Hohenlohe and Zelmer: at most twice on the whole People page.
6. The place-type proposal, italics for historical places, and *folwark*
   kept: all agreed.

## Progress

- Phase 1: done and published 2026-12-06 (the place pages' map references
  were already in the asked form; the editor was asked which page differed).
- Phase 2: done for the People page, the person pages (published 2026-12-06)
  and the place pages, 2026-12-06
  (`references_site.py`, `references.html`; HOUSE_STYLE "References"). The
  line under a document is the summary's sentence that names the person
  until phase 3 writes one. The place pages followed the same day.
- Phase 3: the "Related documents" sentences done 2026-12-06 (all 271 keep
  the rules; verify_site checks them). The colon sweep: the timeline done
  2026-12-08 (checked by verify_site); the era pages, the bios and family
  entries, all the summaries and the holding pages 2026-12-08. The sweep is
  complete.
- Phase 4: the moves and the Kościuszko sentence were done with phase 1.
  The bios: the medieval era done 2026-12-08 (headings the names, German
  following, Gelanski's false match and wrong bio corrected); the
  Hohenlohe era done 2026-12-08 (243 people; no bio of the era names
  Hohenlohe or Zelmer; the old bios corrected against the documents where
  they differed); at the editor's "Continue", the boundary-dispute era
  (35) and the four small eras (22) the same day. Every bio on the People
  page has now been read against its documents.
- Phase 5: built 2026-12-08. The footer's "Edit mode" button
  (`assets/editmode.js`, kept in localStorage `tf-edit-mode`) opens the
  layout editor on every document page and, on person and place pages,
  `assets/page-text-editor.js`: every paragraph editable, a bar with Export
  (`page_texts_<date>.json`) and "Discard this page's changes".
  `pipeline/review/import_page_texts.py <file>` (check, then `--write`)
  writes the changes into the reference files. Waiting for the editor to try it.
- Phase 6: done 2026-12-08. The italics for historical places were already
  built (51 places, the note at the foot). The map-label types are the agreed
  short list in the labelling page, `import_labels.py` and `map_pages.py`;
  labels saved under the old types are read under the new ones
  (`LEGACY_SHOWS`), so no saved file changed. `pipeline/maps/label_kinds_report.py`
  writes the report (88 labels differ from the gazetteer, 11 gazetteer kinds
  to look at), to-do t966. Nothing changed in the gazetteer or the labels.
  *Folwark* kept: its first mention glossed in the three passages of Claude's
  prose (APŁ 39/98/0/-/1333's page and its summaries 3 and 4); the
  gazetteer's uses are the editor's text and stay. Białobrzeg: to-do t965. "The edition" removed from readers'
  pages and checked by verify_site.

## Order of work

Phase 1 first (it changes no prose). Phase 2 then gives the standard the
other phases fill. Phase 4's moves and the Kościuszko sentence are quick and
go with phase 1. Phase 3 and the bios go holding by holding and era by era,
each committed as it is done. Phases 5 and 6 wait on the answers to
section 7.
