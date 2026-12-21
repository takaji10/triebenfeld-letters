"""The labelling to-do list: a table of the maps still to be marked, with
links to their labelling pages, built from reference/maps.yml and the
gazetteer (first made for the bulk batch of 2026-11-06).

    python pipeline/maps/label_index.py

Writes review/maps/index.html (review/ is not in the repository), served at
http://localhost:8780/ (the `map-labelling` configuration in
.claude/launch.json) so the editor can move between the sheets. It also
makes every listed sheet's labelling page (label_page.write_page), so the
folder works opened from disk, offline, with no server (the editor,
2026-12-05: label offline, save, hand the files over later).

Every map with tiles is listed, the published ones too (the editor,
2026-12-03: "include the full list of maps once again", to add cemetery
marks to sheets already published; it replaces the rule of 2026-11-14 that
a published map leaves the list). A map counts as published when the
register on origin/main (the branch the live site is built from) has
`in_project: true` for it and it has marks; its row says so and counts its
marks. Run this after every publish that carries a map. If git cannot read
origin/main, the working copy's register is used.
"""
import subprocess
import sys
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import label_page  # noqa: E402  (each sheet's page is made with the list)
from common import tile_base  # noqa: E402  (the repository that holds a map's tiles)

# the editor's list order, with the notes the batch carries
ORDER = [
    ("chrusciki1873", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9940 (1873): the lands of the peasants of Adelchov (Adelhof, now Chruściki), a copy. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("chrusciki1869", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9941 (1869): the colony Adelchov (Adelhof, now Chruściki). A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("drzewce1900a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9982 (1900): the lands of the peasants' partnership of Drzewce. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("drzewce1900b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9983 (1900): the lands of the peasants of Drzewce (gmina Oleśnica). A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("drzewce1890a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9984 (1890): the meadow Malinice of the estate of Drzewce. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("drzewce1890b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9985 (1890): the village of Drzewce. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("drzewce1868", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9986 (1868): the peasant pastures of Drzewce, a copy. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("gradzyn1872a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9995 (1872): the lands of the peasants of Grądzeń; the first of two scans. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("gradzyn1872b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/9995 (1872): the lands of the peasants of Grądzeń; the second of two scans. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("kopojno1910a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10030 (1910): a pasture of the peasants of Kopojno; the first of two scans. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("kopojno1910b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10030 (1910): a sheet of notes: the second scan of the Kopojno pasture unit. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("kopojno1910c", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10031 (1910): the lands of the peasants of Kopojno, a copy (deal of 22 January 1910). A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("kopojno1869", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10032 (1869): the peasant allotments of Kopojno, a copy; the unit's scan (1), a folded sheet. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("koszelewskalaka1876", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10036 (1876): the lands of the peasants of Koszelewska Łąka. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("lazinsk1876", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10063 (1876): the lands of the peasants of the Łazińsk colony. A plan that goes on the Maps page too (the Łazińsk area is the project's focus): to mark and to georeference. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("swiatniki1900a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10168 (1900): the lands of the peasants of Świątniki, a copy. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("swiatniki1900b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10169 (1900): the boundaries of those lands. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("swiatniki1893a", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10170 (1893): sheet I of the circuit boundary of the Świątniki plan, a copy. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("swiatniki1893b", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10170 (1893): sheet II of the same. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("swiatniki1893c", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10170 (1893): sheet III of the same. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    # pipeline-check: the list of maps to label is per-map ruling data, kept with the labelling tool
    ("trabczyn1886", "NEW 2026-12-21. Muzeum Narodowe Rolnictwa w Szreniawie, AN-489/5 (1886, drawn from Kozłowski's plans of 1861): the collective plan of the Trąbczyn estate on a single sheet, scale 1:15 000. Not on the site yet: the tiles are local until pushed. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Polish lettering: type the standard form."),
    ("garbin1896", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10176 (1896): the sold forest Garbin of the estate of Trąbczyn. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("wypalanki1896", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10177 (1896): land with the forest Wypalanki of the estate of Trąbczyn. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("wlodzimirow1896", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10196 (1896): the lands of the folwark Włodzimirów. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("zagorow1871", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10199 (1871): the renewed boundary between the osada Zagórów and the village Wrąbczynek (a long strip). A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("zagorow1875", "NEW 2026-12-19. Archiwum Państwowe w Łodzi, 39/98/0/-/10205 (1875): the first survey of the osada Zagórów. A plan: it already has its page and stands on the page of the place it shows, so marking it is optional. Not georeferenced: mark it, or put MapWarper points on it, if you want it placed. Russian or Polish lettering: type the Polish standard form; Claude reads the Russian afterwards."),
    ("trojwiorstowkiloc", "NEW 2026-12-15. The Library of Congress's copy of "
     "the sheet Râd XVII List D, in Russian; the whole sheet. Georeferenced "
     "(MapWarper 115671). Mark each name with the Polish standard form in the "
     "form field; Claude reads the Russian afterwards (as mapadrogi1890)."),
    ("wreschen1901", "NEW 2026-12-16. Topographische Übersichtskarte 1:200 000, sheet 94 Wreschen (1901); the whole sheet. Not georeferenced yet: your marks place it. German lettering: type the form as printed."),
    ("colberg1827", "NEW 2026-12-16. Kolberg's atlas of 1827, the Kalisz Voivodeship sheet, about 1:500 000. Not georeferenced yet: your marks place it. Type the form as printed."),
    ("chrzanowski1859", "NEW 2026-12-16. Chrzanowski, Karta dawnej Polski, sheet XVIII Poznań, 1:300 000; the whole sheet (our area is along the bottom edge, Pyzdry to Konin). Not georeferenced yet: your marks place it. Type the form as printed."),
    ("hohensalza1942", "NEW 2026-12-16. The district map of Konin of 1942 (Katasteramt Konin, GStA PK, XI. HA, AKS, E, Nr. 51545), 1:100 000; the whole sheet. Not georeferenced: your marks place it. German names with the Polish in brackets: type the form as printed."),
    ("lukom1766", "To mark again on the archive's JPG as drawn (your word, "
     "2026-11-06): the north-up PNG you georeferenced proved a different "
     "image, so the marks of 2026-10-23 could not carry over. No control "
     "points: your marks georeference it."),
    ("mapadrogi1890", ""),
    ("zagorow1841", "001.jpg as drawn is the map of record (your word, "
     "2026-11-06); the rotated image and the folder's 002 are left out. No "
     "control points: your marks georeference it."),
    ("pelzucki1901", "Image 001 only; 002 left out."),
    ("trojwiorstowki1880", "Only a small section of the sheet bears on the "
     "edition; the sheet comes in whole."),
    ("reymann1834", "The Peisern sheet is the map of record; its file's own "
     "name says ca. 1850 — the year is open (NEEDS_CONFIRMATION). No control "
     "points yet: your marks georeference it."),
    ("richter1843", "The composite carries both sheets (Kol. I, Sek. II and "
     "III); your points from the two trimmed PNGs were carried in through "
     "pixel fits. Label 038 (Hol. Michalinowo) is kept out of the fit "
     "at your word (t958)."),
    ("blaeu1665", "Dated ca. 1664 per your reference; the short form keeps "
     "'Blaeu 1665' (the gazetteer's citation). No control points yet."),
    ("vonpfau1770", "The full sheet is the map of record (your _crop.jpg is "
     "not used). No control points yet."),
    ("perthees1798", "Cropped to the gazetteer's area (the full sheet stays "
     "the record; the marks are stored in its pixels). No control points yet."),
    ("trabczyn1790", "The parish sketch. No control points yet."),
    ("messtischblatt1940", "Your six-sheet mosaic is the map of record; no "
     "control points yet — your marks georeference it."),
    ("slupca1957", ""),
    ("bildplan1944", "The source is open (MISSING_SOURCES). No control "
     "points yet. The short form 'Bildplan 1944' is proposed, not yet yours."),
    ("ams1962", "No control points yet: your marks georeference it."),
    ("gilly1802", "Georeferenced by your marks alone since 2026-12-03: the "
     "synthetic points of 2026-11-06 lay in a mirrored frame and were taken "
     "off (maps/gilly1802/notes.md)."),
    ("kozlowski1861", ""),
    ("pelzucki1896", ""),
    ("pambo1803", "Dated 1801 per your reference (drawn 'after Pambo'); the "
     "short form keeps 'Pambo 1803' (the gazetteer's citation)."),
    ("weydner1804", "Off the site at your word (2026-12-13): the plan of the "
     "Grądzeń and Myszaków dispute is not used. Nothing to mark."),
    ("hollring1804", "Dated 1805 per your reference; the short form keeps "
     "'Hollring 1804'. Your reference names unit 122-27; the scan file on "
     "J: is numbered 388-14."),
    ("krolikow1800", "Dated 1800-1815 per your reference; the short form "
     "keeps 'Królików 1800'. The north-up rotated image is the map of record."),
    ("zagorowo1799", "No control points yet."),
]


# sheets looked at and left out: listed so that they are not marked again
NOT_USED = {"weydner1804"}

# What the editor's own papers say about a sheet that the place pages cite but the edition does not hold yet
# (the editor, 2026-12-19/20): kept here so that the row says where to look for it.
WANTED_NOTES = {
    "wig1933": "The editor's bibliography has a sheet of the Wojskowy Instytut Geograficzny, 1933, \"(B33 Konin), "
               "Lane 40 Pole 26 (A40 B26)\", on Mapster (id 11800321): probably this one, not confirmed.",
}


def published_maps(ref):
    """The maps with in_project: true in the register on origin/main."""
    try:
        txt = subprocess.run(
            ["git", "show", ref + ":reference/maps.yml"], cwd=ROOT,
            capture_output=True, check=True).stdout.decode("utf-8")
        src = ref
    except (subprocess.CalledProcessError, OSError):
        txt = (ROOT / "reference" / "maps.yml").read_text(encoding="utf-8")
        src = f"the working copy ({ref} could not be read)"
    reg = (yaml.safe_load(txt) or {}).get("maps") or {}
    return {k for k, m in reg.items() if (m or {}).get("in_project")}, src


def main():
    maps = (yaml.safe_load((ROOT / "reference" / "maps.yml").read_text(encoding="utf-8"))
            or {})["maps"]
    # `label_index.py HEAD` shows the list as it will stand once HEAD is published
    done, src = published_maps(sys.argv[1] if len(sys.argv) > 1 else "origin/main")
    find = {}
    for p in (ROOT / "reference" / "gazetteer").glob("*.yml"):
        g = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for it in g.get("maps") or []:
            if (it or {}).get("map") and not it.get("absent"):
                find[it["map"]] = find.get(it["map"], 0) + 1
    rows = []
    left_out = []
    for key, note in ORDER:
        # a map shown without marks (labels: []) is not finished: it stays
        # on the list until it has marks (Trójwiorstówki 1880, 2026-11-14)
        lab = ROOT / "maps" / key / "labels.yml"
        nmarks = len((yaml.safe_load(lab.read_text(encoding="utf-8")) or {}).get("labels") or []) if lab.is_file() else 0
        if key in NOT_USED:
            status = "<span class='dim'>not used</span>"
        elif key in done and nmarks:
            left_out.append(maps[key].get("cited_as") or key)
            status = f"<span class='pub'>published</span><div class='y'>{nmarks} marks</div>"
        elif nmarks:
            status = f"marked, not yet published<div class='y'>{nmarks} marks</div>"
        else:
            status = "<span class='todo'>to mark</span>"
        m = maps[key]
        n = find.get(key, 0)
        rms = None
        warped = 0    # control points from the editor's georeferencing on MapWarper
        geo = ROOT / "maps" / key / "georef.yml"
        if geo.is_file():
            g = yaml.safe_load(geo.read_text(encoding="utf-8")) or {}
            f = g.get("fit") or {}
            rms = f.get("rms_m")
            # `hand` rows are a second MapWarper sheet's points (Richter 1843)
            warped = sum(1 for p in g.get("gcps") or [] if p.get("from") in ("mapwarper", "hand"))
        if warped >= 3:
            mw = f"<span class='pub'>yes</span><div class='y'>{warped} points</div>"
        elif warped:
            mw = f"<span class='todo'>too few</span><div class='y'>{warped} points, 3 needed</div>"
        else:
            mw = "<span class='todo'>no, to geolocate</span>"
        if rms is not None:
            gstat = f"fitted (RMS {rms} m)"
        else:
            gstat = "your marks georeference it"
        note_html = f"<div class='note'>{note}</div>" if note else ""
        if rms is not None:
            warp = tile_base(key) + "/warp.html?map=" + key
            overlay = (f"<a href='{warp}'>OSM</a> · "
                       f"<a href='{warp}&amp;base=satellite'>satellite</a>")
        else:
            overlay = "<span class='dim'>with the georef</span>"
        rows.append(
            f"<tr><td class='m'><b>{m.get('cited_as')}</b>"
            f"<div class='y'>{m.get('year')} · {m.get('kind', '—')}"
            f"{', crop' if m.get('crop') else ''}</div></td>"
            f"<td class='s'>{status}</td>"
            f"<td class='w'>{mw}</td>"
            f"<td><a href='{key}/index.html'>open the sheet</a></td>"
            f"<td class='o'>{overlay}</td>"
            f"<td class='n'>{n}</td>"
            f"<td class='g'>{gstat}</td>"
            f"<td class='x'>{note_html}</td></tr>")
    # Maps the place pages cite that the edition does not hold yet (the editor, 2026-12-20: "if there's a map missing
    # that's referenced, note it on the list of maps to label"): in the register with in_project false, left out of ORDER,
    # not set aside (NOT_USED), and named in a place's description or among its map appearances. They have no sheet to
    # label, so the row has no link; once the image is brought in (docs/ADDING_A_MAP.md) the map goes into ORDER.
    listed = {k for k, _ in ORDER}
    texts = {}
    for p in (ROOT / "reference" / "gazetteer").glob("*.yml"):
        g = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        texts[g.get("heading") or p.stem] = g.get("text_en") or ""
    for key, m in maps.items():
        m = m or {}
        if key in listed or key in NOT_USED or m.get("in_project") or not m.get("cited_as"):
            continue
        places = sorted(h for h, t in texts.items() if m["cited_as"] in t)
        n = find.get(key, 0)
        if not places and not n:
            continue
        where = ("cited in the descriptions of " + ", ".join(places) if places else "named among the maps of a place")
        extra = WANTED_NOTES.get(key, "")
        rows.append(
            f"<tr><td class='m'><b>{m['cited_as']}</b>"
            f"<div class='y'>{m.get('year')} · {m.get('kind', '—')}</div></td>"
            f"<td class='s'><span class='todo'>not in the edition yet</span></td>"
            f"<td class='w'><span class='dim'>—</span></td>"
            f"<td><span class='dim'>needs the sheet</span></td>"
            f"<td class='o'><span class='dim'>—</span></td>"
            f"<td class='n'>{n}</td>"
            f"<td class='g'><span class='dim'>—</span></td>"
            f"<td class='x'><div class='note'>Referenced but missing: {where}. The map's image has not been brought in "
            f"(docs/ADDING_A_MAP.md). {extra}</div></td></tr>")
    html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Label the maps</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font:14px/1.45 system-ui,Segoe UI,Arial,sans-serif;color:#222;margin:24px auto;max-width:1240px;padding:0 16px}
h1{font-size:20px;margin:0 0 4px}
.sub{color:#666;margin-bottom:14px}
table{border-collapse:collapse;width:100%}
th,td{border:1px solid #ccc;padding:7px 10px;vertical-align:top;text-align:left}
th{background:#f2efe6;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
td.m{width:170px}td.n{width:60px;text-align:center}td.g{width:190px;font-size:13px}
td.o{width:120px;font-size:13px;white-space:nowrap}
.dim{color:#999}
td.x{font-size:13px}
.y{font-size:12px;color:#777}
.note{color:#444}
a{color:#0a5da8;text-decoration:none}a:hover{text-decoration:underline}
td.s{width:130px;font-size:13px}td.w{width:110px;font-size:13px}
.pub{color:#2a7a2a;font-weight:600}.todo{color:#a8551e;font-weight:600}
.warn{background:#fff3f0;border:1px solid #e0b3a8;border-radius:4px;padding:8px 12px;margin:10px 0;font-size:13px}
</style></head><body>
<h1>Label the maps</h1>
<div class="sub">Every map, the published ones too, so that marks (the
cemeteries among them) can be added to any sheet. Work through them in any
order; the work is kept in the browser per sheet. <b>Save</b> each sheet's
file when it is done and tell Claude the file names. <kbd>N</kbd> marks a
name with no symbol; the form field takes the lettering as the map spells it.
A published sheet opens with its marks already on it. <b>MapWarper</b>
says whether the map has your control points there; a map marked "no" is
still to be geolocated (tell Claude its MapWarper number afterwards).</div>
<table>
<tr><th>Map</th><th>Status</th><th>MapWarper</th><th>Label page</th><th>Overlay</th><th>To find</th><th>Georeference</th><th>Notes</th></tr>
ROWS
</table>
</body></html>
"""
    html = html.replace("ROWS", "\n".join(rows))
    out = ROOT / "review" / "maps" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Every listed sheet's labelling page is made with the list, so that the
    # whole folder can be opened from disk, offline (the editor, 2026-12-05).
    for key, _ in ORDER:
        label_page.write_page(key)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print(f"{len(rows)} rows -> {out}")
    print(f"published (from {src}): {', '.join(left_out) or 'none'}")
    missing = [k for k in tiled_maps(maps) if k not in {k2 for k2, _ in ORDER}]
    if missing:
        print(f"WARNING: maps with tiles not in ORDER, not listed: {', '.join(missing)}")


def tiled_maps(maps):
    return [k for k, m in maps.items() if (m or {}).get("tiles")]


main()
