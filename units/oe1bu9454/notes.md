# Oe 1 Bü 9454

318 documents, 869 manuscript pages, 1798 to 1816. The backbone of the edition.

## Provenance

Hohenlohe-Zentralarchiv Neuenstein. 549 archival scans, each a two-up photograph of
one or two document sides. Cropped to 872 single pages by `crop_scans.py`, with the
bifolium cases split again by `split_spreads.py`.

## Transcription

Machine-transcribed from Kurrentschrift, not by a human palaeographer. That shapes every
editorial decision in `rulings.yml`: the failure mode is plausible German that is not what
is on the page, so readings that could not be settled from evidence were left alone rather
than guessed at.

## Quirks worth knowing

- **The archive's numbering is not chronological.** Letters 1 to 74 are a jumbled block
  spanning 1806 to 1815; 75 to 301 run in order from 1798. Numbers 302 and 303 sit outside
  the sequence.
- **Several archival numbers hold more than one document**, split into sub-records: 72 into
  72a to 72f, 74 into 74a to 74e, and so on. Each keeps a link back to its parent.
- **Three documents survive in two copies**: 48 and 302 are the same letter of 7 March 1809
  transcribed twice, as are 72d/72e (German and Polish) and 118b/118c. The duplicate pairs
  are the only place in the corpus where two independent transcriptions of one page can be
  compared, which is what makes them valuable.
- **One financial figure differs between the two copies** of the 7 March 1809 letter,
  23,000 against 32,000 Rthl. Both are faithful to their own page, so the discrepancy
  belongs to the original copyist.
- **Letter 72e is Polish and 283 is French.** Everything else is German.
- **Four archival numbers have no surviving text**: 121, 181, 225, 293. Letter 9 was marked
  "skipped" until 2026-10-15, although its scan shows a damaged leaf (see "Letter 9" below).
- **150 uncertain readings** stand marked in the text, 98 illegible and 52 offered as
  guesses.
- **Letter 48's two page-image pairings were never human-confirmed.** They are
  `status=auto, confidence=check` in the scan map, and 48 is the corpus's accuracy
  benchmark, so it is worth an eye.

## Damage

Five passages are damaged. Their line ranges are in `rulings.yml` under `damage`, and the
loader now validates each against the corpus line count. Two of the five ranges that had
been hardcoded in `build_db.py` pointed past the end of the file, which is why `has_damage`
was false for every record until this was fixed.

## Correcting the 2026 transcription

The new transcription (September 2026) is a fresh machine reading, hand-corrected by the
editor for names and layout. Everything else still carries the machine's errors. It shares
94.6% of its words with the old transcription, so the old one is not an independent check:
where the two differ, that is a place to look, not a verdict. The old rulings are treated
as candidates only, because some rested on words around them that were themselves misread.

What gets corrected without asking: one word for one word, close in letterform (0.6
similarity or better). The evidence must be more than "it reads better": the twin copy
(48/302), the same word written correctly elsewhere in the same document, the corpus
attesting the word several times, or a fixed phrase (`in Stand gesezt`, `Dies laße der
Himmel gelingen`, `am erwünschten Ziele`). Names, figures, abbreviations, Polish, French
and Latin are never changed, and neither is anything that would change the meaning.

A word that is clearly wrong but has no correction that meets that bar is left as
written, with no `[?]` added. It is logged in `review/oe1bu9454/unresolved.md`, and only
the few where meaning is at stake go to the editor.

How this machine goes wrong, from the pilot:
- **zz read as pp**: `unterstüppen`, `ersappen`. Triebenfeld doubles z (`besizze`,
  `durchsezze`), and corrections keep his spelling.
- **ß read as b**: `weib`, `lieb` for `weiß`, `ließ`.
- **m/w and w/r**: `gemiß`, `gemartet`, `Rückweise`, `Wollmacht`.
- **A real word swapped for the right one**: `bewürbt` for `bewürkt`, `geringen` for
  `zwingen`, `gelegen` for `gelingen`, `gewesen` for `genesen`. Only the sense catches these.
- **Don't complete a broken word from a fixed phrase in another language.** The pilot
  turned `me¬mora` into `me¬moria` (Pro Memoria); the editor read `me¬moire` on the
  scan, the French *mémoire*. He writes French terms freely, so a wrapped or broken
  word is completed only from a witness (the twin, the same word elsewhere in the
  letter), never from what the phrase is usually called.
- **Recurring misreadings too far from the page form to fix one by one**: `Eine
  Durchlaucht` for `Ewr Durchlaucht` (42 lines), `Jagt` for `Jezt` (12), `Schaden Sie`
  for `Schicken Sie` (5). These wait on an editor's ruling.

Every applied change is in `units/oe1bu9454/transcription_decisions.csv`, with its reason,
and in `review/oe1bu9454/transcription_fixes_applied.md`, with the line before and after.

Two rules added after the second spot check (2026-09-27), because all three of the
editor's corrections so far were readings taken from sense rather than from a witness:
- **No corrections inside a largely garbled letter** (17, 114, 138). When the words
  around a slip are themselves unreliable, a repair builds on sand: `Räumig` in 138 went
  to `Räumung`, and the editor, looking at a messy hand, doubts it. Those letters wait for
  a fresh reading; the five fixes already made in them were reversed.
- **A real word is replaced by another real word only with a witness**: the twin, the
  same letter, or a fixed phrase attested elsewhere in the unit. `muß er rest stehen` was
  changed to `fest` on sense alone, and the page says `rest`.

Two exceptions to the similarity bar, both deliberate. The editor ruled three
recurring misreadings to be corrected wherever they occur: `Eine Durchlaucht` (Ewr),
`Jagt` (Jezt), `Schaden Sie` (Schicken), and on 2026-09-27 also `Jedes` used as a
conjunction (Indes, 28 lines; the determiner *jedes* left alone) and `schulen` in a
request to send (schicken, 5 lines; `Schulen` for *Schulden* left alone). And a two-letter non-word with only one reading (`Iu` for `In`) is
corrected, because a similarity score on two letters means nothing.

Names the editor had already corrected elsewhere are corrected where the same letter
spells them right: `Metzer` for Melzer, `Metzig` for Melzig, `Gencks` for Glenck.

Pilot spot check (2026-09-27): the editor checked 19 of the 109 pilot changes against
the scans. 18 were right; the one miss is the `me¬moire` rule above.
Second spot check, batches 1-3: 21 of 22 right; the miss was `rest`, above.
Third spot check, batches 4-6: 24 of 25 right. The miss was a spelling, not a word:
`Jahrlehns` went to `Darlehns` and the page has `Dahrlehns`. A slip is mended to the
form nearest the page letters, keeping his own spelling, not to the standard one.

Fourth spot check, batches 7-9: 24 of 25 right. The miss was again a word completed from
a fixed phrase: `Töchte` went to `Dichten` ('Dichten und Trachten'); the editor reads
`Tieften[?]`. Both misses of this kind (`me¬moire`, `Tieften`) came from a phrase alone,
with the page word well away from the phrase word. From batch 10 on, a fixed phrase is
evidence only when the page word is close to it (similarity 0.75 or better); below that it
needs a witness in the letter itself.

The old transcription is a useful witness for place names: where it read a place the
edition knows and the new text has a non-place (`Breiten`, `Wun`, `Beedlau`, `Uria`), the
new text is wrong. Ten such were corrected on 2026-09-27; the editor confirmed Breslau
(177) and Brieg (260) on the scans.

- Letter 213, line 88: I had corrected `Feeder` to `Feder`. The editor reads the page as
  `Fe[e?]der`, and that reading now stands. A doubled letter may be his own spelling, so
  a nonword that differs from the right word only by a doubled letter is left alone.

- `d` after a figure (2026-09-27). The transcriber often read `rt` as `d`, but `d` is also
  the pfennig mark (`14 gg 11 d`) and `d.` a date (`den 22 d.`). A `d` after a sum in the
  thousands is `rt`: nobody counts that in pfennig. It was changed in letters 1 (the editor's
  reading), 31, 35, 38, 213 and 221. After gg, or in a date, `d` stays. Small sums (letters
  19, 68, 180, 191, 208) could be pfennig or ducats and are left for the scan.

- Spot check, batches 13-16 (2026-09-27): 24 of 24 answered rows correct. The 25th,
  `frange` -> `fange` in letter 277, was the editor's own query and now reads `fienge`.
  All sixteen batches are done: the pass is complete.

- `d` after a figure, settled on the scans (2026-09-27): every `d` after a plain figure the
  editor checked was `rt`, small sums included. `d` is pfennig only after gg (`14 gg 11 d`).
- Hube/Huben is his form in the letters of 1805-06 (confirmed in letter 173); Hufe/Hufen
  elsewhere. Neither is corrected to the other.
- Letters 48 and 302 are twins that really differ at line 8 (Abweisung / Anweisung).

- Doubt marks resolved from context (2026-09-27). At the editor's instruction, the [?]
  words were read against their context and decided without a per-word review: 95 words
  settled (97 marks), each with its reason in transcription_decisions.csv, and every
  changed line re-read afterwards. Abbreviation expansions such as Cur[landische?] were
  not touched. Letter 41 now reads "Mein Tichten und Trachten" (the editor sees a T;
  Luther's wording, Genesis 8:21). Left marked because the context allows more than
  one reading: facule (626), cst (753), rt d'or (3081), prore¬netica (3202),
  Klag: Courant (3254), Resoussten (3985), [?]ammern (12051), Sliedt (12972),
  decontinanciert (13606), Labirath (13637), monreniren (17475), plus about 320 names,
  figures and garbled phrases that need the page.

- Beguelin (2026-09-27): the name was standardised as "Beugelin"; his own signature
  (letter 283) is Beguelin, Heinrich von Beguelin. Corrected in all nine places, in
  reference/name_rulings.json, name_seeds.json and derive_correspondents.py.
- The editor's own expansions checked against context (2026-09-27): 73 confirmed (the
  ? removed, the bracket kept to show the letters were supplied); 36 corrected, among
  them [C?]rbe -> [Ba]rbe, Allanten[Allantezers?] -> Alentours, Eisen[hardt?] -> Eisen
  (iron), [f?]oulagirt -> [s]oulagirt, [L?]atente -> [T]alente, Gu[r?]l -> Curl. About 65
  are left marked: figures, dates, unknown names and places, and letters the context
  cannot fix.
- Cur. expands to Cur[ische], his own full form (Curische(n) 38 times); Curl. to
  Curl[ändische] (Curländische twice). Corrected 2026-09-27 at the editor's query.
- Settled letters lose their brackets (editor, 2026-09-27): [T]alente -> Talente. Brackets
  stay only where they expand an abbreviation (Cur[ische], K[öckritz], St[ein]:). The
  abbreviation is Cur., never Curl.: the four Curl forms and Curl[ändische] were corrected.

## Names and places pass (2026-09-27)

- 30 name misreadings corrected in the text, each against the correct form in the same
  letter or throughout the unit (Steyemann -> Stegemann, Winzingerock -> Winzingerode,
  Krotosryn -> Krotoszyn, Bertenstein -> Bartenstein, Metterich -> Metternich ...).
- His own spellings are NOT normalised in the text (Köchritz, Steegemann, Humbold, Glenk,
  Franckfurth). They are recorded as variants in reference/people.yml and places.yml, so
  the index finds each person under one entry. Köckritz, Stägemann, Humboldt, Hardenberg,
  Schlabrendorff, Eysenhardt, Göschel, Talleyrand, Schenck, Meierowitz and Trzciński no
  longer split across two or three entries.
- New entries: Beyme, Hohenlohe-Bartenstein, Radziwiłł, Gneisenau; Sachsen, Krotoszyn,
  St Petersburg, Bayern, Meseritz, Polnisch Wartenberg, Frankfurt am Main (kept apart from
  Frankfurt an der Oder: "am Main"/"a/M" decides). Dresden and Öhringen now match the
  plain spellings Dresden and Ohringen.
- name_catalogue.py rewrites reference/name_seeds.json as a side effect, with a much
  looser list (325 seeds against 198); a rebuild then indexes words like Gottes and
  Johanni as people. The committed list was restored. Do not keep its seeds export.
- Standardised (editor's ruling, 2026-09-27): 345 name spellings in the text now use the
  correct name - Steegemann/Stegemann -> Stägemann, Humbolt -> Humboldt, Köchritz ->
  Köckritz, Taillerand -> Talleyrand, Eberhardt -> Eberhard, Beym -> Beyme, Portalis ->
  Pourtalès (except letter 266, where he corrects "Pourtales / nicht Portalis" himself),
  Trzcinski -> Trzciński; places to one spelling (Trąpczyn -> Trąbczyn, Schlawenzitz ->
  Schlawenschitz, Kontopp -> Kontop, Franckfurth -> Frankfurt, Ohringen -> Öhringen,
  Sachßen -> Sachsen). German place names are kept where the index heading is Polish
  (Zagorowo, Kaemen, Wittow, Peisern). Married names stay distinct (Dąbska, Moscinska).
  This supersedes the earlier rule to keep Humbolt, Ohringen, Kontopp and Zagarow.
- Index fixes: Wien no longer matches "Wein" (wine, Weinachten); Eberhard, Stössel merged.
  Known misfile: letter 10 line 22 (1815) "in Frankfurt" is Frankfurt am Main but is
  counted under Frankfurt an der Oder, since a bare "Frankfurt" cannot be told apart.
- Trieb is Triebenfeld: letter 20 "v Trieb:" expanded; "Triebunal" -> Tribunal (217);
  "Triebstender" -> Triebfeder (158). Stocki is a village in 14526 (docs 18, 19), not
  Otocki. Radozimski (14526 doc 28) against Radzinski is with the editor.
- Winnica = Wieniec (editor, 2026-09-28): "Winicer Forste" (letter 103), "nach Winnica …
  die Uebergabe an Dąbrowski" (136) and "Winniec" (286a) are all the Cujavian estate
  Wieniec; merged in reference/places.yml and in the estates in focus. Otocki (a person,
  9454) and Stocki (the Betsche village Stoki, 14526) were already separate entries.
- Estates in focus for all 314 letters are in rulings.yml, documents: estates, with the
  rules at the head of that section (majorat, Pohl Güter, Güter Tausch; datelines,
  chanceries and journeys excluded).
- Names pass, second round (2026-09-28): 53 people and 85 places added to the index
  (Prinz Adolph, Prinz George, Constantin, Landskoy, Stenger, Bally, Albrecht, the Kuh
  brothers; Warschau, Paris, Neisse, Rußland, Württemberg, Memel, Stettin, Boyadel,
  Grüneberg, Karge, Ruschinowitz ...). Michelis is the merchant Michaelis, not a date;
  the text now says Michaelis. 21 further misread names corrected (Tiorge -> George,
  Treibenfeld -> Triebenfeld, Bennebirg -> Henneberg, Kaemin/Kelm -> Kaemen/Kulm ...).
  Magdeburg matches only "zu/nach/von/in/bis Magdeburg": the deeds' "Hufe Magdeburg" is
  a measure. The one-off names still without an entry are listed in
  review/oe1bu9454/names_without_entry.md; the register of creditors (303) is not indexed.
  On 2026-12-25 the editor ruled that whoever is named in more than one document gets an entry; the names that
  stand in one document only are found by the search on the People page.
- Watch-list: Hawich (editor, 2026-09-28). The transcriber misreads this name often -
  Habisch, Habich, Habik, Habick (letters 31, 302), Hawick (198). All now read Hawich;
  the forms are variants of his entry in reference/people.yml. Check any new H-a-?-i-?
  name near Zagorowo, the Justiz or a Vollmacht against him first.
- Unidentified names read on the scans by the editor (2026-09-28): Wirr -> Wien, Türth ->
  Fürth, Münse and Nüsse -> Neisse, Peision -> Peisern, Ulre -> Ulm, Palzen confirmed;
  tentative, so still marked: Neasal[?] (letter 66; perhaps Neusalz, named in the same
  letter), Neufallen[?], Spiane[?], Sa[?]en. Syten, Brafurt, Sansenberg, Scharnewand are
  as written. Lottom[?], Stache[?], Ternuis[?], Rewen[?] remain unread.
- Titles (2026-09-28): 15 misread titles corrected (Gehl/Guhl/Ghl/Gel. Rath -> Geh. Rath,
  Gehen Stadt Rath -> Geheimen Staats Rath, Gnl. Leg. Rath -> Geh. Leg. Rath, Haßrath ->
  Hofrath, Geſame -> Geheime, Referandurius -> Referendarius). The editor's expansions were
  aligned with the standardised names (Hard[enberg], Humbo[ldt], B[eyme], Tal[leyrand],
  Gneis[enau], Krot[oszyn], W[ürtemberg]). Then, at the editor's ruling, each title's
  spelling standardised to his most common form: Hoffrath, Krieges (und Forst) Rath,
  Staats / Fürst Kanzler, Bürgermeister, Prefect / Podprefect, Cabinets Rath, Medicinal
  Rath, Justiz, Justiz Commissarius, Secretair, Ober Landes Gericht, Landrath.
  Abbreviations are left as written (K. R., Cab:, O. L. G., J. C.).
- Title abbreviations expanded in brackets (editor, 2026-09-28): Gen[eral], Lieut[enant],
  Geh[eime / eimen / eimer] by the word before it, Min[ister], Exc[ellenz], Ass[essor],
  K[rieges]. R[ath], Kr[ieges]. Rath, C[abinets]. R[ath], Cab[inets], St[aats]. K[anzler],
  J[ustiz]. C[ommissarius], O[ber]. L[andes]. G[ericht], O[brist]. L[ieutenant] (letters
  288, 290), O[ber]. P[räsident], M[edicinal]. R[ath]. C[osmar], Hoffr[ath], Trib[unals].
  "Gen. St. R. Stägemann" (letter 2) is Geh[eime]; "Geh. Lab. Rath B." (179) is Cab[inets].
  Left unexpanded as undecidable: H. z. M. v. Kirche[?] (8), H. M. v. Pirch (59), Gen.
  Haugwitz (79), Sr Min. Sanitz (245), pp. Min. (239), H. C. R. R. N Weigelts (64),
  H. R. R. Falz (207), Gl. (56, 297), Geh. Ewang Rath (78), Geh. Einweg Rath (81, perhaps
  the Geh. Finanz Rath Schulze of letter 83), K. R. Bernhardi (152).
- Abbreviations read on the scans (editor, 2026-09-28): H. M[ajor]. v. Pirch (59); Geh[eimen].
  Finanz Rath for "Geh. Ewang Rath" (78) and "Geh. Einweg Rath" (81) - Schulze, as in 83;
  Gr[af]. Haugwitz (79); pp. Min[ister]. (239, Hardenberg follows); Sr Maj[estät].
  Sanct[ionirte] Acte (245); "Gl. F." reads Gr. F. (297). K. R. Bernhardi (152) stays.
  Open: H. C. R. R. N Weigelts (64; the editor sees perhaps H. C. K. K. N.), H. R. R. Falz
  (207; Regierungs Rath not supported), H. z. M. v. Kirche[?] (8), Gl. Listog[?] (56).
- Trial second reading, letter 251 (2026-09-28): read blind by Claude from the uncompressed
  original scan (J:\...\Oe 1_Bü 9454\processed), cut into enlarged strips; no API. The
  editor checked the 27 differences on the scan: the trial was right on 23, right in the
  word but not the detail on 2, wrong on 1 (Allersebnißest stands), 1 undecided (ihm/ihn).
  26 corrections applied. The project's own scans are compressed (1100x1450, 350 KB
  against 1268x1671, 1.3 MB): use the originals for any re-reading.

## Trial reading, letter 144 (2026-09-28)

A second reading of letter 144 (Amelang) from the original scan was put to the editor as a spot sheet. Ten of fourteen rows confirmed: Befehl vom, dem Graf, Schulenburg, nähere, meiner, einzuberichten, der, unterthänigster Diener. Not decided: v. h. (possibly v. M. or c. h.), Früh/früh, and thenigtes (Unter-thänigkeit), which stay as written. My first pass misread four phrases the current text had right, so I'm not trusted as a blind reader, only as a check on garbled words.

## Garbled letters: fixes with a witness (2026-09-28)

The paid second reading was tried on letters 144 and 251 and rejected: Opus 5 matched 56% of the confirmed words of 251, Opus 5.5 72%, against 89% for the recognition model's own text. The editor then asked for three free routes instead. The rule "no corrections inside a largely garbled letter" is narrowed, not dropped: inside those letters a word is changed only when a witness settles it, and never on sense alone.

- **Fixed formulas.** Address and closing formulas (Durchlauchtigster, Hochfürstlichen Durchlaucht, Hochwohlgebohren, in tiefster Ehrfurcht ersterbe, habe die Ehre, zu Füßen).
- **The corrected form is used elsewhere.** The new word or phrase must occur in the unit's other letters (checked with a phrase count across all three units), or in the same letter. A form the letters never use is not brought in, however likely.
- **One reading.** A handful of non-words where the sentence allows only one word (abgefeimter Bube, dienstags höchstens Mittwochs, das Heer Ihrer General bevollmächtigten).
- **Copies.** No garbled letter has a copy, draft or quoting reply in any of the three units: a shared rare-phrase search finds the known twins (48/302, 118b/118c) but nothing for these.

220 fixes in 26 letters. No doubt mark was removed; figures, dates and the editor's marks were not touched. Much stays garbled and is left as written.

Spot sheet on the garbled-letter fixes (2026-09-28): the editor checked 10 of 20. Seven confirmed, two undecidable from the page (gesezt, gerechnet: kept, as the grammar decides them), one wrong: letter 8 `schweizt` -> `schweigt`, where the page starts sp-; now `Spreizt[?]` on the editor's reading. The miss was a non-word with more than one plausible repair; the formula and same-letter fixes all held.

## Nonword and line-break sweeps (2026-09-28)

- **Nonwords (47 fixes).** The project's spelling audit (rare form one Kurrent slip from a common one, checked against DWDS) gave 76 hits in this unit; 32 were slips, the rest period spellings (Augenblik, Zukunfft, gebetten, dardurch) and were left. A second pass looked only at near-misses of the formula words (Durchlaucht, Hochfürstl., Hochwohlgebohren, Durchlauchtigster, verharren) and fixed 15 more.
- **Line-break words (51 fixes).** Each word split with ¬ or - was joined and checked against the vocabulary of all three units. Of 174 hits most were dashes used as punctuation or correct words; 51 were misjoined or misread halves (Stage¬mann, Abla¬ben for Able¬ben, Vorsche¬rung, ge¬blacht, Schim¬melfennigs). Only the broken half was changed; the break stays where the page has it.
- **Wider nonword sweep (73 fixes).** The audit was rerun on this unit with a lower bar (any single-letter difference, words of 5+ letters, a neighbour used 5+ times): 2,157 hits. Period spelling variants were dropped by rule, and every remaining rare form was looked up in DWDS; the 200 that DWDS does not know were read one by one. 70 forms were clear slips (Revenien, Puppiere, Hypothique, Magestät, Polagewo, Krotoczyner, Pourtales, Kaeminer, unsomehr), fixed wherever they occur. The rest stay: period forms, doubtful contexts, and names the editor has open (Rewen).

## Line-end marks (2026-09-28)

The editor's convention: a word broken at the line end is marked ¬; a real hyphen (a compound written with -) or a dash stays -.
- **- changed to ¬ (61 lines).** A word broken at the line end with an attached - (Ver- / mögen, Durch- / laucht, kön- / nen), plus one ‗. Left as -: compound hyphens (Haupt-Ersaz, Hypothequen-Scheine, Zahlungs‗Sistirung), dashes written against the word before a new sentence (Kinder- / Ich habe), and every spaced dash (checked: none hides a broken word).
- **¬ changed back to - (73 lines).** ¬ stood where no word is broken: a whole word at the line end and a new word or sentence on the next line (Herz¬ / Der Bericht, Monath¬ / Eine, Gesund¬ / und glücklich), and ten compound hyphens (Vestungs¬ / Strafe, Ober¬ / Consistorial, Cammer¬ / Director, Zeit¬ / Verhältnisse). These look like dashes caught up in the change to ¬; the reading copy would otherwise run the two words together. Truncated words before a new sentence (abgefü¬ / Ich) were left, since the page may break there.
- **Split-word DWDS pass (24 fixes).** Every word broken with ¬ that occurs nowhere unbroken was joined and looked up in DWDS; of 271 unknown forms, 24 were clear misreadings of one half (Bä¬sowicht, Ver¬schauungen for Verschanzungen, Ober¬schließen for Oberschlesien, Add¬nau for Adelnau, verne¬theilt for verurtheilt).
- **Correction to the 73 (editor 2026-09-28).** The transcriber sometimes put ¬ at a line end where no mark was needed, so each of the 73 was judged again on its own: 46 end a sentence before a new one and keep the writer's dash, spaced as elsewhere (Herz - / Der Bericht); 27 need no mark at all and it is removed - 17 where the phrase simply runs on (recht Gesund / und glücklich, bey Ihm war / befallen) and the 10 compounds, which these letters write as two words (Vestungs / Strafe, Cammer / Director). The resolver had already treated all 73 as not joined, so the reading text was never run together; the earlier change to - had briefly put a stray hyphen into it. No other line-end - was touched.
- Three of the 61 new ¬ breaks were judged "split" by the line-break resolver because the joined form is a period or garbled spelling (abge¬reißet, über¬wurden, Ze¬tressen); they are held as "join" in linebreak_decisions.csv.
- **The remaining ¬ marks (2026-09-28).** Of 1,111, the line-break resolver joined 941 on evidence. The 170 it did not were read one by one: 43 are real breaks whose joined form is a period, Latin or name spelling (Phi¬lipsborn, Solcher¬gestalt, 23¬ten) and are held as "join"; 23 were stray ¬ between two whole words and removed (gab den Dienst¬ / auf); 11 were real breaks with a half misread and fixed (Ge¬unsung → Ge¬nesung, Wa¬nehmen → Ver¬nehmen, ver¬eigerte → ver¬weigerte); 5 are damage or catchwords and stay. The other 88 - mostly a word whose ending the transcriber lost before a new word (gezüchtiget wer¬ / Hecker) - went to the editor as review/oe1bu9454/break_queries.csv.
- **The 88 queried breaks (editor 2026-09-28).** The editor answered two (nie / aber; sah¬ → Sache). 19 lost endings where the sentence requires one word were supplied in brackets (wer[den], wür[de], erwünscht[en]). For the rest I cropped the original scan at each line end and read it against the candidates: 46 settled (stray ¬ with the word misread, e.g. Wahr¬ → Woche, zie¬ → zur, Sen¬ → Sie; or a real break with a half misread, e.g. Pro¬daß → Pro¬zeß, Ur¬druk → Ur¬laub, Azan¬giment → Aran¬gement). 22 stay as written, in review/oe1bu9454/break_queries_left.csv: the crop missed the line, or the page does not settle it.
- **The last 22 breaks (editor 2026-09-28).** All answered on the spot sheet and applied as the editor read them; letter 47 unglaub¬ became ungeduldig on the editor's request for the likeliest word. Two stay as written (letter 72f erb¬, letter 223 ver¬: obscured).
- **Johanni (2026-09-28).** Six places where the feast day (the Midsummer rent and interest term) was transcribed Johann - after auf, gegen, bis, and Weinachten und Johann ab - now read Johanni; Johs expanded to Joh[anni]s. Left: Johann as a first name (letter 303), Ober Johann[?] in letter 287 (possibly Archduke Johann), and zwischen Johann Fürstens in letter 231.
- **Brzechffa (editor 2026-09-28).** The transcription's Brzechsta (63 places) is standardised to Brzechffa, the family Brzechwa vel Brzechffa, herb Jastrzębiec. His signatures read Brzechfa (72d) and Brzechffa (72e). New curated entry in reference/people.yml; seeds, name rulings and glossary updated.
- **Brzechffa confirmed (2026-09-28).** The editor found him in Kaliski wysiłek zbrojny 1806-1813: 'pod prefekt pow. konińskiego Brzechffa', writing from Konin on 14 May 1809 to Różnowski, podprefekt of Pyzdry (Bibl. Uniw. Warsz. rkp. 210, t. XVII). This confirms both the spelling and his office: sub-prefect of the Konin district. No first name given.
- **Editor's watch-list (2026-09-28).** Königl. Majestät (2 misreadings), Suma → Summa (2), sign-offs zu/Im → In (16, plus erſt erbei → erſterbe), stray French (7 fixed: un → und, par forte → par force, pas → par, et → v, forzon → façon, grè → gré, and two lost breaks where 'de' was the end of a German word). Seven doubtful ones on review/oe1bu9454/watch_queries.csv. Genuine French phrases (au fait, par force, feu de paille, pour parlez, plus ultra) and the French letter 283 are left.
- **Niedźwiecki (editor 2026-09-28).** Niedziewiecki (17, 9454) and Niedzwiedzki/Niedzwidzki/Niedzwiecki (10, 14526 letter 9) standardised to Niedźwiecki; one person, Maciej Niedźwiecki, lessee of Kopojno and the Propination, who signs Maciey Niedzwiecki. **Propination:** all three units searched for lookalikes; one misreading (Propinaten, letter 169). The two Proposition in letters 223 and 230 are real proposals and stay.
- **Single-letter name initials (editor 2026-09-28).** 45 expanded in brackets where the same letters or period settle them: B[arbe] (30, the Vienna letters 1814-15), B[eyme] (Cabinets Rath B., 2), K[öckritz] and G[eneral]. v. K[öckritz] (5), Z[astrow], Z[erboni], T[riebenfeld], V[oss], P[ourtalès], C[urische] Erben / Mandatarien (3). Title initials (E. M., S. M., F. August, K. M.) and the A. of A. Hahn left as written. Eleven uncertain ones on review/oe1bu9454/initial_queries.csv.
- **The uncertain initials, decided on context (editor 2026-09-28: 'you would be able to best').** B[arbe] in letters 3, 15, 242, 246, 274, 287; B[eyme] in 89, 97, 134 and 215 (der Gros Kanzler B); K[öckritz] and Z[astrow] with them in 97 and 89. Left as written: der bidere B (288, Barbe or Beguelin), den B. in 216 (an estate official, not Beyme), A: in 242/246, Gen. B. at Jena (letter 20).
- **Title initials (editor 2026-09-28).** 66 lines: E[wr]. H[ochfürstliche]. D[urchlaucht]., E[wr]. D[urchlaucht]., E[wr]. K[önigliche]. M[ajestät]., S[eine]. M[ajestät]., Sr M[ajestät], des K[önigs]. M[ajestät]., F[ürst]. / F[ürstin]. before names, F[ürst]. H[ardenberg]., F[ürst]. K[anzler]., F[eld]. M[arschall], G[roß]. F[ürst]. Constantin, K[aiser]. Franz / Napoleon, K[önig]. Murat / von Würtemberg, R[ussischen]. K[aiser]., Gr[oß]. K[anzler]. Beyme, M[inister]., P[rinz]. Adolph, Gen[eral] L[ieutenant], O[ber]. P[räsident], O[brist]., K[rieges]. R[ath]., Hoff R[ath]., G[eheime]. Left: H. (Herr, several hundred), date abbreviations (v. M., d. J.), and the unclear ones (K. M. = künftigen Monats in 249/253, das K. M. in 79, Gr. F. in 297, H. C. R. R. N, R. R. Falz, B. R. Glenck, E. M. in 133, S. M. in 288).
- **Rußland / Pohlen / Posen (editor 2026-09-28).** R misreadings of Rußland/Rußisch fixed (letters 68, 205, 246; Rüßland → Rußland in 275). Posen: 38 forms checked, one misreading (Josen, letter 217). Pohlen: misreadings Pohe, Pohn, Pohlnas Lors fixed; 28 abbreviations Pohl / Pohl. / Pohln / Pol expanded in brackets with the case the sentence needs (Pohl[nischen] Güter, Pol[nisch]. Wartenberg, so wenig als Pohl[en].). Left: im Pohl (letter 213), die Pohl allen (letter 199), Alte Pohln. (179, a place in a list), F Bohlen / Bohle (letter 297), Gr. Pohne (letter 55).
- **Letter 254 page order (editor 2026-09-28).** The last page of the letter (scan 0469_a2, 'alle Luftbarkeiten ... v Triebenfeld') sat after the enclosures 254 a-c; moved so the order is the letter's four pages, then a, b, c. Scans relabelled to match (L254_03 = 0469_a2; a-c now L254_04-06). Lines 18137-18205 of corpus.txt changed places, so line numbers recorded before this in transcription_decisions.csv for that range are out of date.

## Rough transcription flag and open questions (2026-09-28)

- 12 letters are marked `rough` in rulings.yml (17, 21, 33, 36, 38, 46, 114, 138, 161, 176, 217, 296; 245 came off on 2026-10-07, see "Rescans of letters 245 and 289" below): the letter page says the text is still largely an uncorrected machine reading and to check the scan. Take a letter off the list when it has been re-read.
- The editor cannot settle the remaining open questions from the page (letter 64 H. C. R. R. N, 207 H. R. R. Falz, Kircheisen in 8, L'Estocq in 56, Lottom / Stache / Ternuis / Rewen, 144 thenigtes, B. R. Glenck, Gen. B. at Jena in 20, der bidere B in 288). They stay as written.
- Rescans requested for letter 245 (both pages) and 289 page 1 (review/oe1bu9454/rescan_request_final.md): they came and are in, 2026-10-07; see "Rescans of letters 245 and 289" below. The trial reading of 245 (review/oe1bu9454/trial_245.csv) is superseded by it.

## Rescans of letters 245 and 289 (2026-10-07)

The archive's new scans of letter 245 (both pages) and letter 289 (both pages), with the editor's new transcription of each page, are in.
The record is `intake/scripts/rescan_245_289.py` (text and images) and `intake/scripts/summaries_245_289.py` (summaries and reading
record); neither is to be run again.

- **Images.** 245 keeps its page ids (0455_a, 0456_a). 289 was two halves of two captures (0522_a2, 0523_a1); the new scans show each
  page whole and are 0522_b and 0522_c, the editor's names. The old processed images are in the archive folder's `processed/_superseded/`.
  `scan_rename_map.json` and `scan_decisions.json` are in the archive's order (and were CRLF until 2026-10-19, now LF): change a name in them in place, never rewrite them.
- **Text.** Made line by line from the text that stood in the corpus (which had had every correcting pass), the editor's new
  transcription, and the new scans read through enlarged. Where the two transcriptions differed the scan decided. 245 gained its last
  line of page 1, which the old scan had lost at the torn foot; 289 gained the pencil date at the foot of page 1. Marks of doubt: 245
  from 14 to 6 (9 after the editor's answers on the spot sheet), 289 from 13 to 0. 245 is off the `rough` list.
- **The spot sheet "Letters 245 and 289"** (`intake/scripts/spot_245_289.py`; ten rows). The editor answered the six rows of 245 on
  2026-10-07 and they are applied (`intake/scripts/spot_answers_245_289.py`, not to be run again): "praedikat" / "Praedikat" for my
  "praeciat"; "Inträgen" and "Ersaz" stand; "dringen[?]" for my "darin" (the editor: "Looks like dringen?"); "Erröthen[?]" (the editor
  cannot tell); "aus der B[...] Casse" (the editor sees a word beginning with B between). The four rows of 289 were answered on 2026-10-08, each against a picture
  of its line (the editor could not find the lines by their numbers, although the numbers agreed with the document page):
  "zu Brieg" for "zu bring", "Heneberg" without its mark of doubt, "bitte" and "Circa" stand
  (`intake/scripts/spot_answers_289.py`, not to be run again). Nothing on the sheet is open.
- **Left as found** (nothing completed by guess): in 245 the word after "Intresse" at the torn end of page 2 line 2; nothing in 289. The editor's file had the pencil date
  of 289 as "3. Mai 1815." at the head; it reads "5. Mai 1815." and stands at the foot.
- **English.** Revised in session to follow the German (`intake/translation/doc245.yml`, `doc289.yml`, `write_cache.py` into the v2
  cache; published with `--tag v2`, and only these two files changed).
- **Summaries.** Written again in German and English, each statement held to the letter. `summarise.py --build` was NOT used to put
  them into the site data: built from this machine's cache it would have reverted fifty summaries corrected in cloud sessions. The two
  entries were replaced in `site/_data/summaries.yml` and `summaries_de.yml` by hand.
- **Margin notes.** Both letters have a note in the margin (289 page 1, "welche an 80/m rt ..."; page 2, "wenn besonders die ...").
  They stand where the editor's new transcription puts them, and the paragraph step still breaks them line by line, as before.

## Letter 9 (2026-10-15)

The page map called letter 9 "missing/skipped in the archive - no document to scan", and the corpus held
"(skipped)". The scan (0015_b; the left half of scan 0015 is a blank leaf) shows a single leaf in
Triebenfeld's hand, holed in its left middle, its top right corner folded over. The editor supplied a
transcription on 2026-10-15. The record is `intake/scripts/letter_9.py` (text, date, place, writer,
reading record, summaries; its docstring lists every reading that departs from the editor's file) and
`intake/translation/doc9.yml` (the English, written in session); neither script is to be run again.

- **Text.** 18 lines, made from the editor's file and the scan; the scan decided. "[...]" marks text lost
  in the hole or under the fold (17 places). Three marks of doubt: [säh?], [St. K. F. H.?] and
  [vorgerübene?] (the editor's letters, kept; no word is found in them). Beugelin is written Beguelin.
- **Date, place, writer.** About January 1815, Vienna[?], Triebenfeld to the Prince (rulings.yml,
  correspondents.json): the 112/m Rthl and the Transact of 1811 as in letter 265a (8 Jan 1815), Beguelin,
  Barbe and Koschentin as in letters 8 and 13. Estates: Koschentin and the majorat.
- **English and summaries.** Written in session; the summaries are held to the letter in
  `reading.json` and were put into `site/_data/summaries*.yml` by hand, as for 245 and 289.
- **Spot sheet "Letter 9"** (`intake/scripts/spot_9.py`, `review/oe1bu9454/letter_9.csv`, port 4104):
  eleven rows where the text departs from the editor's file or keeps a reading the scan does not confirm.
  The text stands on the first option of each until the editor answers. **Answered the same day**
  (`intake/scripts/spot_answers_9.py`, answers in `intake/letter_9_answers.json`): seven readings
  confirmed; St[aats]. K[anzler]. F[ürst]. H[ardenberg]. confirmed and expanded; [seie?] (the editor:
  "seie", "Possibly"); [Kedl?] and [weiß?] (the editor cannot tell either). Four marks of doubt.
- Adding the 17 lines moved every later line of corpus.txt by 17: line numbers recorded before this in
  `transcription_decisions.csv` for letters 10 and after are out of date, as after letter 254's move.

## Letter 300: new crops (2026-10-15)

The two pages of letter 300 (0537_b, 0538_a) had been cropped badly: page 1 lost its torn lower left and right
edge, page 2 its right edge lower down. The editor cropped both again and supplied a new transcription. The record
is `intake/scripts/recrop_300.py` (images, text, date, reading record; its docstring lists every change) and
`intake/translation/doc300.yml` (the English, revised in session); not to be run again.

- **Images.** The new crops replace the processed images under the same page ids; the old ones are in the
  archive folder's `processed/_superseded/`; `pages/` and the web images are made again.
- **Text.** Made line by line from the corpus text, the editor's file and the new crops; the scan decided. The
  restored edges give the line starts of page 1 from "rufen" down; the scan settles gerüffelt, zurück, die
  Piece, kömt, Peterbourg, gärstig, Ciszewska and voll, as the paid run's reading notes had suspected for most
  of them. Doubtful now: [wüste?], [gegen?]. Marks: 25 before, 18 now (13 of them "[...]" on page 2's torn edge,
  5 on page 1's torn top).
- **Date.** "d 20t Januar", the year torn away, replaces "2[9?] Januar 1816"; the archive's pencil note at the
  foot of page 1, "20. Jan 1816", is added there (as for letter 289) and dates the letter: 20 January 1816
  (`rulings.yml`, dates.read). The summary needed no change.

## Letter 103: General Rüchel (2026-10-19)

On page 4 (0215_a, line 11) Triebenfeld sets the Prince's gift beside others, among them the estates "des Gen.
Ruchels", which were to bear 940 Thaler a year. The transcription had "Ruchts", and the whole-letter reading had
marked it "possibly Rüchel". Claude took him for Lieutenant-General von Rüchel, whose gift the black register lists
(`literature/links.yml`, `register-other-gifts`); the editor agreed ("Possibly a transcription error"), and the
site's scan reads "Ruchels": the "el" had been read as "t". His spelling, with u, is kept in the German; the
English says "General Rüchel". The record is `intake/scripts/ruechel_103.py` (text, page file, decision log, the
name pair of the English, the mark of doubt taken out of `reading.json`); the English text follows by
`reference/english_corrections.yml`, and Rüchel's pattern in `reference/people.yml` now finds "Ruchels".

## Place names: German in the text, Polish (German) on the site (editor 2026-09-28)

The transcriptions show the German name the letters use wherever a place has one - Zagorowo, Kaemen, Peisern, Kalisch, Wittow, Betsche, Breslau - including Germanised spellings of Polish names (Kopoyno, Stalluhn, Lowin, Schartzig, Kulligowo, Swiegaszin). Places with no German form (Trąbczyn, Swięcia, Drzewce) keep their Polish spelling, and pure diacritic fixes of a Polish spelling stand (Głażewo, Stołuń, Wieluń, Przybysław). Frankfurth is the edition's spelling of Frankfurt an der Oder. The Polish names are recorded, not printed in the text: `reference/places.yml` gives each place now in Poland its Polish `display` and a `german:` field, and the site names it "Polish (German)" wherever places are listed - Zagórów (Zagorowo), Kamionna (Kaemen), Wrocław (Breslau), Poznań (Posen), Koszęcin (Koschentin). This replaces the brief "Polish everywhere" ruling of the same day: its 309 changes were reversed, and 14525's estate-spelling pass of 2026-09-15 was reversed for German forms. Bornstädt is the established form of that name; Schulze (Geheimer Finanzrat), Schulz of Strelitz and Wilhelm Daniel Schulz are separate index entries.
- In Polish documents and Polish passages (9454 letter 72e; the Polish extract in 14525 letter 21; the Polish original in 14526 letter 30 and the Polish statements in letter 9) place names stay in Polish as written: Dobr Zagorowa, w Kaliszu, Maiętnosći Zagurowskiey (editor 2026-09-28).

## Document details checked against the old transcription (2026-09-28)

The new transcription arrived with an empty `correspondents.json` and a `rulings.yml` stripped of the earlier rulings, so 214 letters had lost sender and recipient, and 44 dates, 77 places of writing, the Polish/French language tags, the twins and the enclosure notes had fallen back to what the parser could read.
- **Sender / recipient** re-derived from the new text (`derive_correspondents.py`): 308 of 314 as before, plus five letters newly identified (12, 147 Glenck, 175 Hahn, 300, and 296 Grevenitz → Triebenfeld). 215 (to the prince), 238 (from the prince) restored by ruling; 257's signature now reads [?]aumann[?] (formerly Gruemann[?]); 283 Beguelin.
- **Rulings restored** from the earlier `rulings.yml` for the 314 surviving letters (121, 181, 225, 293 no longer exist). Where the new text now reads a dateline differently the researcher's date stands: 72c (8 Mar 1812; 12 Mar is the receipt note), 74c / 74d, 109 (page reads 1805, filed among 1801), 232 (page reads 1811, filed in June 1812), 254 (the 1809 date is enclosure b's receipt).
- **Changed by the new reading, accepted:** 67 dated 1 Jan 1810 (editor ruling), 236 11 July 1812, 238 7 May 1813, 13 read as 21 Feb 1815 (ruling `read`), 290 place Wien (dateline split over two lines).
- **Missing letters (editor 2026-09-28).** Numbers 121, 181, 225 and 293 are not in the Büschel. Each now has a placeholder document in corpus.txt ([DOC n] / (missing)), as in the earlier transcription, so its page says the number is missing from the archive; all four are in `no_date`.
- **Dates, editor 2026-09-28:** 109 reads 1801 (transcription corrected); 72c 8 Mar 1812, 74c 1 Aug 1811, 232 16 Jun 1812 confirmed; 74d is 1 Aug 1811 (the decree's own date); 254 inferred as late November 1814 (filed between 253 and 255, twelve weeks in Vienna; the 1809 date belongs to enclosure 254 b).
- **The opening letters re-dated from context (2026-09-28).** 1a and 4 carry their own datelines (12 Feb 1815, 19 Mar 1815), now read as such instead of supplied / year-only. 3 is undated: February 1815, with or just after letter 2 of 9 Feb (the prince's letters of 19 and 28 Jan just received, five months in Vienna, the same 100 + 70 ducats owed). 8 is undated and was inferred as March 1815: it answers letters of 8, 25 and 27 November, so it is early December 1814, and its first page may be missing. 9 is a skipped number.

- **Correspondents settled from context (2026-09-28).** Of the 98 letters with only a sender or only a recipient, 78 now have both, each ruled in correspondents.json with its reason (signature, salutation, hand and business, dateline). Among them: the "Peter" letters (27, 40, 41, 53) are Triebenfeld's; 1, 223 and 230 are the prince to Triebenfeld; 24 and 265a/b are the prince to other officials, not to Triebenfeld; 36 is a draft to Charlotte von Triebenfeld; 252 is Hardenberg. Left open (no signature or address to go on): 14, 20, 72, 101, 109, 122, 132, 135, 150, 179a, 186, 202, 207, 224, 257, 285, plus the register and missing letters. Do not rerun derive_correspondents.py: it would overwrite these rulings.
- **Doubt marks, second pass (2026-09-28).** 72 more [?] words settled from context, each reason in transcription_decisions.csv (e.g. Pagian → Papier, haf → Haupt, Spiane → Spione, Re[?]tiren → rentiren; historical checks: Melun, Bubna, Hortensia, Zichy). 264 marks remain: names, figures and garbled phrases that need the page.
- **Places identified (2026-09-28).** Guhrwitz = Górzyce; Lassowitz = Lasowice (Groß/Klein, part of the Sławięcice lordship); Lohsen bei Brieg = Łosiów; Mollna = Molna by Koszęcin; Bischdorf = most likely Biskupice by Olesno. Kulm = Kolno (the editor's identification, confirmed by 14525: "dem Marktflecken Kolno oder Kulm"; Kolno borders Kaemen to the north); merged into the kolno entry. Wienietz = Wieniec: the four copies of the church-villages list in 14525 (documents 5, 8, 9, 10) spell the same slot Wienitz, Wienietz, Wieniec and Wieniecz, so the earlier ruling keeping them apart rested on a wrong premise; merged into the wieniec entry, estate lists updated in 9454 and 14525. Still unidentified: Neustadt (which one is not clear), Wilhelmsruh (a manor by Breslau, no Polish name found), Petersdorf (too common a name to place).
- **Dashes (editor 2026-09-28).** A dash used as punctuation is written — . A hyphen stays only inside a compound (Marckt-Flecken, Koltzig-Rohde) and on a word paired with another (Kriegs- und Forst Rath). Changed: 2,932 spaced dashes ( - and – ) to — ; 19 dashes attached at a line end (trage- / Er …, mehr-, Kinder-, Ernst-, bevor-, Buben-, Spiel-, abgemacht-, Zufriedenheit- …) to " —"; 4 attached mid-line (Poellerey-, an-, aus-, Lügen-). Kept as hyphens: 42 between two words (some in garbled passages, e.g. Große-ſahren, viele-Glauben, Franz-strenger); 7 suspended compounds (Privat- und, fort- und); figure ranges (8-14, 2-3, 20-30, 23–25, 3- 4); and 18 line-end hyphens where the word or compound runs on or the reading is unclear (Haupt- / Ersaz, Hypothequen- / Scheine, unge- / schaut, König- / ſtalt, tro- / Dieſen, Ewie- / Durchlaucht …). ¬ marks untouched. Check: the text is identical before and after once dashes and spaces are ignored; dates, places and correspondents unchanged.
- **Whole-letter reading (2026-09-29).** Every letter was read whole by a paid model run (pipeline/review/read_letters.py, Opus 5.5, Batch API), with the letters before and after it in date order as context. The model proposed 250 corrections, each with a witness. Applied: 180 (3 in the pilot, confirmed by the editor on the scan; 177 after the machine filter and a read of each line). The accepted kinds: a misread letter giving an impossible form (bei → bin, iſs → iſt, Baum → kaum, um → und), non-words (Uebergengang → Ueberzeugung, Podepro → Podagra), fixed formulas (Ewr for Erer/Eier/Eine/Ewo before Durchlaucht, empfehle ich mich), a copy's witness (72d/72e, 118b/118c, 302/48), and names turned into other words (Lohimelkenig → Schimmelpfennig, Habe/Stahn → Hahn) or into the edition's settled forms (Schulenburg, Rybbeck, Talleyrand, Gneisenau, Lanskoy …). Not applied (logged in review/oe1bu9454/unresolved.md): anything that may be the writer's own grammar (case endings, dropped endings), doubled letters, one-letter name variants without an edition form (Kiełszewski kept by the editor; Weigelt 12x and van der Lahr 20x are his forms), and readings from sense. The doubt-mark count did not change.
- **German summaries (2026-09-29).** All 313 letters have a German summary (units/oe1bu9454/summaries_de.yml, published to site/_data/summaries_de.yml). Written from the German by read_letters.py, each statement citing its letter lines; then a second, separate call checked every statement against the letter and could only cut or weaken (132 summaries changed: hearsay stated as fact, a figure on the wrong item, a plan as a deed, a garbled word read). Figures in the summaries were checked against the letters, including those written out in words. 63 summaries over 80 words were cut by deletion only. The editor does not read German, so accuracy rests on the claim check and my read, not on a spot sheet. Total API cost for the reading, the corrections and the summaries: about $30. The English summaries were translated from these after the English translation was published (300 on 2026-10-01, the last 13 on 2026-10-02).
- **Sideways text (2026-09-30).** The editor transcribed 17 passages written sideways on the page, which the first transcription missed (source and page crops in intake/sideways/). 67 lines added to letters 3, 6, 38, 41, 49, 54, 79, 109, 136, 164 (two passages), 168, 169, 179, 210, 213 and 282. Each stays on the page it is written on (editor's ruling): after the page's last line, or, where the page ends mid-sentence (letter 3 and 164, page 1), at the last paragraph end on that page. `units/oe1bu9454/sideways.yml` records each passage by its first line; the site sets these lines apart under "Written sideways on the page" / "Quer auf die Seite geschrieben", the reading view gives them their own paragraph, and the text exports list their lines. The new lines had the same passes as the rest: dashes to —; 11 fixes at the witness bar (legte → lezte, Husten → Hufen, dende → denke, Anon → Canon, Chatoulle[?] → Chatoulle, B.s → B[arbe]s; names Sacken, Meierowitz ×2, Humboldt, Swięcier); 3 more ruled by the editor on the scan (Schnee → Schein, Lust spielig → Kost spielig, kleinen[?] → Klemme); about 25 words with no reading at the bar left as written and logged in unresolved.md. Centen and Schien are his own forms (Centen 3x, Schien Eysen 4x). reading.json line numbers shifted in 3, 109, 136 and 164. Letters 79, 164, 168, 210 and 213 were read again and checked (read_letters.py, $0.97): their reading.json entries and summaries replaced; only 168's summary gains the new text (the Swięcia contract), the others treat it as a minor postscript. Three summaries were cut to 80 words by deletion only.
- **Letter 247 re-dated (editor, 2026-09-30).** 28 October 1814, as its dateline reads ("Wien den 28ten Octob. 1814.", lines 50-51). It had been dated August 1799 because the parser took the year from the enclosed statement (line 73, "Verg. von 1799"). Ruled under `dates: read`; found through Prinz Wilhelm's mention of the Hungarian excursion of the Vienna congress.

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

The documents are in German, except one letter in French and one in Polish. The file keeps the archive's numbering, which is not chronological: numbers 1 to 74 hold letters of 1806 to 1815 in no order, and numbers 75 to 301 run from 1798. Several numbers hold a letter with its enclosures, which are recorded as separate documents under the same number with a letter added. Four numbers are absent from the file. Three documents are present in two copies. The register of creditors is shown as a table. 

Triebenfeld wrote in haste and often when ill. Thirteen letters are transcribed imperfectly and are marked as such; uncertain readings are marked in the text. Many letters are undated or dated only by day and month, and the date given is then the editor's, with its basis stated on the page of the document.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive supplied 549 images, each showing one or two sides of a letter. They were cropped to single pages, and a folded sheet photographed open was cut at the fold. The holding has 870 pages. Each page was matched to its place in the transcription, and the matches were checked by hand.

### Transcription

The text was transcribed from German cursive handwriting by an AI system. The present transcription is a second machine reading, made in September 2026, in which the editor corrected names and layout by hand. Its typical errors are a single misread letter and, more seriously, a real word substituted for the right one without any mark of doubt. The editor later transcribed seventeen passages written sideways in the margins, which the machine had missed; these are shown on their page under a label.

### Division into documents and dating

The documents keep the archive's numbers. Where one number holds a letter with enclosures, each enclosure is a document of its own under the same number with a letter added. Four numbers are missing from the file and are shown as missing. Senders, recipients and places were taken from signatures, salutations and datelines; where a letter gives none, they were settled from its content, and the reason is recorded. Dates not written on a letter were supplied by the editor or inferred from neighbouring letters, and the page of each document states which.

### Corrections

An AI model (Claude) proposed corrections to the transcription in several passes. The rule, set with the editor, was that a word is changed only where an independent witness supports the change and the new word is close in its letters to the old one. Accepted witnesses were a second copy of the same letter, the same word written correctly elsewhere in the letter, a word or name attested many times in the file, and fixed formulas of address and closing. Names, figures, abbreviations and passages in French, Polish or Latin were not changed on the model's judgement. A word that is plainly wrong but has no such witness was left as transcribed and listed.

The editor checked samples of each batch against the scans. In five spot checks, between 18 of 19 and 24 of 24 sampled changes were confirmed. Each miss led to a stricter rule: for example, a broken word is no longer completed from a common phrase. Recurring misreadings were corrected throughout once the editor had ruled on them. The editor also read many doubtful names, abbreviations and line endings on the scans.

Personal names and titles were brought to one spelling in the text on the editor's ruling. Place names stand in the German form the letters use; the lists and the English translation give the Polish name. Abbreviated titles and initials are filled out in square brackets where the context settles them.

A trial in which the model read two letters afresh from the scans was judged less accurate than the existing transcription and was not continued. Thirteen letters remain largely uncorrected and are marked as rough.

### Reading and summaries

The model read each letter whole, with the letters before and after it in date order, and recorded what is said and which words it doubts. This reading produced 250 further proposed corrections, of which 180 were applied. German summaries were written from the German text, each statement tied to lines of the letter. A second, separate run of the model then checked every statement against the letter and was allowed only to cut or weaken; it changed 132 summaries. The English summaries are translations of the checked German ones.

### Translation

The model translated each letter with its reading notes in front of it. An automatic check confirms that every figure, every name and every mark of doubt in the German has survived into the English, and that two pairs of words the transcription often confuses are flagged wherever they occur. The register of creditors is translated as a table. A translation can only be as good as the transcription under it.

### Open points

About 260 doubtful readings remain marked in the text, most of them names and figures. A small number of abbreviations and names could not be read by the editor on the scans and stand as transcribed.

## The four words of the sweep, settled (2026-12-02, to-do t946)

The editor read the four places on a spot sheet with crops from the archive's scans
(`review/oe1bu9454/four_words.csv`): letter 39 "nach Königl. reisen" and letter 170 "die Wüsten" stand
as the editor's transcription had them, against the two readers of 2026-11-22 ("Königs:", "Kisten"); letter
303 "Dem p Über" is confirmed; letter 21 reads "an die Geuerſter[?] Fürſt", the editor unsure. The English
follows: "Königl. [as written]", "the [...] go off". `intake/scripts/four_words_2026_12_02.py`.

## The scan check (begun 2026-12-23)

The method is in `docs/SCAN_CHECK_PLAN.md`: two Sonnet readers for every page (one with the transcription,
one without), every difference settled by Claude on the image; the corrections are rows of
`transcription_decisions.csv`. The German summaries are left as they are (the editor: "skip the German").
The letters marked rough go first.

- **Done:** all twelve letters that were marked rough (17, 21, 33, 36, 38, 46, 114, 138, 161, 176, 217,
  296), each corrected, its English made again (`intake/translation/doc<N>.yml`) and its English summary
  checked or rewritten. The rough list in `rulings.yml` is now empty.
- **Letter 36** is dated 1 May 1808, not 13 March: the dateline reads "Öhr. 1t May 1808" and a later pencil
  note on its first page "d. 1. Mai 1808" (`rulings.yml`).
- **Letter 21:** "an Sie theuerster Fürst" replaces "an die Geuerſter[?] Fürſt", which the editor had let
  stand unsure on 2026-12-02 (to-do t946).
- **Doubtful, for the spot sheet:** 17 "lassen halten"; 21 "Kaemener und Brzyzer Güter", "Wäldigewährten";
  33 the word written above "die Hypotheque"; 36 "Justes Eysach", "v. Stettin aus", "Mayndl. Schreiben",
  "Kaufs v. Jeg.", the figure before "Rthlr" on page 1.
- **Changes of substance, second group:** 38: the loan "hundert tausend rth" had been read as "hindert
  laufend", "In Rußland" as "In daß Land", 21,000 as 25,000 once. 46: the King's declaration applies whether
  the creditor is a Jew or a Christian. 161: Amelang sets **no** particular value on his diligence. 176:
  the affairs are to be **left to** Triebenfeld, not left undone. 217: Berlin, not "bei in"; Dąbska petitioned
  the Emperor in Dresden. 296: Aachen, and Philippinchen.
- **Doubtful, for the spot sheet (second group):** 38 "Courant schreiben", "der Banquier oder Lahr", "das
  Weise Geld"; 46 "adtatorten", the last interest figure (50 or 30), "mit der Watten", "ob Sie mal";
  114 "Brieg angefragt", "Schöpse", the place of writing on page 2 and the signature "Frig[?]"; 138
  "fixed" figure and "angesetzten"; 161 "Ledigsche Comtoir", "öffentl." (or "östreich."), "kein besonderen
  Werth"; 176 "erheliche"; 217 "danckbahrlich", "Übersehen"; 296 "Tochter".

**Letters 1 to 5** (2026-12-23): read against the scans and corrected; English and the summary of letter 1
brought into line. Letter 1 had a margin note that had never been transcribed ("August hat die an Cosmar
gegebene Vollmacht schon revocirt"), now added (sideways.yml). Still doubtful: letter 3 "alsiren", letter 4
"Plaue". Letter 1a was read the same day with letters 6 to 13.

## Scan check, letters 14 to 16, 18 to 20 and 22 (2026-12-23)

Read against the pages by two readers and settled. English corrected; the
site is not rebuilt yet. Doubtful readings kept for the spot sheet:

- 14: "die 3 Wesen" (in the note at the foot); "nur in Wien" (or "nun").
- 15: "Nach B. v.," (page 1: the earlier "B[arbe]. u." is not on the page).
- 16: "seine Krallen dann" (or "darin").
- 18: the place names in the list (page 3: "Skokum", "Swiątniki", "Adelow";
  one reader saw "Mokum", "Swiątnik", "Twelow Hauld"); "Collé" (page 1).
- 19: "Anhang" at the head (or "Anfang"); "dem Hawich" (or "Stawick").
- 20: "Gold" bey sich (or "Geld"); "Sommes" (or "Sommer").
- 22: "und bitte dabey viele" (or "litte"); "Badenski" (or "Dadenski",
  "Radenski"); "requirte" (or "risquirte").

## Scan check, letters 23 to 32, 34 and 35 (2026-12-23)

Read against the pages by two readers and settled. Letters 31, 32, 34 and 35
had many wrong readings; their English pages were largely written again. The
site is not rebuilt yet. Names already settled for the edition stay (Honrichs,
Hawich, Glenck, Eysenhardt). Doubtful readings kept for the spot sheet:

- 23: "das Eysen" (or "Ihrige") at circa 4000; "hinter mir her"; "mit der
  etwas Casse" and "die Hagen dem Gratsnau".
- 24: "Dongratuit"; "versteht"; "An Pacht Stücken" (or "Forst"); "An Girard u.
  Haupt" (or "Erard", "Haugt").
- 27: "Kemen", "Trzperin" for the two estates taken (kept as transcribed);
  "Hoyt" (or "Höst", "Hof"); "Alantours".
- 30: "nie sehr schiefe Richtung" (or "mir sehr").
- 31: "Ewr Durchlaucht" with two small words above the line near "komme" on
  page 3, not transcribed; "einige Huf Land Pferde Futter und 400 rt Betrug".
- 32: "Es muß diesemnach"; "jez[...] ohnmöglich" (page edge).
- 34: "Schanck" (twice; perhaps Schenck); "Es sey den jener Freund" and "für die
  Gmacher was" (or "Gnochen").
- 35: the date "25ten Aprill" (the pencil note reads 21 April, and "22 Tage" to
  14 May fits the 22nd better).

## Scan check, letters 37 and 39 to 45, 47 to 50 (2026-12-23)

Read against the pages by two readers and settled. The site is not rebuilt yet.
The summaries of these letters need no change. Kept as before: Michaelis (the
page often writes Michelis or Michalis), Dąbska, Hawich, Glenck. Doubtful
readings kept for the spot sheet:

- 40: the word before "müssen" in the margin note on paying again in six months.
- 41: "des R Kaysers"; "H Stein"; "Graf Palzen" (perhaps "Lötzen"); the sum
  "8 bis 9000 rt" owed by the burgesses (one reader has 900).
- 42: "Broxention"; "der K" who will not let him travel; "der an der Ban[ck?]";
  "General Dercke" (or "Berike").
- 44: "rembourschen".
- 47: "Giese" (or "Riese").
- 48: a small insertion above "an Ewr Durchlaucht" (begins "laut"), not
  transcribed; "Radzinskischen" (or "Radzimińskischen").
- 49: "Ich sehne mich so herzlich sich"; "Berliner" (or "Stettiner") Kosten.
- 50: "3000 rt" as the sum first sent to Triebenfeld: the figure does not fit
  the remainder of 3,000 out of 5,140, and its first digit is unclear.

## Scan check, letters 51 to 60 (2026-12-23)

Read by two Sonnet readers a page and settled against the pages. Letter 57 is dated 27 May 1809 (the page), not
7 May. Doubtful, to be put on the spot sheet:

- 51: "Bethney" or "Bethusy"; "Malz[?]dorff"; "brut"; "Geld" or "Gold".
- 54: "geloose[?]" (the execution).
- 53, page 2: the interlinear "Unschuld[igen]" is not transcribed.
- 55: "Teichulman(n)"; "Gratschreiber" or "Grutschreiber"; "unrecht mäßigen Erben" or "unrechtmäßiger Weise";
  "Harraszowski" or "Karraszowski".
- 56: "Zastrow" or "Partrow".
- 57: "Hoyok"; the struck words before "völlige democratie"; "Schweinern" at the foot.
- 58: "Lissa Zduny[?]".
- 59: "noch wohl an 1[0?] Schock" (13 possible); a pencil note "11. Juli 1809" at the foot of page 1 is not
  transcribed, nor the margin note "vide ..." / "Quitt..." on page 4.
- 60: "Diesen Schreiben"; a pencil note "4. Aug 1809" at the foot of page 1 is not transcribed.

## Scan check, letters 61 to 70 (2026-12-23)

Read by two Sonnet readers a page and settled against their two readings. Doubtful, to be put on the spot sheet:

- 61: the inserted words "in Schweinern" / "nun geschwemmen" on page 2.
- 62: "Curische" or "Lürsche Schuld"; "Massakroff 1156 rt".
- 63: "B" or "ß" on page 2; "Woda" or "Wreda"; "Garczynski" or "Łuszczeski"; "pro Prussen" or "Preußke".
- 64: "Freund F" or "T"; "Lerische" or "Kurische Schuld".
- 65: "Koschäntiner"; "Margraff ... der Prinz Sacken".
- 66: "Steiber" or "Hecker"; "sud Praefect"; "Cosel"; "Cürence"; "Maicholz" or "Macholy".
- 67: "L:" or "K:" before "hier sein werden"; "Liep" or "Lecht Meyer Wolff"; "Gr. Götz" or "Gr Höhz".
- 68: "die Kähmener ab".
- 69: the signature "Bally", "Balle" or "Balke"; "rechtl. Arm" or "recht Arm".
- 70: "Colloma"; "Rochad" or "Rochard" (perhaps Köckritz).
- Pencil dates at the foot of several pages (66, 67, 68, 69, 70) are not transcribed.

## Scan check, letters 71 to 75 (2026-12-23)

Read by two Sonnet readers a page and settled by Claude; the corrections are in
`transcription_decisions.csv`. The English of letters 71 to 75 follows
(`intake/translation/`); the English summaries of 72 (200, not 300, Reichsthaler
for Lieutenant Sommer) and 74b (the man is a name, Rüster, not "the judge").
The German summaries were left as they are (editor, 2026-12-22).

- **Struck text removed from letter 72:** two cancelled passages (pages 2 and 3,
  nine corpus lines). The line numbers in `page_scan_map.csv`,
  `linebreak_decisions.csv` and `paragraph_decisions.csv` were shifted to match.
- **Letter 74b:** the band images first cut for it came from the renamed files in
  the archive's `processed/` folder and showed letter 74c. Cut again from
  `pages/`, and the blind reading made again.
- **Doubtful, for the spot sheet:** 72 p. 3 "Bailig" (the Master of the Horse);
  72a p. 4 "Sondirung"; 72e the closing words "twoy Brat i"; 72f p. 3 "Olleinue"
  and the peasants' village (read "Wrąbziner"); 72f p. 4 "c Sache", "herinaden";
  74b "Rüster"; 74a p. 1 "Ansehen" (perhaps "Ansuchen"); 74a p. 1 "Schweinern";
  75 p. 3 "Gravenitz" and "um da wird".


## Scan check, letters 76 to 87 (2026-12-23)

Transcription, English and summaries 077 and 078 corrected. Readings still doubtful, for a spot sheet:

- 77 p. 1: the form of "Glenck" and the inserted "Hr".
- 78: "Grottkowskyschen"; "hochseel[igen] Kö. Majestät".
- 79 p. 1: "dHn"; p. 4: "am Rücken[?]".
- 81: the initial of "Eysenhardt".
- 82: "unter laßen".
- 83 p. 1: "Südpreußisch[en]".
- 84: "unumschränkt" (one reader "uneingeschränkt"); "Maj[estät] ... H. v. Voss" (line 6777 as it was).

## Scan check, letters 88 to 99 (2026-12-23)

Transcription, English and summaries 088 and 099 corrected. Readings still doubtful, for a spot sheet:

- 89 p. 3: "Eichen" or "Püsche" in "meine Schwinersche Püsche" (p. 8).
- 90: "Bösewichter" (one reader "Rösenkaster").
- 93 p. 3: "den Biedern dH" (line 7427), "die Sachen ... andere".
- 95 p. 1: "Quest" (or "Quit"); p. 2: "wan man" (line 7493), "indes mündlich"; p. 3: "verweiden".
- 96 p. 1: "d Obrist", written over "Er" (line 7537).
- 96 p. 3: the first letters of the note at the lower left run off the page image.
- 99 p. 3: "allen" or "allein gegeben"; "um 13 für falsch" (perhaps "ein B").

## Scan check, letters 100 to 111 (2026-12-23)

Transcription, English and summaries corrected. Readings still doubtful, for a spot sheet:

- 101 p. 3: the abbreviation before "Voss" (line 7903).
- 102 p. 1: "Patri" (line 8020); p. 2: "Glenck" (one reader "Plenik"); p. 3: "in 5 Wochen" (or 3); "Kur:".
- 103: "Brzyzer" (one reader "Krzyzer", lines 8104 and 8110); "g[?]" after "solte" (line 8164).
- 104 p. 2: "Bider" (perhaps "Bieder"); p. 3: "Räthl" (line 8257).
- 106 p. 3: the "P" with a raised letter (lines 8363 and 8368).
- 107 p. 1: the capital after "Fürstin" (line 8394); p. 2: "Cosmal", "Heyn".
- 108: "Schuz" (line 8468).
- 109: "Gad-Nahmens" (line 8538); "1801" or "1800" in the date (line 8529); the second date beside it.

## Scan check, letters 112 to 131 (2026-12-23)

Transcription, English and summaries corrected. The date of letter 117 is 9 February 1804, not the 29th as transcribed.
Readings still doubtful, for a spot sheet: letter 112 "den Pölgen"; letter 113 "Gad" (who lays hold of the writer);
letter 116 the name read "Dombrowska[Dąbska?]"; letter 119 "Betsche" (or "Petsche") near Strehlen; letter 131 "Mell[itz?]";
letter 114 the place of writing above the date, which is faint and was earlier read "Berlin".
Letter 88 has no year on the page: its date is now an inference (rulings.yml).

## Scan check, letters 132 to 137 (2026-12-23/24)

Transcription and English corrected. Readings still doubtful, for a spot sheet: letter 133 "G." or "K" before
"und die Franckfurther Societaets Verwandte", "versagte" (or "versezte") holländische Forderungen; letter 134
"Charger Stempel", "Leugnich" (or "Lengnich"); letter 135 "mir zu bezahlen[?]" (or "zu behalt"); letter 136
"Trzpczin" read as the writer's form of Trąbczyn; "Solutions Decret"; "Winnica[?]".

## Scan check, letters 139 to 150 (2026-12-24)

Transcription and English corrected. The date of letter 139 ("Posen d 22t July") is supplied in
rulings.yml, the parser not reading "22t". Readings still doubtful, for a spot sheet: letter 139
"sub spec rati" (perhaps "spei"); letter 140 "Pacht Sache" (or "Post Sache"), "sub f", "Melzer"
beside "Metzig"; letter 147 "die H. neue Würgebänder"; letter 148 "zu riesig" (or "kiesig");
letter 150 "bräch[te]".

## Scan check, letters 151 to 162 (2026-12-24)

Transcription and English corrected (161 had been done before). Readings still doubtful, for a spot
sheet: letter 152 "aus Woche" (perhaps "Wucher"), "B. R." before Bernhardi; letter 153 the figure
25000 in the first line (second digit overwritten); letter 156 "Professor Rhode", "Liep Meyer";
letter 158 "Tausendtstäd", "Girard"; letter 160 "Ricard[?]" (transcribed Girard until now; the same
man as letter 158's "Girard" is possible), "dann gewiß" (or "drum"); letter 162 "Lengner[?]",
"Abord".

## Scan check, letters 163 to 175 (2026-12-24)

Transcription and English corrected. Readings still doubtful, for a spot sheet: letter 163 "Massette";
164 "der Zand"; 168 "durch geeiset" (line "den nun habe ich mich ziemlich"); 169 "facienden", "ein
Sümchen[?]" of 130,000; 170 the signature "A. Hahn"; 171 the letter's own date is 24 November 1805,
a later pencil note reads 24 March; 172 "werden kan[?]", "gefahren"/"abfahren"; 173 "erhält in Schenck
Gehalt" (perhaps "er Schenck"), "Ermeßen"; 175 "Haugk[?]". Letter 166's figure reads 31,000 (one
reader 35,000).

## Scan check, letters 177 to 186 (2026-12-24)

Transcription and English corrected. Readings still doubtful, for a spot sheet: letter 177 the list of
new villages (the page has ditto dashes where the text writes the words out; "Stettensfeld",
"Przybielaw"); 179 "Chaluppner", "Radki", "Echaust", the names before "und Kontop", and whether the
margin letters A to E are to be transcribed; 185 "Haehneln"; 186 "Rhein" wine.

## Scan check, letters 187 to 191 (2026-12-24)

Transcription and English corrected. Readings still doubtful, for a spot sheet: letter 187 "Jura
Ca[u?]sa" and whether the mortgages are on "Schweinersche" or "Schwerinersche"; 189 the signature
"A. Hahn" (one reader "Hofer"); 191 the sum "16000" or "18000" in the second page's tableau, "die
Prusimska" 8,000 on page 1, "Melzer nichts gewahrlos[?] hat", the price per Hufe (600 or 800), and
"Schenck" where the page looks like "Schand" / "Schmid" (three places).

## Scan check, letters 192 to 202 (2026-12-24)

Transcription and English corrected. For a spot sheet:

- **202, the date.** The text reads "d 20ten Aug 10", the editor's reading of 2026-12-21. Both
  readers of this check read 30, and letter 201 of 29 August says Weigel is to spend the 30th at
  Schweinern, the visit this letter reports. The ruling stands until the editor answers.
- Doubtful: 192 "Giese" or "Kiese"; 196 "verstochen"; 197 "[H?] Etats Sachen"; 198 p. 2 the name
  "Geh. Rath Sa[?]" and the initial of "Nahmens R[?]", p. 3 "die B gegen sich gereizt",
  "Hinterwärts", "Kontwicz[?]"; 200 "Brufurt"; 201 "Poninskischen", "Sequentz".

## Scan check, letters 203 to 212 (2026-12-24)

Transcription and English corrected. For a spot sheet: 203 "Haien"; 206 p. 1 "Knobelsdorff
tauscht" (one reader "lauscht"; "tauscht" kept), p. 2 "voreiten"; 208 p. 2 the margin note "von
Berlin" (not transcribed); 210 p. 4 "schaffen[?]" (the margin: "schaffen" or "schicken"), p. 2 the
word after "Zinsen mehr an die", p. 4 "Radzinski" (the page may read "Radzimirski"); 212 p. 1 "Po /
datken" (read with the postscript's "Podatken").

## Audit after the scan check of letters 1 to 212 (2026-12-24)

Sonnet readers compared every summary with the corrected English, and searched the rest of the
repository for wording the check changed; Claude checked and applied the findings.

- **Six pages of English had dropped out** (136 pp. 1 and 4, 140 p. 1, 152 p. 2, 160 p. 1, 192
  p. 3), and 159 had kept its old English. The pages were rewritten without their `flagged:` entries,
  and `publish_translations.py` holds back a page on which Anweisung/Abweisung or
  committirt/exmittirt is not flagged. Flags restored.
- **Letter 160:** the check's "Ricard[?]" (for the editor's "Girard") was a doubtful reading, not a
  proved one; put back to "Girard".
- **159:** "die Haugsche Sache" was "the Hanus matter" in the English, now "the Haug matter".
- **Left open:** the German summaries and German pages (the editor: "skip the German"); four
  timeline entries whose cited letters do not fit (1798-04-01, the Jena entry, 1808, 1811-01-01);
  letter 127, whether "The Prince" is Hohenlohe.

## Scan check, letters 213 to 229 (2026-12-24)

Two batches, 213 to 221 and 222 to 229 (217 was done before; 225 has no text). Two readers a page,
Claude settled each difference on the image; 570 places of the transcription corrected, with the
English, and the English summaries of 221 and 223. The German summaries and pages are not touched.

What changed in substance: 214, Hecker gave notice on the 28th, not the 25th, of November; the beer
and brandy rights bring some 6,000 Rthl a year, not "at most". 215, "nicht" restored in "zu
beseitigen nicht vermogte"; the Oppenheimer sum is more than 20,000 Rthl less, not "again". 216, no
warranty can ever be given ("nie Eviction"). 220, 350,000 Rthl, not 35,000. 221, 12,000 Rthl, not
18,000; 600,000 on Koschentin, not 60,000; a line of the postscript that was missing. 223, the
suitor is the Erbprinz of Hohenlohe-Kirchberg; the visitor to Bally is Lieutenant Sommer. 226, no
lawsuit is concluded or won ("kein Prozeß").

For a spot sheet:

- 213: "gelösen"; p. 2 "Can:" and "Kühn"; p. 3 "Geist Privilegium" (perhaps "Geistl[iches]"),
  "Berda" or "Berwa", "Nassalski" or "Nossalski" (the page looks like "Nachalski"); p. 4 "Amort:
  Platz Beweise"; the column of figures in the margin of pp. 2 and 3 is not transcribed.
- 214: "Lehr[?]" or "Behr"; "Blocksdorf"; "Garczynski" or "Tarczynski".
- 215: "casuliren" (probably "cajoliren"); "Wittow" (the page looks like "Wyssdow"); "Hure"; the
  insertion "Kwi[lecki] und Kieł[czewski]"; p. 5 "jahrl[?]" above the line; p. 8 the blotted "Sr[?]"
  and "Gehe[?]".
- 216: "Schmid" or "Schend".
- 218: "Heuthausen"; "Gumperts" or "Kumperts"; "Künsel" or "Küchel"; 9700 or 9500 rt; "spenden".
- 220: "Reichenbach[?]"; "hierin[?]".
- 221: "Heyner" or "Steyner"; "Sandretzki"; "Pilaer" or "Bielauer", with "Bielau[?]" on p. 2 (the same
  estates under both names?).
- 222: "heer".
- 223: "um damit mir"; "der nur[?] 1 Jahr"; "Gollawice" or "Gollawiec" (224 writes "Goła wies");
  "Lahrschen"; "Selze" (Szelce in the English, as the General's estate; 224 also writes "Seliz").
- 224: p. 3 the word after "Schimmelpfennig" ("Cathen[?]") and the one after "und d".
- 226: "Prascher[?] Lincksum"; "zu rittern".
- 227: "[P?]ukarsky"; "beste" above the line.
- "Ribbeck" is written so in 213 now; other letters keep "Rybbeck" (corpus lines 5807, 9245, 13555,
  13653, 13815, 13927, 17021), not compared for the name.

## Scan check, letters 230 to 253 (2026-12-25)

Two batches, 230 to 239 and 240 to 253. Two readers a page, Claude settled each difference on the
image; 496 places of the transcription corrected and one missing margin note added, with the English,
and the English summaries of 239 and 244. The German summaries and pages are not touched.

What changed in substance: 230, Lieutenant Sommer was wounded ("blessirt"), not pale. 232, Szymanowski
is the greatest enemy, not friend; "the yearly 4,000 Rthl.", not "at most"; the unread "Herrlichen
Casse" is the Invalids' Fund. 233, the four lines in the margin of the last page were missing; the arrears
run from 1808, not 1805; the plan works without altering the substance of the estates. 235 is dated 8
July 1812, not 18. 236, nobody to whom the Prince owes money will be paid (not: who owes him). 241,
the Silesian Landwehr is 55,000 men, not Reichsthaler. 242, the postscript on the princes who are to
be mediatised is partly recovered. 246, the delay is nasty ("garstige"), not favourable; the Emperor
heard the deputies of the estates (not: led them). 247, 35,000 Rthl are for the sum lent ("für die
geliehenen"), not for fees; 18,000 Rthl at the end, not 180,000.

For a spot sheet:

- 230: "sämtlichen" or "sämtlicher"; p. 3, end, "mit der" or "mich der".
- 231: the day (9 or 29 January); "Ihrem Fürsten" or "Herrn Fürsten".
- 232: "nun[?] cabalirt"; "Feind" or "freund"; "kann[?]" and "Schläfen" (perhaps Schliefen), p. 3;
  "Golynski[?]"; "Quest Summa"; "zurük[?]"; "Detern[?] mit"; "Kontopper"; "Adelow".
- 233: "kriechenden"; "sonsten"; "genehm". 234: "schöffen[?]"; "ebenmäßiges[?]".
- 235: 200000 (one reader has 20000). 236: the day (11 or 15 July). 237: "Kaemen". 238: "von Grosen".
- 239: "Ob[?] Valentini" (perhaps "Obst.", Colonel). 240: "Schweinern". 241: "zu bringen".
- 242: "Nachricht[?]", written over another word; "Kaemener"; the struck word in the postscript.
- 243: "Bob[?]chi[lz/tz?]", the money exchanged; "Vieh Acker" (taken as "Fiaker", a hackney carriage).
- 244: "Im Parck"; "mit Neid erfüllt"; "fordert, mit".
- 245: both readers and Claude see "darin nach" where the editor ruled "dringen[?]" (the ruling
  stands); "aus der ... Casse" is perhaps struck out.
- 246: "E. W. Befehl". 247: "Rußischen[?] Seite"; "[...]oschizer[?]".
- 249: "Göschel" (or "Göschek", "Löschek"); "Wessling". 250: "zu der Brief von". 251: "Wege Rechtens".

## Scan check, letters 254 to 266 (2026-12-25)

One batch, thirteen numbers (265 is two documents, 265a and 265b), 31 pages. Two readers a page, Claude settled each
difference on the image; 369 corrections and one missing margin note (266, "nach Courier Gelegenheit"),
with the English, and the English summary of 257. The German summaries are not touched.

What changed in substance: 254, Cosmar is to be thrown out ("werfen Sie Cosmarn"). 257, the signature is
Staegemann's, and the petition he answers is very probably Triebenfeld's, which letter 258 names: sender and addressee entered.
259, "speak without any concealment", and Beyme's letter (not: breach) is the proof. 260, the sums stand
in favour of the old Princess (not: Prince), who forged the papers with Cosmar in Berlin; the Prince
himself undertook to pay the Courland sum; the son is to be left his possessions in the Empire;
Triebenfeld can never (not: now) profit there. 261, the Prince's letter was of 23 November, not 25; the
Minister of Justice will spit fire. 264, the price asked for Koszęcin is 1,100,000 Rthl. (unread before);
Barbe would be dismissed for having listened to the bribe (not: proposed it); the Count's estates are Swiss.
The page writes "Portalis", which letter 266 corrects to Pourtalès; the English has Pourtalès throughout.
265a, the advance is 112/m Rthl. and not 11,213; the clause on the administration of the entailed estates
belongs after "accordirt wird", where the writer's sign puts it. 265b, the writer struck out "Trąpcziner und Kaemener" and wrote the two
names the other way round below. 266, it is the Russian side that leaves the first treaty; the estates would come under
Russian sovereignty; the King seems displeased (not: pleased); the last line is on "F. Mettern:", very
probably Prince Metternich, said to be about to be dismissed (it had been read as a mother).

Later pencil notes on these pages ("NB", "so??", dates at the foot) are an archivist's or reader's and are not
transcribed.

The place and date of 264 (Sławięcice, January 1815) are those of the promise Triebenfeld drafted for the Prince to
sign; the letter around it is not dated, and he was writing from Vienna that winter. The record keeps
Sławięcice until that is ruled.

For a spot sheet:

- 254: "auch[?]"; "den vorher schnelle[?]"; "Miedzieriz[?]". 257: the sum "[5?]00/m" (first digit 3 or 5)
  and the word before "von der Mitverpflichtung". 258: the cut-off word "[...]begranzte" (the leaf's edge is
  gone in the original scan too).
- 259: "u den Sieg", above the line; "Beyms"; "Göschel" (first letter). 260: "boren" (or "boxen"); "Sanct:".
- 262: "Pr. Artois". 263: "Geheime Raths Göschel". 264: "Cieschower[?]"; "dennoch" (one reader has "demnach").
- 265a: the stained sum and the word after it (112/m is plain twice below). 265b: "Kaedmener[?]"; "Miedzrecz[?]";
  the day, 15 or 11 January.
- 266: "Ostroszew" (first letters written over); "Rußl.[?] Ritter"; "Auch" before "ſieht er" (perhaps struck out);
  "F. Mettern:".

## Scan check, letters 267 to 279 (2026-12-25)

One batch, fourteen documents (269a among them), 34 pages. Two readers a page, Claude settled each
difference on the image; 372 corrections, with the English, and the English summaries of 271, 274 and 275.
The German summaries are not touched.

What changed in substance: 268, Prince August would receive the 100,000 Rthl. for Württemberg (it had been
read as Wartenberg). 269, the Russian Emperor leaves on 17 February, and the Prince has not yet allowed
Triebenfeld to turn to the Russian authorities. 269a, the Prince alone undertook to pay off the claim of the
Courland heirs (not: contest it), and the 54,000 Rthl. lie idle. 270, Wellington looks askance at Russia;
the King of Prussia will hear nothing of Wellington's plea for the King of Saxony; the lady between Metternich
and Talleyrand is Metternich's chosen one and Talleyrand's niece. 271, the Polish border is now settled for
certain (not: only now); the English are "water dogs"; Triebenfeld waits to hear whether he should petition
(not: come) about the Polish estates. 272, Hahn will name the Prince a fund for the buildings. 273, the
Prince's letter hurt Triebenfeld (not: treated him truly); he will not be taken for a swindler or a
blockhead, and it is the Courland heirs with whom he made no secret terms. 274, the King of Württemberg
lays down that the taxes will not be lowered; the Grand Duke of Hesse has been told forcefully to keep
quiet and is as quiet as a mouse. 276, Triebenfeld is crushed (not: admonished) by the news from Brzeg; the
princesses are still in Vienna. 277, five other letters came with the Prince's (not: five servants); he could die of grief;
Prince August acts from malice and nasty avarice (not: favourable times); Murat is arming; Napoleon has a great
following. 278, Eberhard needs passports to travel abroad (not: into Courland). 279, no answer has come from
Pourtalès; the Russian Emperor is soft-hearted; Napoleon is outlawed (not: despised); Triebenfeld lies ill with a
fever (not: at Eichen, which was no place).

272 page 4: the last word, "ist.", stands on a line of its own on the page; the transcription keeps it at
the end of the line before.

For a spot sheet:

- 268: "Ex[?] v Kirch: Ex."; "18000" (first digit written over); "der sterb[liche]". 269: "Beugelin" (elsewhere
  Beguelin). 269a: "sub G:" (or 5). 270: "Seite" (Lorraine); "Fullenbaum" (or Tüllenbaum); "ihm selbst". 271: "ohne ihm".
- 272: "Reiße Geldes p". 273: "schicken wollen"; "den Hypothequen Bücher" (or "um"); "54500" (or 34500); "Heuthausen"
  (the second letter could be o); "vermaladirtes".
- 274: "darauf nicht die Rede"; "bedeut[et] worden"; "u der Fürst Kanzler". 275: "Kulm und Kaemen".
- 276: the insertion "von fütt[?] und en[...]", partly lost in a hole; "Ruße fort".
- 277: "ſizt, und bey Hofe"; "d[ie]ser Unterstützung"; "Europeis"; "Märte"; "Masse[na]" (the edge of the leaf); "Molis".
- 279: "eingewebt"; "Grenoble und" (inserted above the line).

## Scan check, letters 280 to 289 (2026-12-25)

One batch, ten documents, 26 pages. Two readers a page, Claude settled each difference on the image; 394
corrections, with the English and the English summary of 282. The German summaries were read against the corrected
text and needed no change.

What changed in substance: 280, the outlaw Napoleon (not: the respected one) hastens to Paris; the great ones amuse
themselves. 281, without a settlement Triebenfeld goes round the matter "like the cat round the hot porridge"; the
Prince would come out of his debts and have enough to live on; it is settled (not: not settled) that he gets other
estates if Trąbczyn is lost. 282, the Chancellor was told that the women would settle for 162,000 Rthl.; the
Prince will be 300,000 the poorer one day if they do not; the drummer and Wawrzyn are to have a passport and travelling
money; Glenck will procure 200,000 Rthl. 284, the Prince will never get Trąbczyn, Kamionna and Kolno back; the interest
on the Broniewski money runs for 11 years from 1804/5 (not 15); Marshal Ney (not "Rey") has gone over to Napoleon; the
King of Württemberg threatens Heinrich and Louis (not "Loar"). 285, the total with Kamionna is 461,714 Rthl. (not
467,114), and the 4,164 Rthl. are to be reimbursed to the Prince (no "Z[?]erobowski"). 286, the
estates had fallen to the Treasury; interest is on 61,000 Rthl. (not 65,000); Meyer Bernhard lent the money; the Prince had
12,100 Rthl. a year from Trąbczyn; Napoleon will be in closer touch with Murat. 287, the letter of the upright Hahn
is meant (not "the two Hahns"); the citizens of Vienna stopped the Emperor and the Viceroy; the King of Württemberg showed
energy ("Caropin" was no name); more than 80,000 Prussians (not 8,000) already stand on the Rhine; Bavaria sends 40,000;
the Polish affairs stick fast (not "Rohr"). 288, Otto's valuation includes Szetlewek, and the debts to be deducted are
76,000 Rthl. (not 760,000); Blomberg's estimate was made with the councillor of war Zur Hollen and is to be the standard;
else the estates are taken from "the Donna", by whom Triebenfeld must mean Prusimski's daughter.

The page writes Trapczin or Trzpeziner, Prusiemski, Lignowski, Pourtalles and Staegemann; the transcription
keeps the forms it uses throughout. In 285 "Culmschen" and "Culmische Güter" look on the page rather like "Cutmischen"; letter
284 calls the estates pledged to Meyer Bernhard "Cujawisch".

For a spot sheet:

- 281: "nur jedem"; "den Einste König von Italien". 282: "die Rader"; "13 Millionen" (12?); "Oppurg"; "was ich schon"
  (the word before "im Geiste" is inked over).
- 284: "Genoreugen Herrn"; "arg in Gerinde"; "Ihr gehorsamster"; "Siéye" (Triebenfeld's Minister of the Interior; perhaps
  Sieyès); "die Paten".
- 285: "Haupt Staats Casse"; "Culmschen", "Culmische".
- 286: "dem Cosmar gelosen"; the words above the line "erstattet vorstehende 98/m"; "reine und osten".
- 287: "kommende Bitten"; "auf der Bahn"; "f H und M H" (not expanded); "130000" for Italy (120000?). 288: "internen
  Versprechungen"; the name read Trąbczyn (last line of page 1).
- 289: "nur die Summa"; "Chursch. Erben".

Names: entries for Marshal Ney (284, 286) and the servant Wawrzyn (281, 282). "Der Sohn des Eugens" (284) was indexed
as Eugène de Beauharnais; the letter means the King of Württemberg's brother, and the hit is taken out. Newly read names in one
letter only: Louis and Heinrich of Württemberg (284).

## Scan check, letters 290 to 303 (2026-12-25)

The last batch of the holding: twelve documents, 36 pages (293 has no text, 296 was checked before). Two readers a page,
Claude settled each difference on the image; 327 corrections, with the English, the summaries of 291, 294 and 298 in both
languages and the biography of Philippsborn.

What changed in substance: 290, the Prince's sons will never take after him. 291, the sum in dispute is 300,000 Rthl. (not
30,000); God made Prince August a scourge (not a hostage) to his father; the mediatised princes are laid in pickle;
Woronzow (not "Worowzow"). 292, Stägemann warns against poking into the wasps' nest; Prince August "is master" and
appointed Cosmar his general agent; the Landgrave of Hesse's claim is 300,000 gulden, and Philippsborn moved that the King
must protect his own subjects sooner than foreigners; Prince August (not "Ernst August") thanked Hardenberg. 294, the Duchess
of Sagan claims 300,000 Rthl. (not 30,000), and goes to Baden for the baths. 295, the answer to Schenck came from "Zerboni di
Sposeti"; Stein's informant is the postal director Espagne. 297, Triebenfeld had still heard in Schlawenschitz of his
daughter's confinement; the forest was ruined (not "revenirt") by Echaust and associates to the amount of 170,000 Rthl.; Schenck does
not know (not: knows quite well) how the information is to be got; the matter is one of finance rather than law; the monies for
Kolno and Kamionna came from the bank; the petition went to the government director Collomb. 298, only Russian and
Polish money is valid at Kalisz; the game is to come from Sausenberg (not "Sansenberg"). 299, 62,000 Rthl. remain to
Triebenfeld from his affairs in Poland; the townspeople and peasants claim to be injured beyond the half. 301, "the worthy
Lombardini" (not "the other"). 302, Hawich is a Ducal Warsaw notary public; Schenck is from Neusalz (not "Neusatz"; the
same sentence stands at corpus line 3713 with "Neusalz"), so the place Neusatz is taken out of the register.
303, some forty names, among them Plass, Kober, Traube, Pilitzer, Brassert, Dziuba, Tauk, Richthoff and Rawitscher; Diet and Binek are
tailors, Friedrich a glazier, Elsner an upholsterer.

**The register of debts (303) added up.** The clerk's running totals at the feet of the pages are not transcribed
(75,560; 386,760; 542,811; 743,632; 967,782; 1,044,910; 1,377,059; 1,404,008; the last is the Summa of 1,414,377 Rthl. 7 g
11 d). They decide two figures that the page leaves in doubt: no. 99 is 10,000 (not 19,000) and no. 107 is 37,000 (not 35,000,
written over). Two differences are left as written: no. 54, Carl von Stoessel, is plainly 191,000, but the clerk counted
109,000, so the Summa is 82,000 Rthl. lower than its entries; and page 0544_a2 adds up to 3 Rthl. more than its total (the figure of
no. 85 is blotted, that of no. 73 retouched). The gold column agrees throughout.

The page writes Trapczin, Schlawenzitz, Miedzericz (297) and similar forms; the transcription keeps the forms it uses throughout. The
"p. p." at the head of 294 was not found on the page and is left.

For a spot sheet:

- 291: "die Hr: / wittert". 294: the initial before "Bisenti". 295: "General Y". 296: "Tochter".
- 297: "Sub[?] praefecten"; "91[?] Fd'or"; "170/m" (the m stands under the figure). 298: "Briefs[?]"; "Brafurt[?]"; "Biester[?]".
- 299: "Dreager[?]"; line 21342, the name read "Posen" is written short. 300: "mit[...]"; "[...]hling" (Frischling).
- 301: "4[?] Schreiben". 303: "Feannert[?]"; "Mr. R. Prubrechtschen" (the initial); no. 129 "Glaßer".

Names: a new entry for the councillor of war Zur Hollen (172 and 288); no. 60 of the register is the commissioner of justice
Meyer (not "Franz. Meyer"). Newly read names in one letter only have no entry: Woronzow (291), Collomb (297), Dreager[?] (299) and the
creditors of 303. The forester Nerlich of 303 is not joined to the chief district administrator Nerlich of 1804 and 1805, nor the
calculator Käufer of 297 to the Amtmann Käufer of 170 and 174: nothing in the letters shows they are the same.

## Names, quotations and German summaries after the scan check (2026-12-25)

Letters 213 to 279 compared with the register, the pages that quote them and the German summaries; the list is in
the changelog. The remarks "The German summaries are not touched" above are overtaken by this.

Newly read names without an entry, each in one letter or doubtful: Blocksdorf and Stolzapfel (214); Reichenbach[?]
(220); Sandretzki and Heyner (221); the Erbprinz of Hohenlohe-Kirchberg (223); [P?]ukarsky and Podsedek (227);
Detern[?] (232); "Wessling" (249, perhaps Wessenberg); the Land Truchsess von Fullenbaum (270); General Molis (277).
Of letters 1 to 212 the names were compared and Prince August found in 6 and 10 and General Bertrand in 4; the
quotations and the figures of the summaries were compared, not every sentence of the German summaries.

## The doubtful readings (2026-12-25)

The sheet `spot_sheets/oe1bu9454_doubts/`. The editor answered 33 rows (applied). The editor then asked Claude
to continue with the rest: two Sonnet readers a row (one sees the word, one a blank) on a crop, Claude's look
where they leave the text; a word neither reader is sure of gets `[?]`. Scripts and reader files in
`scratch/scan_check/doubts/` (not in the repository). Batch 1 (24 rows, letters 4 to 27) done: letter 17
"Cassenhalter" (not "lassen halten"), letter 19 "Anfang" (not "Anhang"), letter 22 "Dadenski[?]" (not
"Badenski"), eight words marked `[?]`, the rest confirmed; its row on "Hof/Hoyt/Höst" (letter 27) matched the
word "Hoffnung" and was re-cropped on its right line; it is settled below. The other fifteen batches were
read on 2026-12-30.
Batch 2 (24 rows, letters 27 to 42), read 2026-12-30: five rows were already done through the name
batches (i030, i034, i043, i044, i048); four were confirmed by both readers and match the text
(i025, i029, i031, i032); fifteen remain as transcribed (the LED reading matches the text, the blind
reader could not resolve them, and the existing doubt marks stand); no reading was changed.
Batch 3 (24 rows, letters 44 to 61), read 2026-12-30: eight rows were already done through the name
batches (i053, i054, i059, i062, i065, i066, i067, i070); six were confirmed by both readers and match
the text (i051, i052, i057, i058, i060, i063); ten remain as transcribed (the LED reading matches the
text, the blind reader's differs or is unread, and the existing doubt marks stand); no reading was
changed.
Batch 4 (24 rows, letters 62 to 72), read 2026-12-30: fourteen rows were already done through the
name batches (i074, i076, i077, i081, i082, i083, i085, i086, i089, i090, i093, i094, i095, i096);
the ten open rows differ between the readers and stay as transcribed (the LED reading matches the
text, the blind reader's differs or is unsure, and existing doubt marks stand); no reading was changed.
Batch 5 (24 rows, letters 72a to 95), read 2026-12-30: eight rows were already done through the name
batches (i099, i100, i105, i106, i108, i109, i112, i116); two were confirmed by both readers and match
the text (i101, i102); fourteen remain as transcribed (the LED reading matches the text, the blind
reader's differs or is unsure, i111 is not on its crop, and existing doubt marks stand); no reading was
changed.
Batches 6 to 9 (96 rows, letters 95 to 210), read 2026-12-30: 40 rows were already done through the
name batches; of the 56 open rows, 16 were confirmed by both readers and match the text (6: i126,
i135; 8: i171–i173, i180, i183–i185; 9: i204, i206–i208, i212, i215, i216) and 40 differ or are
unresolved and stay as transcribed with existing doubt marks; no reading was changed.
Batches 10 to 13 (96 rows, letters 210 to 264), read 2026-12-30: 37 rows were already done through the
name batches; of 59 open rows, 11 were confirmed by both readers and match the text (10: i219,
i222, i223, i234; 11: i253, i254, i261; 12: i267, i268, i272, i273) and 48 differ or are unresolved
and stay as transcribed with existing doubt marks; no reading was changed.
Batches 14 to 16 (68 rows, letters 264 to 303), read 2026-12-30: 23 rows were already done through the
name batches; of 45 open rows, 14 were confirmed by both readers and match the text (14: i315, i321,
i322, i324, i325, i327, i328, i330, i331, i332, i335, i336; 15: i337, i338), one was corrected
(i361: "mit der Sache" for "auf der Bahn", letter 287, English and decision row updated), and 30 differ
or are unresolved and stay as transcribed with existing doubt marks.
Names batch 1 (23 rows, letters 34 to 67): changed "H v Stein" (41), "Lötzen[?]" for "Palzen" (41), "Bethusy"
(51, the registered Graf Bethusy, not "Bethney"), "Wreda[?]" (63), "Liep Meyer Wolff" (67, as in letter 156);
eight more names marked `[?]`. Both readers leaned to "Heiber" in letter 66; kept "Hecker", since this hand's
"ck" looks like "ib" and Hecker is named often. **A trap for later batches:** a reader's letter-shapes are
weighed against the names the letters use elsewhere.
Names batch 2 (24 rows, letters 69 to 134): changed "Köckritz[?]" (70, not "Rochad"), "Dombrowzken" (116,
not "Dombrowska[Dąbska?]"), "Melz:" (131, very probably Melzer, not "Mell[itz?]"), "Lengnich" twice (134, not
"Leugnich"); "Bally[?]" and "Olleinue[?]" marked; the rest stand.
Names batch 3 (24 rows, letters 136 to 198): "Tausendtstük[?]" (158, not "Tausendtstäd") and "Eichaust"
(180, as in letters 189 and 297; the English keeps the standard "Echaust"); "Girard[?]", "Przybielaw[?]",
"Stettensfeld[?]" and "Giese[?]" marked; the rest stand.
Names batch 4 (24 rows, letters 200 to 227): "Lincks um" (226: "links um", about-turn, was read as a name
"Lincksum"; the English already had it right) and "Pukarsky" (227, the first letter now read); nine names marked
`[?]` (Brufurt, Poninskischen, Haien, Radzinski, Wittow, Schmid, Gumperts, Künsel, Gollawice); the rest stand.
Names batch 5 (24 rows, letters 232 to 277): no reading changed; "Schläfen[?]" (232), "Ostroszew[?]" (266,
the first letters written over) and "Fullenbaum[?]" (270) marked; the rest stand.
Names batch 6 (16 rows, letters 279 to 303), the last of the names: "J Bisenti" (294), "Sub praefecten"
(297, the sub-prefect, no doubt left), "Jeannert" (303, not "Feannert"); "Konin[?]" (299, not "Posen": Claude's
reading of a short word on the scan, which both readers took for "Bonn"); "General Y[?]", "Draeger[?]",
"Prubrechtschen[?]" and "Glaßer[?]" marked; the rest stand. All 136 doubtful names have now been read.
The name row of letter 27 ("Hof/Hoyt/Höst", n001), whose first crop caught "Hoffnung", was re-cropped on the
right line (1846, page 0048_a1) and read again on 2026-12-30: both readers read "Hof" (the court), and the
German was corrected from "Höst" to "Hof" (English "Through our Hoyt" -> "Through our court", a
transcription-decision row, rebuilt dataset/site); the key is in `settled.txt`.

**Catchword of letter 214 (2026-12-29).** The word `nur` at the foot of page 2 of letter 214 is a
catchword, now in `catchwords.yml` (line 15259); the reading text drops it and the English says
"only" once (page 2 ends "he could demand", page 3 opens "his salary for only 8 months").
