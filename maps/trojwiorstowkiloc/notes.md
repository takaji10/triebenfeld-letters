# Trójwiorstówki (LoC) (`trojwiorstowkiloc`)

Added 2026-12-15 at the editor's word, **not yet published** (`in_project: false`).

The Library of Congress's copy of the sheet **Râd XVII List D** of the Russian General
Staff's *Военно-топографическая карта Европейской России*, 1:126 000, lettered in
Russian: the same sheet as `trojwiorstowki1880` (the k.u.k. reprint, German lettering,
Mapster), a different print. LoC: G7010 s126 .R8, LCCN 2017588176, set "Russia 1:126 000;
Sheets 1001-1500", image 406, file `…-003-cs001342.jpg`. The west half of the sheet is
blank (the sheet ends at the Prussian border); the edition's ground is in the east half.

## Files

On J: in `Maps/Congress Poland (1815-1915)/Topographic map 1-126 000, Rad XVII List D
(Library of Congress)/`: the JPG (7844 x 6045, **the map of record**: its size equals
MapWarper 115671's), the `.kml`, and the key sheet `…-001-cs000007.tif` (7189 x 5648).
The TIF of the sheet itself (8132 x 6345) is a different size from MapWarper's and is
not used.

## State (2026-12-15)

- Tiles in the **second tile repository** (`tiles_repo: triebenfeld-maps-2`, 12 MB),
  published; georeferenced from the editor's 5 MapWarper points, order 1, RMS 117.5 m.
- Labelling page served (port 8780, `review/maps/trojwiorstowkiloc/`). The editor's
  arrangement is that of `mapadrogi1890`: they mark each name with the **Polish standard
  form** in the form field; Claude reads the Russian as written afterwards, from the crops,
  two independent readers each, settled by Claude, every crop opened afresh (CLAUDE.md,
  "NEVER MAKE ANYTHING UP"); `form`, `form_standard`, `form_map_conf`.
- **To do:** the editor's marks; the Russian forms; the printed date in the lower margin
  (not yet read; the catalogue's [1865?-1917?] is all there is, so the register has no
  year and the slug and short form are proposals); the key sheet as a "Texts on the sheet"
  section (`texts.yml`: transcription of the Russian read twice, English and German; the
  editor's word, 2026-12-15) and an abbreviations table from it; what the heading and the
  footer settle for `trojwiorstowki1880`'s open question (which Russian series, its date).
- Not used: the other LoC files in Downloads (`cs001339`-`cs001341`), not asked for.

## The editor's marks and rulings of 2026-12-16

- **Imported** from `labels_trojwiorstowkiloc_20261216-1022.json`: 55 labels (54 gazetteer places and one
  new place), the fit again (the 5 MapWarper points alone, RMS 117.5 m; the 30 marks of places with
  coordinates measured against it, RMS 266 m, none flagged). The forms are the editor's Polish standard
  forms; the Russian as written is still to be read by Claude (the `mapadrogi1890` arrangement).
- **Label 100, "Gaiowy[?]"**: the editor reads Г-а-і-о-в-ы and takes it for a forester's house (no manor
  house there). Claude's first reading "Лаговъ" was withdrawn. No place of that name is in the
  gazetteer, the register or the texts; *gajowy* is the Polish word for a forester (the summons of 1860:
  "dni gajowe", "gajowych"), so the label may be the common noun and not a name. On the German print
  (`trojwiorstowki1880`) the spot reads "J.H." (the editor; Claude saw it as J too), perhaps a misreading of
  F.H. (Forsthaus), or J.H. = Jägerhaus. Not yet made a place.
- **The German print copies the Russian sheet** (the editor's suspicion, shown by Claude): the Russian
  "Ф. Куровъ" is "Kuros" there, the final в read as s and the Ф. dropped.
- **Prefixes** (the sheet's key, read at full resolution: Ф. = Фольварокъ, Колон. = Колонія, Госп. д. =
  Господскій домъ, П. = Пасѣка, Кл. = Кладбище, Р. = рѣка): **Кол. = colony; Хол. = Cholendry = an
  Olęder settlement, not a colony** (the editor); **П. Копчикъ = an apiary** and so "Bn. H." of the German
  print (the editor: Bn. H. is the German rendering of П.); Richter's "Kar." = karczma, a tavern (the editor;
  the map's other Kar. label, Beźsług, is a tavern). **Ус.** (Imielanka, Dziadolina, Białobrzeg Młyn) is
  unread as to meaning: *osada* or *усадьба* fit all three; where the Russian has Ус. the German print has
  "G." (Imielno, Dziadolina). Open.
- **New label types** `colony` and `apiary` (marking tool, import, map pages: Colony / Kolonie, Apiary /
  Bienenstand). **Every label whose form begins Kol./Kolonia/Kolonja/Kolonie/Колон and that showed
  "village" now shows "colony"** (25 labels in six maps: ams1962, mapadrogi1890, richter1843, slupca1957,
  trojwiorstowki1880, trojwiorstowkiloc); Хол./Hol./Chol. labels are untouched. Kopczyk shows "apiary" on this
  map and the 1880 print, "tavern" on Richter 1843 (was "other" with the note "Forester's hut", which stays).
  The gazetteer's entry Kopczyk now reads "Apiary".

## Further rulings of 2026-12-16

- **Label 100 is a Jägerhaus** (the editor: the German print's "J.H." is Jägerhaus). New label type
  `foresters-house`, shown as "Jägerhaus" (English and German); label 100's form is the editor's Cyrillic
  reading Гаіовы, the Latin "Gaiowy[?]" kept as `form_standard`. The place has no name on any map seen
  (this sheet's Гаіовы is the common noun gajowy, forester; Richter 1843 and AMS 1962 show no name there;
  Reymann, Messtischblatt and the others not looked at). **No gazetteer entry yet**: proposed, awaiting the
  editor's yes (see the chat of 2026-12-16): heading "Forester's house southwest of Stanisławów", about
  0.8 km southwest of the folwark (52.1110 N, 17.9707 E, from this sheet's fit).
- **Types split and added**: `manor` (Manor house) separate from `folwark` (the button "Folwark or manor" is
  gone); `settlement` (Settlement, osada) separate from `hamlet`, and the gazetteer's kind "settlement" now
  fills it in. Relabelled: the four "Dwór" labels to manor (ams1962 035 and 105, messtischblatt1940 071,
  slupca1957 012); the five Hol. labels of Reymann 1834 and Perthées 1798 to Olęder settlement; the four
  Richter "Osada" labels (005, 008, 014, 050) and this sheet's three Ус. labels (034 Białobrzeg Młyn, which
  was "mill", 042 Imielanka, 060 Dziadolina) to settlement. **Dziadolina is a settlement** in the gazetteer.
  Left for the editor: pelzucki1901 006 "Тромбчинъ Г" (the Г. may be Господскій, a manor), kept as folwark.
- **"G." on the German print** (G. Jmelno, G. Dziadolina) stands where the Russian has Ус.; probably *Gehöft*
  (a farmstead), the translation of усадьба, as Bn. H. translates П.; "Guta" (the gazetteer's earlier
  guess) does not fit, since the Russian sheet writes Хута for a huta (label 078).

## Hunter's lodge and forester's house, the glossary, the expansions (2026-12-16, the editor)

- **Two types for the one place**: `foresters-house` ("Forester's house", this sheet's Гаіовы, *gajowy*) and
  `hunters-lodge` ("Hunter's lodge", the German print's J.H. = Jägerhaus). Label 100 is the first; **a new label
  `trojwiorstowki1880-134` ("J.H.", point 5471,5736, baseline 5419-5492 at y 5772, height 26) is the second**
  (made by hand from the editor's word, its crop cut by `scratch`-style script with `import_labels.crop_trace`;
  the next import of a saved file for that map must contain it: the editor presses "Start from saved file" on
  the remade 1880 page).
- **The place**: gazetteer entry `stanislawow-foresters-house`, "Forester's house southwest of Stanisławów"
  (the editor: "a fine name"), about 0.8 km southwest of the folwark (52.111 N, 17.9707 E from this sheet's
  fit), no name on any map seen; the text sets the two maps' words side by side.
- **Wrąbczynek-Dwór is a small settlement, not one manor house** (the editor): its three labels (ams1962-105,
  messtischblatt1940-071, slupca1957-012) are back to their old types; only "Dwór Łukom" (ams1962-035) is a
  manor house. **pelzucki1901's "Trąbczyn G" is a subdivision of the Trąbczyn lands (C, D, G...), not a manor**
  (the editor): it stays as it is.
- **Glossary** (`reference/glossary.yml`, 8 new unchecked entries: osada, kolonia, dwor, gajowka, jagerhaus,
  pasieka, karczma, gehoft; `orig:` lists each map variant; the Olęder entry `haulaender` and `vorwerk` gained
  Holendry/Hol./Chol./Хол. and Fol./Ф.). No pattern, so nothing is underlined in the documents. **G. = Gehöft**
  on the German print (the editor's assumption).
- **Place pages link the English terms to the glossary and write each abbreviation out**:
  `[term](/glossary/#id)` in a gazetteer `text_en` (place_pages.py turns it into a relative_url link; the
  gazetteer checker holds the id to the glossary), and `reference/map_abbreviations.yml` gives the bracket
  ("Kol. [Kolonia] Adelów", as the editor's own "Ml. [Młyn]"): applied once to the italic forms in 40
  gazetteer texts and at build to every form a place page lists (`common.expand_abbr` in map_pages.py). Leads
  linked: Olęder settlement, Settlement/Mill/Forestry/Forester's settlement, German colony, Folwark, Tavern,
  Apiary. Not done: the standfirst's kind word at the head of the page, the German pages (the gazetteer text
  is English on both), the entries whose first sentence is another term.

## 2026-12-16, the second saved file (labels_trojwiorstowki1880_20261216-1220.json)

- Imported for `trojwiorstowki1880` (55 labels). The editor's browser still held the page from before the new types, so the file carried the old ones (apiary as other, three Kol. labels as village, their J.H. label as `new_place: Jägerhus`, unknown): **the import used a copy with today's rulings put back** (055 apiary, 108/110/116 colony, 134 hunter's lodge), the editor's own geometry for label 134 kept, and `maps/trojwiorstowki1880/links.yml` ties 134 to `stanislawow-foresters-house`. A saved file made on a page older than a change of types undoes that change: remake the pages and say so before the editor marks on.
- **Ус. is усадьба** (the editor): glossary and the bracket say so.
- **The German print's M.H., H.H., Fr. are the Russian Ф., Госп. д., Кл.** (the same places on both sheets: Przybysław, Kopojno): M.H. = Meierhof (folwark), H.H. = Herrenhaus (manor house; Господскій домъ), Fr. = Friedhof (cemetery; Кладбище); no longer "probable" in the sheet's table. H.H. at Trąbczyn, Kopojno and elsewhere, and the Russian Госп. д., are unlabelled.
- The labelling panel of a saved place label has only Delete label, Cancel and Save changes (Go to, Redo point and Redo trace removed at the editor's word).

## Features (2026-12-16)

The two 1:126 000 sheets carry many unnamed features (Госп. д., Ф., Кл., Евр. кл., Кирп.; on the German print H.H., M.H., Fr., Jsr. Fr., Z.O.); mark them as features of the place they stand by (to-do t993). Beside Jeziorko: Евр. кл. / Jsr. Fr. is a Jewish cemetery, Кирп. / Z.O. a brickworks.

## The third saved file and the Russian forms (2026-12-16, labels_trojwiorstowkiloc_20261216-1511.json)

- **Imported** (78 labels: 23 new, mostly features). The file again carried the old types for the earlier labels
  (colony, settlement, apiary, the forester's house of label 100): the import used a copy with the day's rulings
  put back; `links.yml` ties label 100 to `stanislawow-foresters-house`.
- **The Russian as written** (the `mapadrogi1890` arrangement: `form` the Russian, `form_standard` the editor's
  Latin form, `form_map_conf` the confidence). Read by **two independent Sonnet readers**, blind to the Polish
  forms, from x4 strips with the traced line marked in red (65 of 77 readings identical); Claude opened every
  disagreement and every low-confidence strip afresh and settled it. A letter that neither reading nor the
  second look settled stays `[?]`: 004 (Коноино; the road map has Копойно), 032, 034, 036, 058, 060, 088, 094,
  102, 133. 016 stands in capitals as printed (ЗАГОРОВЪ); 100 is the editor's own reading (Гаіовы: the readers
  read -вка). The strips and both readers' files: the session's scratchpad only (not kept).
- **Label 133, "Къ Свіонтн."** is probably a road-direction label ("to Świątniki"), not a cemetery or a feature:
  its first word is К + ъ-like letter without a full stop, where the six Кл. labels are К + л + stop; it stands
  by the road into Świątniki; the German print has only "Sroiątn." Awaiting the editor's word on retyping it
  (Other, with a note) and taking it off Świątniki's feature list.

- **2026-12-16, the editor settled**: 004 Копойно, 032 Бялобржегъ, 094 Маріантовъ, 102 Р. Чарна Струга, 100 Гаіовы (all `form_map_conf: high`); the road-direction label "Къ Свіонтн." was removed (labels, gazetteer item, crop). Five readings (Białobrzeg Młyn, Adamierz, Smoleniec, Dziadolina, Przybysław) went to the editor on a spot sheet (review/maps/ru-spot-1/, answers downloaded as ru_spot_1_<date>.json); at the sheet's larger size Claude reads Dziadolina as Ус. Дядолина and Przybysław as Ф. Прибыславъ. **A label is named by its place and kind to the editor, never by its number** (the editor cannot see the numbers).

- **The spot sheet answered (ru_spot_1_20261216-1534.json)**: Białobrzeg Młyn Ус. Бялобржег (typed without a final ъ: kept as typed), Adamierz Ф. Адаміържсъ, Smoleniec Смоленецъ, Dziadolina Ус. Дядолина, Przybysław Ф. Прибыславъ; the editor types a Cyrillic letter they cannot reach in Latin (b, e, g, i, zh, ts), read as the Cyrillic letter. No reading of this sheet is now `low`; every Russian form has a confidence and a `form_standard`.

- **The date (2026-12-16)**: the foot of the sheet reads "Вырѣз. слова Некл. Художс. Лауцары. / Исправлено по рекогносц. 1870-72 г.": corrected by reconnaissance in 1870-72. The register's year is 1872; no printing year is read on the sheet. Published the same day.

- **2026-12-18: two labels from the editor's new file.** The folwark label at Myszaków, typed *F.*, is **Ф.** (clear at x10; high). The label typed *K[c/l?]. Sviontn.* is the road-direction label "Къ Свіонтн." the editor had removed on 2026-12-16: their labelling page was older than that ruling and brought it back, so it was removed again (label, gazetteer item, crop).
