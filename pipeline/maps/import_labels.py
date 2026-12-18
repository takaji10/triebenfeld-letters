"""Take the labelling page's saved file into the edition.

    python pipeline/maps/import_labels.py <key> <saved.json>

Validates the file, writes maps/<key>/labels.yml, cuts the crops into
site/assets/maps/crops/<key>/<id>.jpg and fills the gazetteer's `maps:` items
with `label:`.  The saved file is the editor's and wins.

The crops are cut from the original image.  On a machine without it (no J:
drive), they are cut from the full-resolution tiles in triebenfeld-maps, and
only for marks that are new or moved: a crop already cut from the original
stays.
"""
import json
import math
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pyvips

sys.path.insert(0, str(Path(__file__).parent))
from common import (printed_designation, GAZETTEER_DIR, maps_repo, ROOT, Flow, die, dump_yaml, header_of,
                    load_gazetteer, load_map, map_dir, read_yaml, utf8_stdout)

# The short fixed list (docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 6; the
# editor's yes, 2026-12-05); a file saved under the older, finer types is read
# under the new ones (LEGACY_SHOWS).
SHOWS = {"village", "colony", "apiary", "brickworks", "school", "distillery", "manor", "foresters-house", "hunters-lodge", "settlement", "town", "hamlet", "oleder-settlement", "folwark", "tavern", "mill", "forest", "water", "field", "hill",
         "cemetery", "other", "unknown"}
LEGACY_SHOWS = {"water-mill": "mill", "windmill": "mill", "city": "town",
                "road": "other", "church": "other", "unsure": "unknown"}
# `role` is absent (a place label, the original kind) or "letter" / "boundary" / "windmill"
# (a windmill: a point on its own, no place, the editor 2026-12-17):
# the stamped letter of the adjoining-lands list (a point at the stamp) and a
# stretch of the boundary walk (a trace from one letter to the next, or
# skipped: true where the stretch is drawn in the sub-map). A letter keeps its
# place rules off; a boundary stretch gets no crop (a line is not lettering)
# and no gazetteer item.
FIELDS = ["id", "role", "place", "cemetery", "new_place", "form", "point", "trace", "height",
          "shows", "note", "refs", "letter", "from", "to", "n", "skipped", "feature", "printed"]
MAX_W, MAX_H = 600, 200
WHITE = [255, 255, 255]


def validate(m, data, gaz, cems=frozenset()):
    errs = []
    key = m["key"]
    if data.get("map") != key:
        errs.append(f"the file is for map {data.get('map')!r}, not {key!r}")
    if (data.get("width"), data.get("height")) != (m["width"], m["height"]):
        errs.append(f"the file's size {data.get('width')} x {data.get('height')} differs from "
                    f"maps.yml's {m['width']} x {m['height']}")
    seen = set()
    for i, lb in enumerate(data.get("labels") or []):
        lid = lb.get("id")
        where = f"label {i + 1} ({lid})"
        if not lid:
            errs.append(f"label {i + 1} has no id")
        elif lid in seen:
            errs.append(f"{where}: duplicate id")
        seen.add(lid)
        role = lb.get("role") or "place"
        if role not in ("place", "letter", "boundary", "windmill"):
            errs.append(f"{where}: role {role!r} is not place, letter, boundary or windmill")
        elif role == "windmill":
            if not lb.get("point"):
                errs.append(f"{where}: a windmill needs its point")
            if lb.get("trace") or lb.get("place") or lb.get("new_place") or lb.get("cemetery"):
                errs.append(f"{where}: a windmill is a point on its own: no trace, place or cemetery")
        elif role == "letter":
            if not lb.get("letter"):
                errs.append(f"{where}: a letter label needs its letter")
            if lb.get("trace"):
                errs.append(f"{where}: a letter label takes a point, not a trace")
        elif role == "boundary":
            if not lb.get("from") or not lb.get("to"):
                errs.append(f"{where}: a boundary stretch needs its from and to letters")
            if not lb.get("trace") and not lb.get("skipped"):
                errs.append(f"{where}: a boundary stretch needs a trace or skipped: true")
            if lb.get("skipped") and lb.get("trace"):
                errs.append(f"{where}: a boundary stretch is drawn or skipped, not both")
        else:
            if lb.get("place"):
                if lb["place"] not in gaz:
                    errs.append(f"{where}: place {lb['place']!r} is not in the gazetteer")
            elif lb.get("cemetery"):
                if lb["cemetery"] not in cems:
                    errs.append(f"{where}: cemetery {lb['cemetery']!r} is not one of the survey's cemeteries")
            elif not lb.get("new_place"):
                errs.append(f"{where}: neither a place, a cemetery nor a new_place")
            if lb.get("feature") and not lb.get("place"):
                errs.append(f"{where}: a feature needs the gazetteer place it stands by")
            if lb.get("shows") in LEGACY_SHOWS:
                lb["shows"] = LEGACY_SHOWS[lb["shows"]]
            if lb.get("cemetery") and lb.get("shows") == "other":
                lb["shows"] = "cemetery"    # saved while the list had no Cemetery type
            if lb.get("shows") not in SHOWS:
                errs.append(f"{where}: shows {lb.get('shows')!r} is not one of {sorted(SHOWS)}")
        for name in ("point", "trace"):
            v = lb.get(name)
            if v is None:
                continue
            pts = [v] if name == "point" else v
            for p in pts:
                if (not isinstance(p, (list, tuple)) or len(p) != 2
                        or not all(isinstance(c, (int, float)) for c in p)):
                    errs.append(f"{where}: bad {name} {p!r}")
                    break
                if not (0 <= p[0] <= m["width"] and 0 <= p[1] <= m["height"]):
                    errs.append(f"{where}: {name} point {p!r} lies outside the image")
                    break
        if lb.get("trace") is not None and len(lb["trace"]) < 2:
            errs.append(f"{where}: a trace needs at least 2 points")
        if (lb.get("trace") and not isinstance(lb.get("height"), (int, float))
                and role == "place"):
            errs.append(f"{where}: a trace needs a band height")
    return errs


def load_image(path):
    im = pyvips.Image.new_from_file(path, access="random")
    if im.hasalpha():
        im = im.flatten(background=WHITE)
    if im.bands == 1:
        im = im.bandjoin([im, im])
    return im


class TileImage:
    """The map read from its scale-1 IIIF tiles, addressed in the original's pixels.

    It answers what the two crop functions ask of an image: width, height and
    crop().  What lies outside the tiled part (a cropped map) is white."""

    SIZE = 512

    def __init__(self, m):
        self.dir = maps_repo(m["key"]) / m["key"]
        info = self.dir / "info.json"
        if not info.is_file():
            die(f"neither the original of '{m['key']}' nor its tiles ({self.dir}) are here")
        self.width, self.height = m["width"], m["height"]
        c = m.get("crop") or [0, 0, self.width, self.height]
        self.x0, self.y0, self.tw, self.th = c
        meta = json.loads(info.read_text(encoding="utf-8"))
        if (meta["width"], meta["height"]) != (self.tw, self.th):
            die(f"the tiles of '{m['key']}' are {meta['width']} x {meta['height']}, "
                f"maps.yml gives {self.tw} x {self.th}")

    def crop(self, left, top, width, height):
        out = pyvips.Image.black(width, height, bands=3).new_from_image(WHITE).copy(interpretation="srgb")
        s = self.SIZE
        l, t = left - self.x0, top - self.y0    # in the tiled image's pixels
        for ty in range(max(0, t) // s * s, min(self.th, t + height), s):
            for tx in range(max(0, l) // s * s, min(self.tw, l + width), s):
                w, h = min(s, self.tw - tx), min(s, self.th - ty)
                path = self.dir / f"{tx},{ty},{w},{h}" / f"{w},{h}" / "0" / "default.jpg"
                if not path.is_file():
                    die(f"missing tile {path}")
                tile = load_image(str(path))
                out = out.insert(tile, tx - l, ty - t)
        return out.copy_memory()


def rotate_xy(p, theta):
    """Rotate vector p so that a vector at angle theta (image coords, y down) points +x."""
    c, s = math.cos(theta), math.sin(theta)
    return (c * p[0] + s * p[1], -s * p[0] + c * p[1])


def split_lines(trace, breaks=None):
    """Split a trace into the lines of a name written on several lines.

    A new line starts at trace[i] for each i in `breaks` (the labelling page's
    key L).  With no breaks given, segment k (trace[k] -> trace[k+1]) is a jump
    to the next line when it runs against the first segment:
    dot(seg_k, seg_0) < 0.  Curved lettering never bends 90 degrees between two
    clicks; a return to the start of the next line always does.  The page's
    JavaScript (splitLines in label_page.py) mirrors this exactly.
    """
    n = len(trace)
    if n == 0:
        return []
    if breaks:
        starts = sorted({int(i) for i in breaks if 0 < int(i) < n})
    else:
        starts = []
        if n > 2:
            sx, sy = trace[1][0] - trace[0][0], trace[1][1] - trace[0][1]
            for k in range(1, n - 1):
                dx, dy = trace[k + 1][0] - trace[k][0], trace[k + 1][1] - trace[k][1]
                if dx * sx + dy * sy < 0:
                    starts.append(k + 1)
    lines, prev = [], 0
    for s in starts + [n]:
        lines.append([list(p) for p in trace[prev:s]])
        prev = s
    return lines


def crop_trace(im, trace, height, breaks=None):
    """The lettering along `trace`, straightened so that it reads left to right.

    The reading direction is that of the first line (first point to its last);
    the crop covers all lines.  `trace` is the baseline of the lettering: the
    letters stand `height` above it, descenders reach 0.35 * height below."""
    pts = np.array(trace, float)
    pad = height * 2 + 10
    l = max(0, int(math.floor(pts[:, 0].min() - pad)))
    t = max(0, int(math.floor(pts[:, 1].min() - pad)))
    r = min(im.width, int(math.ceil(pts[:, 0].max() + pad)))
    b = min(im.height, int(math.ceil(pts[:, 1].max() + pad)))
    piece = im.crop(l, t, r - l, b - t)
    local = pts - [l, t]
    first = split_lines(trace, breaks)[0]
    if len(first) >= 2:
        d = np.array(first[-1], float) - np.array(first[0], float)
    elif len(pts) >= 2:
        d = pts[1] - pts[0]
    else:
        d = np.zeros(2)
    theta = math.atan2(d[1], d[0])
    rot = np.array([rotate_xy(p, theta) for p in local])
    x0, x1 = rot[:, 0].min() - height * 0.5, rot[:, 0].max() + height * 0.5
    # in the rotated image "up" is -y: the letters above the baseline, descenders below
    y0 = rot[:, 1].min() - height - 0.15 * height
    y1 = rot[:, 1].max() + 0.35 * height + 0.1 * height
    w, h = max(1, int(round(x1 - x0))), max(1, int(round(y1 - y0)))
    c, s = math.cos(theta), math.sin(theta)
    # output = R * input - (x0, y0), with R = [[c, s], [-s, c]]; the rotation and
    # the second crop are one affine step, so the sign is set here, not by a rotate call
    return piece.affine([c, s, -s, c], odx=-x0, ody=-y0, oarea=[0, 0, w, h],
                        interpolate=pyvips.Interpolate.new("bicubic"), background=WHITE)


def crop_point(im, point, view_rotation, size=400):
    half = size // 2
    l = int(min(max(0, round(point[0]) - half), max(0, im.width - size)))
    t = int(min(max(0, round(point[1]) - half), max(0, im.height - size)))
    piece = im.crop(l, t, min(size, im.width - l), min(size, im.height - t))
    rot = (view_rotation or 0) % 360
    angle = {0: "d0", 90: "d90", 180: "d180", 270: "d270"}.get(rot)
    if angle is None:
        die(f"view_rotation {view_rotation} is not a multiple of 90")
    return piece.rot(angle)


def shrink(im):
    scale = min(1.0, MAX_W / im.width, MAX_H / im.height)
    return im.resize(scale, kernel="lanczos3") if scale < 1 else im


def main():
    utf8_stdout()
    if len(sys.argv) != 3:
        die("usage: import_labels.py <key> <saved.json>")
    key, saved = sys.argv[1], Path(sys.argv[2])
    m = load_map(key, check_file=False)
    from_tiles = not Path(m.get("original") or "").is_file()
    if not from_tiles:
        m = load_map(key)
    gaz = load_gazetteer()
    data = json.loads(saved.read_text(encoding="utf-8"))
    cems = {c['slug'] for c in (read_yaml(ROOT / 'site' / '_data' / 'cemeteries_list.yml') or [])}
    # maps/<key>/links.yml: which place a label is, where the editor has since
    # ruled otherwise than the saved file says ({label id: gazetteer slug}).
    ruled = ROOT / "maps" / key / "links.yml"
    if ruled.is_file():
        links = read_yaml(ruled) or {}
        for lb in data.get("labels") or []:
            if lb.get("id") in links:
                lb["place"], lb["new_place"] = links[lb["id"]], None
    errs = validate(m, data, gaz, cems)
    if errs:
        die("the saved file has problems:\n  - " + "\n  - ".join(errs))
    old_path = map_dir(key) / "labels.yml"
    old_printed = {l["id"]: l.get("printed") for l in ((read_yaml(old_path) or {}).get("labels") or [])} \
        if old_path.is_file() else {}
    labels = []
    for src in data["labels"]:
        lb = {f: src.get(f) for f in FIELDS}
        if lb.get("form") == "-" and (lb.get("role") or "place") == "place":
            # a symbol with no lettering beside it (the editor, 2026-12-18): a point only, no baseline, no band
            lb["trace"], lb["height"] = None, None
        if not lb.get("feature"):
            del lb["feature"]    # only a feature of a place (a manor house, folwark...) carries the key
        if "printed" in src:
            printed = bool(src["printed"])
        else:                                   # a page older than the field: the file's own value, else the form's words
            printed = bool(old_printed.get(src.get("id"))) or (
                bool(src.get("place")) and not src.get("feature") and printed_designation(src.get("form"), (gaz.get(src.get("place")) or {}).get("heading")))
        if printed:
            lb["printed"] = True
        else:
            del lb["printed"]    # only a label whose map prints the kind of place carries the key
        if lb["cemetery"] is None:
            del lb["cemetery"]    # only a label that marks a cemetery of the survey carries the key
        if src.get("breaks"):
            lb["breaks"] = Flow(int(i) for i in src["breaks"])
        labels.append(lb)
    for lb in labels:
        if lb["point"] is not None:
            lb["point"] = Flow(int(round(c)) for c in lb["point"])
        if lb["trace"] is not None:
            lb["trace"] = [Flow(int(round(c)) for c in p) for p in lb["trace"]]
        if lb["height"] is not None:
            lb["height"] = int(round(lb["height"]))

    header = (f"# The editor's marks on the map {key}, from the labelling page, imported from\n"
              f"# {saved.name} on {date.today().isoformat()} by pipeline/maps/import_labels.py.\n"
              f"# The saved file is the editor's and wins; marks are in the pixels of the\n"
              f"# original image (reference/maps.yml). Docs: docs/MAPS_PLAN.md, sections 3-4.\n")
    lpath = map_dir(key) / "labels.yml"
    before = {l["id"]: l for l in (read_yaml(lpath) or {}).get("labels") or []} if lpath.is_file() else {}

    # What a session added to labels.yml beside the page's fields (the OCR's
    # form_standard and form_map_conf on the Russian road map) is not in the
    # saved file: keep it while the form it belongs to stands.
    for lb in labels:
        old = before.get(lb["id"])
        if old and old.get("form") == lb.get("form"):
            lb.update({k: v for k, v in old.items() if k not in FIELDS and k not in lb and k != "breaks"})

    # A new_place a session has since given a gazetteer entry stays linked,
    # though the saved file (or an older browser copy) still says new_place.
    for lb in labels:
        old = before.get(lb["id"])
        if old and old.get("place") and lb.get("new_place") and not lb.get("place"):
            lb["place"], lb["new_place"] = old["place"], None

    def geometry(l):
        return (l.get("point"), l.get("trace"), l.get("height"), l.get("breaks"))

    # notes a session wrote under the standard header stay with the file
    last = "sections 3-4.\n"
    old_header = header_of(lpath) if lpath.is_file() else ""
    if last in old_header:
        header += "".join(l for l in old_header.split(last, 1)[1].splitlines(True) if l.startswith("#"))

    dump_yaml(lpath,
              {"map": key, "width": m["width"], "height": m["height"],
               "saved": data.get("saved"), "labels": labels}, header)
    # a plain label typed village follows its place's kind (align_types.py, the editor, 2026-12-17)
    from align_types import align
    for lid, place, was, now in align(key, write=True):
        print(f"  TYPE {lid}: {place} {was} -> {now} (the place's kind)")

    im = TileImage(m) if from_tiles else load_image(m["original"])
    if from_tiles:
        print("  the original is not here: new and moved marks are cut from the tiles")
    cdir = ROOT / "site" / "assets" / "maps" / "crops" / key
    cdir.mkdir(parents=True, exist_ok=True)
    made = 0
    for lb in labels:
        if lb.get("role") == "boundary":
            continue    # a boundary line is not lettering: no crop
        out = cdir / f"{lb['id']}.jpg"
        old = before.get(lb["id"])
        if from_tiles and old and out.is_file() and geometry(old) == geometry(lb):
            continue
        if lb["trace"]:
            c = crop_trace(im, lb["trace"], lb["height"], lb.get("breaks"))
        elif lb["point"]:
            c = crop_point(im, lb["point"], m.get("view_rotation"))
        else:
            continue
        c = shrink(c)
        c.write_to_file(str(out), Q=85)
        made += 1
        print(f"  crop {lb['id']}: {c.width} x {c.height}, {out.stat().st_size} bytes")
    print(f"{len(labels)} labels, {made} crops -> {cdir}")
    diffs, news = [], []
    # A second import of the same map: unlink the labels the editor has since
    # deleted, and reuse the item already linked to a label (never add a second).
    ids = {lb["id"] for lb in labels}
    for path in sorted(GAZETTEER_DIR.glob("*.yml")):
        g = read_yaml(path)
        stale = [i for i in g.get("maps") or [] if i.get("map") == key and i.get("label") and i["label"] not in ids]
        if stale:
            for i in stale:
                diffs.append(f"{i['label']}: no longer marked; unlinked from {g.get('slug')}")
                del i["label"]
            # an item of a feature has no meaning without its label: it goes with it
            g["maps"] = [i for i in g["maps"] if not (i.get("feature") and not i.get("label") and i.get("map") == key)]
            dump_yaml(path, g, header_of(path))
    for lb in labels:
        if lb.get("role") in ("letter", "boundary", "windmill"):
            continue    # letters and stretches belong to the boundary walk, windmills to no place
        if lb["new_place"] and not lb["place"] and not lb.get("cemetery"):
            news.append(f"{lb['id']}: new place {lb['new_place']!r} (form {lb['form']!r})")
        if not lb["place"]:
            continue
        path = GAZETTEER_DIR / f"{lb['place']}.yml"
        if not path.is_file():
            die(f"no gazetteer file {path}")
        g = read_yaml(path)
        items = g.setdefault("maps", [])
        item = next((i for i in items if i.get("map") == key and i.get("label") == lb["id"]), None)
        if item is None and not lb.get("feature"):
            item = next((i for i in items if i.get("map") == key and not i.get("label") and not i.get("absent") and not i.get("feature")), None)
        if item is None:
            item = {"map": key, "form": lb["form"], "note": None}
            items.append(item)
            diffs.append(f"{lb['id']}: {lb['place']} had no item for {key}; one added with form {lb['form']!r}")
        elif item.get("form") != lb["form"]:
            diffs.append(f"{lb['id']}: {lb['place']}: gazetteer form {item.get('form')!r}, typed {lb['form']!r}")
        item["label"] = lb["id"]
        if lb.get("feature"):
            item["feature"] = lb["shows"]    # what the map shows beside the place (the place page's "Features")
        else:
            item.pop("feature", None)
        dump_yaml(path, g, header_of(path))
    print(f"gazetteer updated for {sum(1 for l in labels if l['place'])} labels")
    for line in diffs + news:
        print("  REPORT " + line)


if __name__ == "__main__":
    main()
