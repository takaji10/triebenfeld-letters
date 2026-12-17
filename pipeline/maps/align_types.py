"""Make a plain label's type follow its place's kind (the editor, 2026-12-17).

    python pipeline/maps/align_types.py            # every map: list what would change
    python pipeline/maps/align_types.py --write    # and change it
    python pipeline/maps/align_types.py <key> ...  # only these maps

The maps print names, not "village" or "hamlet": for a name printed plain, the type is the editor's own
designation, which belongs to the place (its gazetteer kind, checked against OpenStreetMap), not to each
map. So a label typed **village** or **hamlet** (both came from OpenStreetMap, one time, or from habit) whose
place's kind says otherwise is retyped to the kind: village, hamlet (isolated dwellings too), settlement
(osada) or town. Nothing else is touched: a label with a printed designation (Kol., Hol., Fol.,
Kar. ...), a feature, and any label typed otherwise (a folwark, a colony, an Olęder settlement, a mill ...)
are the maps' own claims or the editor's outliers and stay. import_labels.py runs this for the map it
imports.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import GAZETTEER_DIR, ROOT, expand_abbr, read_yaml, utf8_stdout

OLEDER = re.compile(r"Ol[ęe]dry|Ol[ęe]der|Holend|Hollend|Олендр|Голендр", re.I)
TARGET = {"village": "village", "hamlet": "hamlet", "isolated-dwellings": "hamlet", "settlement": "settlement",
          "town": "town"}
PLAIN = ("village", "hamlet")    # the types the editor gave plain names, from OpenStreetMap or by habit


def gazetteer_kinds():
    kinds = {}
    for p in Path(GAZETTEER_DIR).glob("*.yml"):
        g = read_yaml(p) or {}
        if g.get("slug"):
            kinds[g["slug"]] = g.get("kind")
    return kinds


def align(key, write=False, kinds=None):
    """The changes for map `key` as (label id, place, old, new); written if `write`."""
    kinds = kinds or gazetteer_kinds()
    path = ROOT / "maps" / key / "labels.yml"
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    changes = []
    for lb in (read_yaml(path) or {}).get("labels") or []:
        old = lb.get("shows")
        if old not in PLAIN or lb.get("feature") or not lb.get("place"):
            continue
        form = lb.get("form") or ""
        if lb.get("printed"):              # the editor or the form says the map prints the kind
            continue
        if expand_abbr(form) != form:      # a printed designation: the map's own word
            continue
        if OLEDER.search(form):            # "Stara Huta Olędry": the name itself says Olęder settlement
            continue
        new = TARGET.get(kinds.get(lb["place"]))
        if not new or new == old:
            continue
        changes.append((lb["id"], lb["place"], old, new))
        if write:
            a = text.index(f"- id: {lb['id']}\n")
            b = text.find("\n- id:", a + 1)
            b = len(text) if b < 0 else b
            blk, n = re.subn(rf"(?m)^  shows: {old}$", f"  shows: {new}", text[a:b], count=1)
            if n != 1:
                raise SystemExit(f"{key}: could not retype {lb['id']}")
            text = text[:a] + blk + text[b:]
    if write and changes:
        path.write_text(text, encoding="utf-8", newline="\n")
    return changes


def main():
    utf8_stdout()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    write = "--write" in sys.argv
    keys = args or sorted(p.parent.name for p in (ROOT / "maps").glob("*/labels.yml"))
    kinds = gazetteer_kinds()
    total = 0
    for key in keys:
        for lid, place, old, new in align(key, write, kinds):
            print(f"  {lid}: {place}: {old} -> {new}")
            total += 1
    print(f"{total} label(s) {'retyped' if write else 'would be retyped (run with --write)'}")


if __name__ == "__main__":
    main()
