"""Shared helpers for the map scripts (docs/MAPS_PLAN.md)."""
import io
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MAPS_REPO = Path(os.environ.get("TRIEBENFELD_MAPS", ROOT.parent / "triebenfeld-maps"))
TILE_BASE = "https://takaji10.github.io/triebenfeld-maps"
MAPS_YML = ROOT / "reference" / "maps.yml"
GAZETTEER_DIR = ROOT / "reference" / "gazetteer"

# The first tile repository holds 986 MB, near GitHub Pages' 1 GB; maps added
# from 2026-12-15 (the editor's word) go to a second repository, named by
# `tiles_repo:` in the map's register entry (default "triebenfeld-maps").
# A repository's folder is beside this one, or where the environment variable
# TRIEBENFELD_MAPS (first) / TRIEBENFELD_MAPS_2 (second) points.
DEFAULT_TILES_REPO = "triebenfeld-maps"
_REPO_ENV = {"triebenfeld-maps": "TRIEBENFELD_MAPS", "triebenfeld-maps-2": "TRIEBENFELD_MAPS_2"}


def tiles_repo_name(key):
    """The name of the tile repository that holds map `key`."""
    with open(MAPS_YML, encoding="utf-8") as f:
        entry = (yaml.safe_load(f).get("maps") or {}).get(key) or {}
    return entry.get("tiles_repo") or DEFAULT_TILES_REPO


def maps_repo(key):
    """The local folder of the tile repository that holds map `key`."""
    name = tiles_repo_name(key)
    if name == DEFAULT_TILES_REPO:
        return MAPS_REPO
    return Path(os.environ.get(_REPO_ENV.get(name, ""), "") or ROOT.parent / name)


def tile_base(key):
    """The published address (no trailing slash) of the repository that holds `key`."""
    return "https://takaji10.github.io/" + tiles_repo_name(key)


def utf8_stdout():
    if not isinstance(sys.stdout, io.TextIOWrapper) or sys.stdout.encoding.lower() != "utf-8":
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


def die(msg):
    print("STOP: " + msg)
    sys.exit(1)


class Flow(list):
    """A list dumped in flow style: [1, 2] on one line (points, traces)."""


yaml.SafeDumper.add_representer(
    Flow, lambda d, v: d.represent_sequence("tag:yaml.org,2002:seq", list(v), flow_style=True))


def read_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def header_of(path):
    """The leading comment lines of a file (with their newlines), or ''."""
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or (not line.strip() and out):
                out.append(line)
            else:
                break
    return "".join(out)


def dump_yaml(path, data, header=""):
    """Write data as YAML under a comment header, UTF-8, LF."""
    if header and not header.endswith("\n"):
        header += "\n"
    body = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=1000,
                          default_flow_style=False)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + body)


def image_size(path):
    import pyvips
    im = pyvips.Image.new_from_file(str(path))  # header only until pixels are read
    return im.width, im.height


def load_map(key, check_file=True):
    maps = read_yaml(MAPS_YML)["maps"]
    if key not in maps:
        die(f"map '{key}' is not in reference/maps.yml (known: {', '.join(maps)})")
    m = dict(maps[key])
    m["key"] = key
    # A map whose MapWarper points live in another image than the original
    # (the mosaic of Pełzucki 1896, georeferenced on its sheet 4): the size
    # checked against MapWarper's is that image's, named `mapwarper_image`
    # with the mapping `mapwarper_fit: [scale, tx, ty]` into the original's
    # pixels.
    # A caller that does not need the files (check_file False: the georeference
    # fit, a crop from the tiles) must run on a machine without the originals.
    if m.get("mapwarper_image") and (check_file or Path(m["mapwarper_image"]).is_file()):
        if not Path(m["mapwarper_image"]).is_file():
            die(f"the mapwarper_image of '{key}' is not there: {m['mapwarper_image']}")
        w, h = image_size(m["mapwarper_image"])
        m["mapwarper_width"], m["mapwarper_height"] = w, h
        if not m.get("mapwarper_fit"):
            die(f"map '{key}' has a mapwarper_image but no mapwarper_fit in maps.yml")
    else:
        m["mapwarper_width"], m["mapwarper_height"] = m.get("width"), m.get("height")
    if check_file:
        orig = m.get("original")
        if not orig:
            die(f"map '{key}' has no `original` in reference/maps.yml")
        if not Path(orig).is_file():
            die(f"the original of '{key}' is not there: {orig}")
        w, h = image_size(orig)
        if (w, h) != (m.get("width"), m.get("height")):
            die(f"'{key}': the file is {w} x {h} but maps.yml says "
                f"{m.get('width')} x {m.get('height')}")
    return m


def load_gazetteer():
    out = {}
    for p in sorted(GAZETTEER_DIR.glob("*.yml")):
        # A gazetteer file that does not parse stops the run: skipping it would
        # silently drop a place from the page and from the import.
        try:
            d = read_yaml(p)
        except yaml.YAMLError as e:
            sys.exit(f"{p.name} does not parse: {str(e).splitlines()[-1]}")
        if isinstance(d, dict) and d.get("slug"):
            out[d["slug"]] = d
    return out


def map_dir(key):
    d = ROOT / "maps" / key
    d.mkdir(parents=True, exist_ok=True)
    return d


_ABBR = None


def abbreviation_rules():
    """The rules of reference/map_abbreviations.yml: (compiled pattern, expansion, glossary id)."""
    global _ABBR
    if _ABBR is None:
        data = read_yaml(ROOT / "reference" / "map_abbreviations.yml")
        _ABBR = [(re.compile(r["pattern"]), r["expand"], r.get("gloss")) for r in data["rules"]]
    return _ABBR


_PRINTED_WORD = re.compile(
    r"(?:^|\s)(?:Hol|Chol|Kol|Fol|Vw|Kar|Hut)\.?(?=\s|$)|(?:^|\s)(?:Gut|Osada|Folwark|Holendry|Cholendry|Olędry|"
    r"Haulanderei|Hauländerei|Kolonia|Kolonja|Kolonie|Gajówka|Господскій)(?=\s|$)|(?:^|\s)(?:Ф|Хол|Кол|Колон)\.|"
    r"Колонія|Олендры|Голендры|Хутор")


def printed_designation(form, heading=None):
    """True if the form carries a designation the map prints with the name (Kol., Hol., Osada, Folwark,
    Kolonia, Колонія...): the map's own word for the kind of place, as against a plain name
    (the editor, 2026-12-17). An approximation of the editor's eye: they can set it on the label."""
    if not form:
        return False
    if heading:      # a word that is part of the place's own name (Wrąbczynkowskie Holendry) is no designation
        own = {w.lower() for w in re.findall(r"\w+", heading)}
        form = " ".join(w for w in form.split() if re.sub(r"\W", "", w).lower() not in own)
        if not form:
            return False
    return expand_abbr(form) != form or bool(_PRINTED_WORD.search(form))


def expand_abbr(form):
    """A form as a place page shows it: the abbreviation at its start written out in square
    brackets right after it ("Kol. [Kolonia] Adelów"), as the gazetteer does for "Ml. [Młyn]"
    (the editor, 2026-12-16). A form that already has its bracket is left alone."""
    if not form:
        return form
    for pat, exp, _g in abbreviation_rules():
        m = pat.match(form)
        if m:
            rest = form[m.end():]
            if rest.lstrip().startswith("["):
                return form
            return form[:m.end()] + " [" + exp + "]" + rest
    return form
