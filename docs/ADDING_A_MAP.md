# Adding a map

The procedure for bringing one old map into the edition, worked out on the
first, the Łukom estate plan of 1766 (`lukom1766`, 2026-10-23). The design
and the reasons are in `docs/MAPS_PLAN.md`; this is the checklist. The
editor chooses which maps come in, one at a time.

Two repositories take part: this one (the register, the marks, the scripts,
the site) and **triebenfeld-maps** (`C:\Users\Tersnaus\Downloads\
triebenfeld-maps`, published at https://takaji10.github.io/triebenfeld-maps/),
which holds only the image tiles and the georeference of each map, because
this repository is too large to take them. The scripts find it beside this
one (or where the environment variable `TRIEBENFELD_MAPS` points).

**A second tile repository, `triebenfeld-maps-2`** (the editor's word,
2026-12-15; https://takaji10.github.io/triebenfeld-maps-2/, folder beside this
one or at `TRIEBENFELD_MAPS_2`). The first held 986 MB, near GitHub Pages' 1 GB
(a 21 000 x 16 000 px sheet cut to 92 MB would have broken it), so **every map
added from then on is kept in the second**: its register entry has
`tiles_repo: triebenfeld-maps-2` and a `tiles:` URL at that address. The
scripts take the repository from the entry (`common.maps_repo(key)`,
`common.tile_base(key)`); an entry with no `tiles_repo` is in the first. Check
the second's size (`du -sm`) before a large set, and start a third the same
way near 900 MB. Commit and push whichever repository the map is in.

## What the editor does

1. **Names the map** to Claude: the editor's short form ("Gilly 1802"), and
   the file on J: if it is not plain which. If the map is on MapWarper, the
   `.kml` beside the image names its number; say so if it is not.
2. **Says how it is drawn** if it is unusual: drawn with south at the top
   (Łukom 1766), a sketch not to scale, a sheet of a larger map. **Says
   which image is the map of record** when a unit holds more than one
   (Pełzucki 1896: the five sheets and the editor's mosaic of them; the
   mosaic was named, and it is the original in the register).
3. **Marks it** on the labelling page Claude opens (below): for each name,
   click the place's symbol, trace the baseline of the lettering (the line the letters stand on) in
   reading order, press the
   key for what the map shows. A name on two lines: trace the first line,
   then click the start of the second and go on (or press L before clicking
   the second line's start). **Save** gives a file
   (`labels_<map>_<date>.json`) in the Downloads folder; tell Claude its name.
   Work is kept in the browser between sittings, and a saved file can be
   loaded again to go on. **Where the map's texts carry the
   adjoining-lands list, the page also has the boundary walk**: mark the
   stamped letters of the list, then walk its stretches — each traced
   from its first letter to its last, or skipped (<kbd>S</kbd>; a stretch
   drawn in a sub-map is skipped, recorded as skipped with its
   description).
4. **Rules** on what Claude asks afterwards: a form typed differently from
   the gazetteer's, a new place, a control point that does not fit.

## What Claude does

`<map>` is the map's key in `reference/maps.yml` (`lukom1766`).

1. **The register.** Fill the map's entry in `reference/maps.yml`: title
   (and title_en), maker, **scale** (as printed, "1:20 000", from the scale
   bar or the editor; left out when not known, never guessed), holder,
   reference, url; `original` (the file on
   J:, **forward slashes**), `width` and `height`; `crop` (null for the
   whole map, else `[left, top, width, height]` round the gazetteer's area in
   the original's pixels); `orientation` and `view_rotation` (the turn that
   makes the lettering read upright: 180 for a south-up map shown north-up);
   `mapwarper` (the number) and `tiles`. **If the map is on MapWarper, the
   original is the file whose size equals MapWarper's** (`https://
   mapwarper.net/api/v1/maps/<n>`, its width and height): the control
   points are in that image's pixels. For Łukom 1766 that is the PNG the
   editor turned north-up, not the JPG beside it.
2. **The tiles.** `python pipeline/maps/tiles.py <map>`: cuts the original
   (or its crop) into IIIF level-0 tiles in triebenfeld-maps/<map>/. Large
   maps need libvips (installed: `pip install pyvips[binary]`).
3. **The control points.** `python pipeline/maps/mapwarper.py <map>` reads
   the editor's MapWarper points into `maps/<map>/georef.yml` (a map not on
   MapWarper skips this and is placed from the marks in step 7). Then
   `python pipeline/maps/georef.py <map>`: fits them, reports each point's
   error in metres, and writes `triebenfeld-maps/<map>/georef.json`, the
   annotation Allmaps warps the map by. **A georeference made on another
   image than the map of record** (the editor's points for Pełzucki 1896
   are in sheet 4456-4.jpg's pixels, the map of record the mosaic): the
   register names it in `mapwarper_image` and gives
   `mapwarper_fit: [scale, tx, ty]`, the mapping of that image's pixels
   into the original's; mapwarper.py applies it to every point it fetches.
   When the georeferenced image's pixel grid is stretched against the
   original's (the two trimmed PNGs of Richter 1843 against the editor's
   composite), the fit is the anisotropic `[sx, tx, sy, ty]`. Find the fit
   by patch correlation (scratch/map4456/, scratch/maps_bulk/, the method
   in maps/pelzucki1896/notes.md), and check the matcher on a self-match
   before trusting any of its scores. A second georeferenced image whose
   points the pipeline cannot fetch (Richter's Sek. III, MapWarper 83752,
   against one register entry) is appended to georef.yml by hand as
   `from: hand` rows, which the re-fetch keeps.
4. **Publish the tiles.** Commit and push triebenfeld-maps; wait for its
   Pages build; check `https://takaji10.github.io/triebenfeld-maps/<map>/
   info.json` loads and `.../warp.html?map=<map>` lays the map over
   OpenStreetMap. **A large set can carry `tile_quality: 78` in its register
   entry** (tiles.py's default is 85): the tiles feed the viewer alone, and
   the label crops are always cut from the original — the second
   repository has to stay inside GitHub Pages' 1 GB (the bulk batch of
   2026-11-06 put it at 860 MB).
5. **The labelling page.** `python pipeline/maps/label_page.py <map>`, then
   serve it: `python -m http.server 8765 --directory review/maps` and give
   the editor http://localhost:8765/<map>/. The page lists the names the
   gazetteer already records for this map ("To find"). **The to-do list of
   maps to mark** is `python pipeline/maps/label_index.py`
   (review/maps/index.html, served on port 8780 by the `map-labelling`
   configuration of .claude/launch.json): a new map gets a row in its
   `ORDER` (the script warns of a tiled map missing from it). Every map stays
   on the list; one published with marks is shown as published (the editor,
   2026-12-03, replacing the rule of 2026-11-14 that it leave the list) - run
   it after every publish that carries a map. **It also makes every listed
   sheet's labelling page, and the pages work offline** (the editor,
   2026-12-05: label with no internet, save, hand the files over later):
   opened straight from disk (`review/maps/index.html`, file://), a page
   takes its tiles from the local triebenfeld-maps folder, whose info.json
   is embedded when the page is made. So the folder must be beside this one
   (or at `TRIEBENFELD_MAPS`) when the pages are made, and the pages made
   again if it moves. `review/` is not in the repository: on another PC,
   run `label_index.py` there (the work in a browser stays in that browser;
   carry a saved file across).
6. **The marks.** `python pipeline/maps/import_labels.py <map>
   <saved file>`: checks the file, writes `maps/<map>/labels.yml`, cuts the
   crops of the lettering into `site/assets/maps/crops/<map>/`, and links
   each label to its place's map appearance in the gazetteer. Put what it
   reports (forms that differ, new places) to the editor.
7. **The fit again.** `python pipeline/maps/georef.py <map>`: the marks of
   places that have coordinates join the control points, and every marked
   place gets a position (`maps/<map>/positions.yml`). A point flagged as a
   misfit is a question for the editor, not a correction. When the editor rules that a mark is not to align the map, its label id goes in georef.yml's `exclude_marks:` list (georef.py skips it, mapwarper.py keeps the list; Richter 1843, label 038). A map not on
   MapWarper has no georef.yml yet: create it empty (the header comment,
   `gcps: []`) and the marks fit alone — the mk-* rows are the only control
   points (mapadrogi1890, 2026-11-06). That needs the marked places'
   coordinates: a mark whose gazetteer place has no `surveyed` point joins
   nothing, so the plan's section-6 OSM lookups (GAZETTEER_PLAN) run first,
   every written coordinate carrying `location.check` with what the lookup
   found.
8. **Record.** `maps/<map>/notes.md` (what came in, how it is drawn, what
   was settled); set `in_project: true`; `python pipeline/gazetteer/
   gazetteer.py --missing` (the map leaves the list of maps cited);
   NEEDS_CONFIRMATION, TODO, the changelog. Commit both repositories.
9. **The mobile check.** After the map's pages are built (map_pages.py,
   then Jekyll): `python pipeline/mobile_check.py --map <map>` — the map's
   en and de pages measured at 390/360/320 px in the machine's Edge
   (needs node on PATH; puppeteer-core installs itself into the system
   temp, never the repository). Exit 1 names the elements outside every
   clipping container that push the page past the viewport: a map page
   that overflows on a phone is a build defect — fix it (the known shapes:
   `min-width: 0` on a grid/flex item, `flex-wrap: wrap` on a toolbar
   whose link text is data, a wide table inside `overflow-x: auto`),
   rebuild, re-run. The first pass found exactly this on the German
   Pełzucki 1896 page (2026-11-07); `--all` checks the whole built site
   (the genealogy section excluded) in about four minutes per width.

The mechanical steps (2, 3, 6, 7) can be run by a Sonnet sub-agent with this
file as its brief; reading the fit and the reports stays with the main
session (WORKING_NOTES, "Working with the editor").

## Traps found on the first map

- **Backslashes.** A Windows path written into a file through this shell's
  heredoc lost a backslash and gained a control character ("\1" in
  "...29)\1_407..."). Write paths with forward slashes.
- **A cropped map is labelled on the crop.** The labelling page takes the
  register's `crop`: the viewer shows the cropped image, the marks are stored
  in the original's pixels (the page converts at its edges; the saved file is
  in original pixels, as the import and the register want). The crop's
  `[left, top, width, height]` is in original pixels round the gazetteer's
  area, padded — computed for a regional sheet from the MapWarper points'
  affine (the method in scratch/maps_bulk/crop_windows.py, 2026-11-06).
- **The band must cover the letters.** The traced line is the baseline; the
  band stands on it: `height` pixels above it (the letters' height) and 35%
  of that below it for descenders, and 40% of the height beyond each end. The picture of a name is cut along the
  band; on Łukom 1766 every label kept the default 60 pixels while the
  lettering ran to 100-200, and the crops lost the letters' tops.
  Look at a few crops after the import (they are small JPEGs) before going
  on.
- **Two-line names** are traced line after line; the return to the next
  line's start is taken as a break (or the key L). A trace that zig-zags
  across one line of text would be split wrongly.
- **Writing that is not a place** (an inscription, a note on the map:
  *Tres mansi Conventûs Landensis*) is marked as a new label with its text
  as `new_place`; where it goes in the gazetteer is the editor's call.
- **After Claude changes the marks** (a corrected form, an added label),
  the page is made again from `labels.yml`, and the editor presses "Start
  from the saved file" before going on, or their browser's older copy
  comes back with the next save.
- **Importing again is safe**: the import reuses the gazetteer item already
  linked to a label and unlinks the labels deleted since. Run it on each
  new save.
- **The port and the host.** Another server may already hold 8765 (a
  stale one from an earlier session did, and answered Firefox on IPv4 with a
  reset; 8766 is `review_server.py`). Check with `Get-NetTCPConnection
  -LocalPort <port> -State Listen` and serve with `--bind 127.0.0.1` on a free
  port (8777 worked). The page keeps its work in the browser per port.
- **Pages can fail.** The tiles' first deployment failed with a GitHub 500
  and a re-run stayed queued; an empty commit to triebenfeld-maps started a
  new build. Until `.../<map>/info.json` loads, the labelling page has no
  map.
- **The saved file.** Look in Downloads for `labels_<map>_<date>.json`
  after the editor says they saved; one searched before the save finished
  found nothing.
- **The uploaded file, not the scan.** MapWarper's points are in the pixels
  of the image uploaded there; any other copy (another size, another turn)
  puts every point in the wrong place. Compare the sizes first.
- **A duplicate key in maps.yml is silent.** A second key of the same name
  shadows the first (the trap recorded for literature/index.yml, met again
  when the short `pelzucki1896` entry was not merged into the new one: the
  scripts read `original: null` and the tiles step stopped, though the file
  looked right). When a map already in the register is brought in, merge
  into the existing entry.
- **The texts on the sheet.** A map whose sheet carries texts worth showing
  (a title block, certification texts, an explication) gets them in
  `maps/<map>/texts.yml` — the transcription and its translations, read by
  map_pages.py and rendered by the map layout's "Texts on the sheet"
  section; the page's language carries its own translation, the Russian
  stands as transcribed (Pełzucki 1896, the pattern).
- **Superseded 2026-12-16 (the editor): cemeteries are no places.** A cemetery is marked as a **feature of its
  place** (tick the feature box, choose the place, type Cemetery); its account and headstones are a section of
  that place's page. The labelling page no longer offers the ten cemeteries beside the places; the old
  `cemetery:` key is still read by the importer but no label carries it. What follows is the earlier rule:
- **The cemeteries on the labelling page** (the editor's word, 2026-12-02):
  the Place field also offers the ten cemeteries of the editor's survey
  (`site/_data/cemeteries_list.yml`), each written "<title> [cemetery]". They are
  not gazetteer entries, so choosing one gives the label `cemetery: <slug>`
  and no `place`, the type "Cemetery" and the survey's title as
  the form (the short type list of 2026-12-08 had dropped the Cemetery
  button, so such labels saved as "other"; restored 2026-12-13, with a
  gazetteer kind `cemetery` for a cemetery outside the survey, as
  `zagorowo (its cemetery is a section of that page)`). `import_labels.py` checks the slug against that list, writes the
  `cemetery` key only on such labels, and does not touch the gazetteer for
  them. A cemetery is a map place like any other (the editor, 2026-12-02):
  `georef.py` gives its label a position from the map's fit (the `cemetery` key
  is kept in `positions.yml`; the survey's coordinates are not control points,
  being those of the nearest place), and `map_pages.py` names it with the
  cemetery's title, shows the type as Cemetery / Friedhof, and the map page's
  list of marks links it to the cemetery's page.
- **The labelling page's type from the gazetteer** (the editor's word,
  2026-10-31): choosing a place fills the label's type from the place's
  `kind`, and the last step keeps only the form — the type is shown as
  filled in, the form field focused; **Enter saves**, a type key overrides
  the gazetteer's answer. The form as written on the map is typed at this
  pause (the editor's word, when the first take saved the label at once
  and took the typing moment away: "I need to be able to still add 'Form
  as written on the map'"). The place-name form stands at the top of
  the panel. No editor action needed; the import and the saved format are
  unchanged.
  **Changed 2026-11-14 (the editor's report on Łukom 1766):** after the
  trace no field is focused, so <kbd>[</kbd> <kbd>]</kbd> still set the
  band's height; the form is clicked into only when it needs changing. A
  type button only chooses the type (the panel stays as it is); the label
  is made by the red **Create** beside Cancel, or Enter. The type keys
  (0-9, -, =, U) are gone; a saved label's type is changed through "Change
  what it shows". A test of the page goes on another port (the
  `map-labelling-test` configuration, 8791), never on 8780, where the
  editor's unsaved marks live in the browser.
  **Editing a saved label (2026-11-14, the editor's word):** changes to
  its form, note, type (buttons in the panel) or band wait for the red
  **Save changes** (or Enter in the form or note field), which saves them
  and refreshes the list; Cancel or Esc puts the label back; leaving it
  with changes not saved asks. The "To find" list shows a found item's
  label as saved (its form and type), not the gazetteer's form. Redo
  point and Redo trace still save when done. **Removed 2026-12-16 (the editor: less messy):** a saved place
  label's panel no longer has Go to, Redo point or Redo trace; only Delete label, Cancel and Save changes
  remain (a wrong trace is put right by deleting the label and marking it again).
  **A place with a symbol and no lettering (2026-11-14, the editor's word):**
  after the symbol is clicked, **Submit** beside Cancel makes the label from
  the point alone (no trace; the import crops around the point), with the
  type from the gazetteer or unknown.
  **A sheet open in the browser keeps the page it loaded:** after the page is
  rebuilt, reload it (Ctrl+F5) before testing a change; an old page showed no
  new type buttons.
  **Types (2026-11-14):** Town and City are types of their own beside Village
  (a gazetteer town or city fills in its own type; before, a town filled in as
  a village). Add a type in `label_page.py` (SHOWS, KIND2SHOWS),
  `import_labels.py` (SHOWS) and `map_pages.py` (SHOWS_EN, SHOWS_DE) together.

## Features of a place (the editor, 2026-12-16)

A map marks things beside a place that have no name of their own: a manor house (H.H., Госп. д., Dwór),
a folwark (M.H., Ф., Fol.), a cemetery (Fr., Кл.), a Jewish cemetery (Jsr. Fr., Евр. кл.), a brickworks (Z.O.,
Кирп.), a tavern (Kar.). They are marked as **features of the place they stand beside**, not as places:

- **In the tool**: after the place is chosen, tick "A feature of this place, not the place itself", then
  choose the type (the gazetteer's type is not filled in). The label stores `feature: true` beside its own
  `place` and `shows`; it does not find the place on the "To find" list.
- **Import** (`import_labels.py`): a feature label gets its own item in the place's `maps:` with
  `feature: <type>` (never the place's unlabelled item); the item goes when the label goes.
- **Fit** (`georef.py`): a feature is no mark of its place's centre and does not align the map; it keeps its
  own position in positions.yml (`feature: true`).
- **The place page**: `map_pages.py` puts the place's own appearances and its features in separate lists;
  the features sit under "Features marked on the maps", the kind linked to its glossary entry
  (`FEATURE_GLOSS` in map_pages.py), the form written out in brackets (reference/map_abbreviations.yml), with
  the crop of the lettering. `place-map-item.html` is the one list item.
- **Not a feature**: a place with no place to stand beside (the forester's house southwest of Stanisławów)
  has its own gazetteer entry and page. A feature with a place name of its own is a place.
- A label saved by hand into labels.yml needs its crop cut (`import_labels.crop_trace`) and its gazetteer
  item added; better to let the importer do both from a saved file.

## Which points align a map (the editor, 2026-12-13)

**MapWarper points come first**: they tie the map to matched geographical
references, while a mark is an estimate of a place's centre. Where a map has
enough MapWarper points (three), `georef.py` fits it from them alone, only
measures the marks against that fit, and still reports a mark that lands far
from its place. The marks align a map only where MapWarper does not.

**A ruling on which place a label is** goes in `maps/<map>/links.yml`
(`<label id>: <gazetteer slug>`), so that a later import of the editor's saved
file cannot undo it. An uncertain one has a gazetteer map item whose `note`
begins "uncertain" (`note_de` for the German).

## MapWarper points fit every map (2026-12-16)

- The editor: "Please use the MapWarper files for fitting all maps, because with those I have used very precise coordinates for matching - the labeling I've been doing is just to show the general location of a place." So a map's fit takes its MapWarper points; label marks never move a fit, they are only measured against it. Marks fit a map only while it has no MapWarper georeference (today: none with marks that the editor has georeferenced).
- When a map comes in, and when a `.kml` appears beside an original on J: (check the folder), set `mapwarper:` in reference/maps.yml and run mapwarper.py and georef.py. If the upload is another copy of the image (crop, scale, rotation), name it `mapwarper_image` with a `mapwarper_fit` (Łukom 1766 is the rotated case) instead of leaving the points out.

### Windmills

A windmill is marked with "+ Windmill" on the labelling page (a point, no place). See WORKING_NOTES, "Windmill marks". Windmills are kept in the map's labels.yml like any mark (role: windmill) and their ground positions come out in positions.yml.

### Symbols with no lettering

A symbol that stands alone on the map (a cemetery, a tavern, a brickworks, a forester's house) is marked with **+ Symbol only** on the labelling page: click the symbol, then choose the place ("A feature of this place" is ticked for you; untick it if the symbol is the place itself) and the type. No baseline is drawn. It is kept as a place label whose form is "-", with a point and no trace and no band height; its crop is cut around the point. Any label with the form "-" is read this way (importer, 2026-12-18).
