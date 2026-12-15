# Bringing in the editor's new georeferences: plan (2026-12-15)

Asked for by the editor on 2026-12-15: "I have created georeferenced files for many of them not yet
georeferenced by MapWarper. They are in their respective folders. Please take a look and make a plan for what
needs updating." **Nothing has been changed yet; this is the plan.** The procedure it follows is
`docs/ADDING_A_MAP.md` (steps 2, 3, 6, 7, 8, 9) and the rule of 2026-12-13 recorded in
`pipeline/maps/georef.py`: matched geographical references (the editor's MapWarper points) come before marks,
which are estimates of the centres of places, and the marks are only measured against the fit.

## 1. What is new

Ten `.kml` files dated 13 and 14 December, each beside its map on J: (the number in the file name is the
MapWarper map). No other new georeference file anywhere in the Maps tree, and none for a map outside the register.
MapWarper's own records (read on 2026-12-15, nothing written):

| Map | MapWarper | Points | Image size = register? | Was placed by | Points alone: RMS | Existing marks against the points' fit |
|---|---|---|---|---|---|---|
| Blaeu 1665 (`blaeu1665`) | 115631 | 4 | yes | nothing (2 marks) | 9,392 m | 3 marks, RMS 11,439 m |
| von Pfau 1770 (`vonpfau1770`) | 115632 | 4 | yes | 18 marks, RMS 1,126 m | 1,071 m | 18 marks, RMS 2,581 m |
| Zagórów estate 1799 (`zagorowo1799`) | 115642 | 4 | yes | nothing (2 marks) | 103 m | 2 marks, RMS 152 m |
| Gilly 1802 (`gilly1802`) | 115641 | 4 | yes | 24 marks, RMS 345 m | 164 m | 24 marks, RMS 570 m |
| Reymann 1834 (`reymann1834`) | 115601 | 4 | yes | 29 marks, RMS 446 m | 512 m | 29 marks, RMS 607 m |
| Zagórów 1841 (`zagorow1841`) | 115591 | 4 | yes | 5 marks, RMS 376 m | 11 m | 5 marks, RMS 553 m |
| Road map 1890 (`mapadrogi1890`) | 75560 | 12 | yes | 30 marks, RMS 403 m | 435 m | 30 marks, RMS 478 m |
| Messtischblatt 1940 (`messtischblatt1940`) | 115634 | 4 | yes | 29 marks, RMS 225 m | 33 m | 29 marks, RMS 246 m (median 115 m) |
| Bildplan 1944 (`bildplan1944`) | 115637 | 4 | yes | nothing (2 marks, no surveyed place) | 9 m | no mark can be measured |
| AMS 1962 (`ams1962`) | 115640 | 4 | yes | 30 marks, RMS 285 m | 38 m | 30 marks, RMS 299 m (median 112 m) |

Reading the table (my reading, to be confirmed):

- **Consistent with the marks:** Messtischblatt 1940, AMS 1962, Zagórów 1799. Bildplan 1944 is placed for the
  first time and cannot be cross-checked (its two marks are places with no surveyed point).
- **The points and the marks disagree, either way possible:** von Pfau 1770, Gilly 1802, Reymann 1834, Zagórów 1841
  and the road map of 1890 (the marks sit 75 m to 1.5 km further from the points' fit than from their own fit). Four
  points on a large hand-drawn map cannot follow its distortion, and the marks are only estimates of the centres of
  places, so this alone proves neither wrong. Zagórów 1841 has a very close fit of its four points (11 m) and
  marks 400 to 900 m off, which points to four points gathered in one part of the map.
- **Blaeu 1665:** the four points do not agree with each other (RMS 9.4 km) and the three marks lie 11 km from the
  places they name. That is more than the map's known inaccuracy; a point may sit on the wrong place. Needs the
  editor's look at MapWarper before anything is built on it.
- **The image is the map of record on all ten** (MapWarper's width and height equal the register's), so no
  `mapwarper_image` or `mapwarper_fit` is needed, and the tiles already published stay as they are.
- **Replaces earlier work that was not the editor's:** the synthetic points of Gilly 1802 (cut by correlation,
  taken off on 2026-12-03) and the problem of Zagórów 1841 (the old MapWarper 75688 was made on a different version
  of the map, so it could not be used). Both now have a georeference made on the map of record.

## 2. State of the files that carry a map

- 20 maps have a `georef.json` on GitHub (the tiles repository). **Three of these ten have none anywhere:**
  Blaeu 1665, Zagórów 1799 and Bildplan 1944 (never fitted, too few marks). Messtischblatt 1940 and AMS 1962 got
  theirs from the other PC's refit of 2026-12-13: on GitHub, not yet on this PC (see 3.0). The other five have one
  made from marks alone, which the new points replace.
- Nothing has a `mapwarper:` number in `reference/maps.yml` for these ten.

## 3. Steps

**0. Housekeeping before anything is written**

1. `D:\Projects\triebenfeld-maps` is **one commit behind GitHub** (a refit of 2026-12-13 made on another PC: "MapWarper
   points first; AMS 1962 and Messtischblatt 1940 added"). Fast-forward it first, so nothing is made twice.
2. **`pipeline/maps/mapwarper.py` sends the editor's e-mail address in its User-Agent header** to mapwarper.net. By
   the standing rule (no personal details to outside services) it is changed to a generic client name before it is
   run, and a note goes into WORKING_NOTES. (The dry run above used a generic name.)
3. `triebenfeld-maps` is at 986 MB of working files against GitHub Pages' 1 GB limit. A `georef.json` is a few kB,
   so this step adds nothing, but no new tiles may be cut for these ten.

**1. The register.** In `reference/maps.yml` for each of the ten: `mapwarper: <number>`, `mapwarper_width` and
`mapwarper_height` (the check in mapwarper.py needs them). Merge into the existing entry (no second key of the
same name: the silent trap in ADDING_A_MAP).

**2. Fetch the points:** `python pipeline/maps/mapwarper.py <map>` for each, which writes the editor's points into
`maps/<map>/georef.yml` (new files for Blaeu, Zagórów 1799, Bildplan). Marks already imported stay.

**3. Fit:** `python pipeline/maps/georef.py <map>`. Under the rule of 2026-12-13 the points alone make the fit and
the marks are measured against it. It writes `fit:` (`from: mapwarper`), `maps/<map>/positions.yml` and
`triebenfeld-maps/<map>/georef.json`. Read each report; a point or mark far from its place is a question for the
editor, not a correction. *This changes the ground position of every marked place on 9 of the maps* (the tables'
"existing marks" column shows by how much), and gives the first positions on Blaeu, Zagórów 1799 and Bildplan.

**4. Publish the warps.** Commit and push `triebenfeld-maps` (only the `georef.json` files and the register of
the Allmaps annotations), wait for its Pages build, and open `.../warp.html?map=<map>` for each of the ten to see
the map laid over OpenStreetMap. A map that lies clearly wrong is held back and put to the editor.

**5. Rebuild this repository's map pages** (`map_pages.py`, then `build_site_data.py`, Jekyll, `search_indexes.py`,
`verify_site.py`), re-run `label_index.py` (the list of maps to mark shows the new state), and the mobile check
`python pipeline/mobile_check.py --map <map>` for the maps whose pages change.

**6. Records.** Each map's `notes.md` (what came in, the points, the residuals, what was settled), the header of
`maps/<map>/georef.yml`, `docs/NEEDS_CONFIRMATION.md`, the to-do list, the changelog and WORKING_NOTES; the register
comment for Gilly 1802 and Zagórów 1841 that said they could not use MapWarper.

**7. Commit both repositories; publish this one at the editor's word.**

A sub-agent can run steps 1, 2, 3 and 5 mechanically from this file (ADDING_A_MAP says the same of 2, 3, 6, 7); reading
the reports of step 3 and the check of step 4 stay with Claude. No paid model run is involved.

## 4. For the editor to decide

1. **Apply the rule as written to all ten** (points alone make the fit, marks only measured), or **keep the marks in
   the fit** for the five maps where the points and marks disagree (von Pfau, Gilly, Reymann, Zagórów 1841, the road
   map), or **decide map by map** after seeing step 3's reports. I recommend the rule as written, and asking for more
   points where a report shows a place far off.
2. **Blaeu 1665:** look at the four points on MapWarper (115631) first? Until then it is not published.
3. **More points** on any of the maps whose four points sit in one part of the map (Zagórów 1841 first, Gilly, Reymann,
   von Pfau), if the reports show it.
4. **Trąbczyn Parish Sketch 1790** is the one map of the project with no MapWarper georeference and no new file;
   it stays placed from its marks. Say if you mean to georeference it too.

## 5. Carried out (2026-12-15), on the editor's word: "Yes"

Applied: Messtischblatt 1940 (115634), AMS 1962 (115640), Zagórów estate 1799 (115642), Bildplan 1944 (115637)
and the 1890 road map (75560): the numbers in the register, the points fetched, the fit made on the points
alone, `positions.yml` and `georef.json` written (the corners of each map checked against the ground: all lie in
the Pyzdry-Zagórów area). **Not applied, as agreed:** Gilly 1802, Reymann 1834, von Pfau 1770 (they keep the fit
from their marks until they have more points), Zagórów 1841 (the editor to look at it), Blaeu 1665 (the editor to
check its four points, t991). The held-out test that led to this choice: a curved (second-order) fit, or the points
and marks together, predicted a place's position no better than the straight fit on most maps (marks only 261 to
499 m on the five better maps, 1,420 m on von Pfau); the limit is the accuracy of the marks (place centres), so
more points of the editor's kind (towers, bridges, junctions) are the way to improve the rest.
Both repositories are committed; `triebenfeld-maps` is not yet pushed, so the warps are not on the live site.
