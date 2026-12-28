# The cemetery photographs

Status: begun 2026-12-27. The photographs are the editor's own visit of 8 April 2023 to the cemeteries of the
Trąbczyn/Zagórów area. They are shown in the cemetery section of each place page
(`/places/<place>/#cemetery`, `/de/orte/<place>/#cemetery`), beside the survey's account and headstone table.

## 1. The sources and the exclusions

The originals are in `J:\Documents\Archive\Genealogy\References\Cemeteries\Trąbczyn & Zagórów area, Poland`
(read-only; never moved, changed or deleted). `reference/cemeteries/photo_folders.yml` maps each folder to its
cemetery slug. The editor's exclusions are recorded there and in the prepared data:

- Excluded files: `IMG_5549.CR2`, `IMG_5550.CR2` (Łazińsk Pierwszy), `IMG_5422.CR2` (Friedrichsfeld),
  `IMG_5485.CR2` (Michalinów Trąbczyńskie).
- Skipped folders: `Trąbczyn & Zagórów` (the Lightroom catalogue and backups only), `Cemetery (unlikely) near
  Przybysław`, `Łyczyn`, `Stawiszyn`.

| Folder on J: | Cemetery slug | Place page | Kept photographs | Headstone rows |
|---|---|---|---:|---:|
| `Anielewo` | `anielewo` | `/places/anielewo/` | 13 | 10 |
| `Friedrichsfeld` | `friedrichsfeld` | `/places/tarszewo/` | 8 | 2 |
| `Huta Łazińska` | `huta-lazinska` | `/places/huta-trabczynska/` | 16 | 11 |
| `Łazińsk Pierwszy` | `lazinsk-pierwszy` | `/places/lazinsk-pierwszy/` | 11 | 5 |
| `Michalinów Oleśnica` | `michalinow-olesnicki` | `/places/michalinow-olesnicki/` | 6 | 0 |
| `Michalinów Trąbczyńskie` | `michalinow-trabczynski` | `/places/michalinow-oledry/` | 91 | 81 |
| `Orlina Duża` | `orlina-duza` | `/places/orlina-duza/` | 72 | 62 |
| `Wrąbczynkowskie Holendry` | `wrabczynkowskie-holendry` | `/places/wrabczynkowskie-holendry/` | 24 | 20 |

241 photographs in all. Stawiszyn and Zbiersk Kolonia remain text-only (no folder was given for Zbiersk).

## 2. How the photographs are handled

The editor's ruling of 2026-12-27: Lightroom was used for organisation only; the sidecars hold no edits. The
method follows the Photographs section (`pipeline/photographs/prepare.py`):

1. **Read** the CR2's own embedded JPEG (full resolution, 5184 x 3456). The preview is already upright; the CR2's
   orientation tag (1, 6 or 8) describes the raw data for a raw converter and must not be applied to it (turning by
   it puts upright stones on their side).
2. **Brightness (levels)**: the darkest and lightest half per cent are set to black and white, then a light
   sharpening (the same `finish` steps as the Photographs section). Colour is left alone; nothing is retouched.
   No straightening or cropping is applied unless the editor rules a photograph crooked: `photos.yml` then carries
   `straighten: <degrees clockwise>`, and the web copies are turned by it, the frame kept and the picture zoomed
   just enough to fill it (first use: `_MG_7172` at Koszelewska Łąka, 4.5° clockwise, editor 2026-12-28).
3. **Web copies**: `<id>.jpg` at 1600 pixels on the long side and `<id>-480.jpg` at 480, EXIF stripped, written
   to the sibling repository `triebenfeld-photos` under `cemeteries/<slug>/`. The CR2 originals never enter git.

`pipeline/cemeteries/prepare_photos.py` does all of it and writes `cemeteries/<slug>/photos.yml`, keeping any
status, headstone links or captions already given to an entry when run again.

## 3. Linking: photographs, headstones, people

The survey's `headstones.yml` text is never rewritten by the linking tool. Two per-cemetery files hold the
editor's decisions:

- `cemeteries/<slug>/photos.yml`: one entry per photograph with `status`:
  - `unassigned` (not yet reviewed; not shown),
  - `linked` (`headstones: [row numbers]`; shown, caption from the linked headstone names),
  - `view` (a general cemetery view; shown, optional `caption_en` / `caption_de`, else "View of the cemetery"),
  - `hidden` (not shown; kept for the record).
  - An optional `rotate` (90, 180 or 270 clockwise; absent for upright) records the editor's turn of a photograph
    whose camera preview lay sideways; `prepare_photos.py` applies it when rendering the 1600 and 480 px copies and
    the linking tool's full-size preview shows the turned picture. An optional `straighten` (clockwise degrees, up
    to 45) levels a crooked photograph at the editor's ruling, the frame kept and zoomed to fill; the original on
    the drive is never changed.
- `cemeteries/<slug>/links.yml`: `headstones: {<row>: {gid: I####, person: <people slug>, name: <display name>}}`.
  A `gid` is a person in the Zelmer tree; a `person` is a page in the edition's people section. A `gid` already
  in `headstones.yml` (7 rows exist, editor-confirmed) is shown as fixed and never overwritten. An optional `name`
  is the editor's correction of the displayed headstone name: the place page's headstone list and linked-photo
  captions use it, while the survey reading in `headstones.yml` stays untouched.
  `added: [{name, born, died, note}]` holds the editor's new person entries for people the survey does not list:
  they are appended to the surveyed rows in order (their row numbers follow the last row of `headstones.yml`),
  appear in the place page's table and linked-photo captions, and can be linked to people or photographs like any
  other row; `headstones.yml` stays untouched.

No identity is inferred: the editor confirms every link, and a mention in a document or the literature is shown
as evidence, not turned into a claim.

## 4. The linking tool

`pipeline/cemeteries/link_tool.py` is a local server (default `http://127.0.0.1:4180/`) that Claude starts in
the background; the editor only opens the address (as with the spot sheets). It offers:

- cemetery selector and photographic strip with status;
- large preview, full-size camera preview, keyboard left/right;
- status buttons (Unassigned / General view / Do not show) and view captions;
- **Find headstone** autocomplete over the current cemetery's table, and **Edit name** on each headstone card
  (the correction is saved in `links.yml` and updates the place page's headstone list);
- **Add a new person entry to this photograph** on the photograph's card: name, optional birth and death dates
  and an optional note. The new entry is appended after the surveyed rows (`added:` in `links.yml`), linked to
  the current photograph immediately, and its details can later be changed with **Edit details**;
- **Find person** autocomplete over the Zelmer tree (4,021 people, tolerant of spelling variants and ranked by
  dates), the edition's people (462 entries) and mentions in documents and literature with links to the source;
- immediate saving to `photos.yml` / `links.yml` (UTF-8, LF, atomic), so a closed tab loses nothing.

## 5. Rendering and checks

- `pipeline/cemeteries/cemetery_section.py`: a gallery (`ph-grid` tiles, 480 px thumbnails linking to the 1600 px
  picture) under the account, and a photograph column in the headstone table linking to the gallery entries.
  Person links go to `/people/<slug>/` (German `/de/personen/<slug>/`).
- `pipeline/verify_site.py` checks: no excluded file appears; ids are unique; statuses and row numbers are valid;
  both files exist in `triebenfeld-photos`; every shown photograph, caption, gid and person link appears on both
  language place pages; gids and person slugs resolve; no row has two different gids; every added person entry
  has a name and appears on both language place pages; link rows may refer to added entries after the surveyed
  rows.
- Rebuild: `python pipeline/cemeteries/cemetery_pages.py`, `python pipeline/places/place_pages.py`, Jekyll build,
  `python pipeline/verify_site.py`. Commit the main repository and `triebenfeld-photos`; push
  `triebenfeld-photos` before `main`.

## 6. Status (2026-12-28)

- The editor's linking pass is done: 230 of the 241 photographs are shown (linked to headstone rows or general
  views), 7 are hidden, and 4 are left unassigned (`huta-lazinska` IMG_5526; `orlina-duza` IMG_5336, IMG_5351;
  `wrabczynkowskie-holendry` IMG_5585).
- **Olchowo and Koszelewska Łąka (editor's pass of 2026-12-28)**: the editor linked these two 2025 cemeteries in
  the tool. At **Koszelewska Łąka** two entries are added rows (`links.yml` `added:`: Pauline Schulz, August
  Filbrich), photographed in `_MG_7171`, `_MG_7172` (row 1) and `_MG_7173`, turned 180° (row 2), with five
  general views and nine hidden photographs; `_MG_7172` is straightened 4.5° clockwise; the account now records
  the editor's **six graves** found at the site (`graves: "6"`). At **Olchowo** nine entries are added rows
  (Henke, August; Henke, Adolf — `_MG_7237`; Nowak, [?]ardek[?] — `_MG_7238`; Segert, Wilhelm — `_MG_7260`,
  `_MG_7267`; Drewlo, Hugo Otto — `_MG_7259`, `_MG_7268`; Rentz, Friedrich Wilhelm — `_MG_7279`, `_MG_7280`;
  Krüger, Albert — `_MG_7288`, `_MG_7289`; Wolter, Paul Johann and Wolter, Wilhelm — `_MG_7296`), eleven
  photographs linked to headstones, seventeen general views and 38 hidden; the account records the editor's
  **21 graves counted plus the graves of two children** (`graves: "21, plus the graves of two children"`).
- Two corrected names in `orlina-duza/links.yml` and two new person entries in
  `wrabczynkowskie-holendry/links.yml` (`added:`: Heider, Wilhelmine geb. Minch; and an unreadable stone) are
  rendered on the place pages.
- Rotated photographs were re-rendered in `triebenfeld-photos`; both repositories are committed, and
  `verify_site.py` passes with 230 photographs shown.
- Still open: any person links beyond the seven existing `gid`s, and the four unassigned photographs (the editor
  can assign or hide them through the tool).
