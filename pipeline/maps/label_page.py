#!/usr/bin/env python3
"""The labelling page for a map: where the editor marks place names on it.

    python pipeline/maps/label_page.py lukom1766

Writes review/maps/<key>/index.html (review/ is not in the repository) and
copies the vendored OpenSeadragon to review/maps/vendor/openseadragon.min.js.
The page is one self-contained HTML file; its data (the map, the gazetteer's
"to find" list for this map, every place, and any labels already made) is
embedded as JSON. It can be served locally:

    python -m http.server 8765 --directory review/maps
    http://localhost:8765/<key>/

or opened straight from disk, offline (review/maps/index.html, then a map):
opened as file://, the page takes its tiles from the local triebenfeld-maps
folder (common.MAPS_REPO), whose info.json is embedded at build time with its
id pointed at that folder. Remake the page if that folder moves.

The work is kept in the browser's localStorage as the editor goes
("maplabels:<key>"); "Save" downloads labels_<key>_<date>.json, the file
pipeline/maps/import_labels.py brings in. Like pipeline/intake/fold_page.py,
this is the one page for the job: do not build another.

Saved format (fixed; import_labels.py reads it):
  {"map", "width", "height", "saved",
   "labels": [{"id", "place", "cemetery", "new_place", "form", "point", "trace",
               "height", "shows", "note", ["breaks"]}]}
all coordinates integers in the ORIGINAL image's pixels (for a map with a
`crop` in reference/maps.yml, the offsets of the crop are added on the way
in and subtracted on the way out; the tiles show the cropped image, the
saved file the original). "trace" runs along the
BASELINE of the lettering (the line the letters stand on); "height" is the
letters' height above that baseline in image pixels ("up" is the left-hand
perpendicular of each line's reading direction, (dy, -dx) in y-down pixels);
descenders are allowed 0.35 * height below it. "breaks" (only when
non-empty) lists the indices into "trace" where a new line of a name written
on several lines starts; without it the lines are found by the rule in
import_labels.split_lines (which the page's splitLines mirrors).
"""
import json
from datetime import datetime
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import maps_repo  # noqa: E402  (the triebenfeld-maps folder)
VENDOR = ROOT / "pipeline" / "maps" / "vendor" / "openseadragon" / "openseadragon.min.js"


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_data(key):
    maps = load_yaml(ROOT / "reference" / "maps.yml")["maps"]
    if key not in maps:
        sys.exit("No map %r in reference/maps.yml" % key)
    m = maps[key]
    for need in ("width", "height", "tiles"):
        if not m.get(need):
            sys.exit("Map %r has no %s in reference/maps.yml" % (key, need))
    mapinfo = {
        "key": key,
        "title": m.get("title_en") or m.get("title") or key,
        "cited_as": m.get("cited_as") or key,
        "width": m["width"],
        "height": m["height"],
        "view_rotation": m.get("view_rotation") or 0,
        "tiles": m["tiles"],
        # The tiles show the crop (tiles.py); the labels are stored in the
        # original's pixels. The page converts at its two edges (s2i, i2s).
        "crop": m.get("crop"),
    }
    # Offline (the editor's word, 2026-12-05): the page also works opened
    # straight from disk (file://), with no server and no internet. A browser
    # will not fetch info.json from disk, so its contents are embedded here,
    # its id turned to the tiles in the local triebenfeld-maps folder.
    info = maps_repo(key) / key / "info.json"
    if info.exists():
        li = json.loads(info.read_text(encoding="utf-8"))
        li["id"] = (maps_repo(key) / key).resolve().as_uri()
        li.pop("@id", None)
        mapinfo["local_info"] = li
    else:
        print("Note: no %s; the page works only online." % info)
    find, places = [], []
    for p in sorted((ROOT / "reference" / "gazetteer").glob("*.yml")):
        g = load_yaml(p) or {}
        slug = g.get("slug") or p.stem
        heading = g.get("heading") or slug
        forms = []
        for n in g.get("names") or []:
            f = (n or {}).get("form")
            if f and f not in forms:
                forms.append(f)
        for a in g.get("aliases") or []:
            if a and a not in forms:
                forms.append(a)
        # A place can have had several kinds over time (an Olęder settlement
        # that became a village): `kind` is the main one, the optional `kinds:`
        # list (each {kind, from, until, note}) the others (editor, 2026-12-09).
        # A "locale" says what it is only in `kind_text` (an apiary, a forester's
        # house): the label's type is taken from that, not left "unknown".
        kind = g.get("kind")
        if kind == "locale":
            kind = {"Apiary": "apiary", "Forester's house": "foresters-house",
                    "Forester's district office": "foresters-house"}.get(g.get("kind_text"), kind)
        kinds = [kind] + [(k or {}).get("kind") for k in g.get("kinds") or []]
        kinds = [k for i, k in enumerate(kinds) if k and k not in kinds[:i]]
        places.append({"slug": slug, "heading": heading, "forms": forms,
                       "kind": kind, "kinds": kinds})
        for it in g.get("maps") or []:
            # absent: true records that the entry says the place is NOT on
            # this map (Myszakówek on Łukom 1766): nothing to find.
            if (it or {}).get("map") == key and not it.get("absent") and not it.get("feature"):
                find.append({"place": slug, "heading": heading,
                             "form": it.get("form"), "note": it.get("note")})
    # The editor's ten cemeteries (site/_data/cemeteries_list.yml) are offered
    # beside the gazetteer's places (2026-12-02): they are not gazetteer entries,
    # so a label that marks one carries `cemetery: <slug>` and no `place`.
    # (2026-12-16, the editor: the cemeteries are sections of their places' pages, no places of their own: a
    # cemetery is marked as a feature of its place, type Cemetery; none is offered here any more)
    cemeteries = []
    labels = []
    lp = ROOT / "maps" / key / "labels.yml"
    if lp.exists():
        d = load_yaml(lp)
        if isinstance(d, dict):
            d = d.get("labels")
        labels = d or []
    # The boundary walk (the stamped letters of the adjoining-lands list),
    # where the map's texts carry one: the pairs in list order with their
    # descriptions, the letters in first-occurrence order. The page's
    # "Boundary walk" buttons are shown only where this exists.
    boundary = None
    tp = ROOT / "maps" / key / "texts.yml"
    if tp.exists():
        t = load_yaml(tp) or {}
        for b in t.get("blocks") or []:
            if b.get("id") != "adjoining-lands" or not b.get("rows"):
                continue
            pairs, letters = [], []
            for r in b["rows"]:
                if r.get("section") or r.get("group") or not r.get("n"):
                    continue
                pairs.append({"n": str(r["n"]), "from": r.get("from"),
                              "to": r.get("to"),
                              "desc": r.get("en") or r.get("ru") or ""})
                for L in (r.get("from"), r.get("to")):
                    if L and L not in letters:
                        letters.append(L)
            boundary = {"letters": letters, "pairs": pairs}
    return {"map": mapinfo, "find": find, "places": places, "cemeteries": cemeteries, "labels": labels,
            "boundary": boundary}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    write_page(sys.argv[1])
    print("To open it, offline: review/maps/index.html from disk; or served:")
    print("  python -m http.server 8765 --directory review/maps")
    print("  http://localhost:8765/%s/" % sys.argv[1])


def write_page(key):
    data = build_data(key)
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("/*DATA*/null", blob).replace("%%TITLE%%", data["map"]["cited_as"]).replace("%%BUILT%%", datetime.now().strftime("%Y-%m-%d %H:%M"))
    out = ROOT / "review" / "maps" / key
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "index.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    vend = ROOT / "review" / "maps" / "vendor"
    vend.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(VENDOR, vend / "openseadragon.min.js")
    print("Wrote", out / "index.html", "(%d to find, %d places, %d labels)" % (
        len(data["find"]), len(data["places"]), len(data["labels"])))


TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Label the map: %%TITLE%%</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;font:14px/1.4 system-ui,Segoe UI,Arial,sans-serif;color:#222;background:#fff}
#panel{position:absolute;left:0;top:0;bottom:0;width:320px;overflow-y:auto;padding:10px;background:#f6f4ef;border-right:1px solid #bbb}
#viewer{position:absolute;left:320px;right:0;top:0;bottom:0;background:#333}
#overlay{position:absolute;left:320px;top:0;pointer-events:none;z-index:5}
h1{font-size:16px;margin:0 0 2px}
h2{font-size:13px;margin:12px 0 4px;text-transform:uppercase;letter-spacing:.04em;color:#555}
.sub{color:#666;font-size:12px;margin-bottom:6px}
button{font:inherit;padding:3px 8px;margin:2px 2px 2px 0;border:1px solid #999;background:#fff;border-radius:3px;cursor:pointer}
button:hover{background:#eee}
button.on{background:#c0392b;color:#fff;border-color:#c0392b}
#b-mill.on,#b-mill.on:hover{background:#0a3d91;color:#fff;border-color:#0a3d91;font-weight:600}
button.danger{color:#a00}
button.create{background:#c0392b;color:#fff;border-color:#c0392b;font-weight:600}
button.create:disabled{opacity:.4;cursor:default}
input,select{font:inherit;width:100%;padding:3px 5px;border:1px solid #999;border-radius:3px;margin:1px 0 4px}
label.f{display:block;font-size:12px;color:#555}
input[type=checkbox]{width:auto;margin:0;flex:none}
label.featrow{display:flex;align-items:center;justify-content:flex-start;gap:6px;margin:6px 0 4px;text-align:left}
#f-place{margin-bottom:6px}
#f-placeinfo{margin:2px 0 10px}
#status{margin:8px 0;padding:6px 8px;background:#fff8d8;border:1px solid #d9c96a;border-radius:3px;min-height:34px}
#counter{font-weight:600}
ul.items{list-style:none;margin:0;padding:0}
ul.items li{padding:3px 6px;border-radius:3px;cursor:pointer;border:1px solid transparent}
ul.items li:hover{background:#ebe7dc}
ul.items li.done{color:#888}
ul.items li.done .t:before{content:"\2713  "}
ul.items li.sel{background:#fff;border-color:#c0392b}
ul.items .h{font-size:12px;color:#777}
details{margin:6px 0;font-size:13px}
details summary{cursor:pointer;font-weight:600}
details p{margin:4px 0}
kbd{background:#fff;border:1px solid #bbb;border-radius:3px;padding:0 4px;font-size:12px}
#work{margin-top:10px;padding:8px;background:#fff;border:1px solid #bbb;border-radius:4px}
#work .step{font-weight:600;margin-bottom:4px}
.shows button{display:inline-block}
.small{font-size:12px;color:#666}
#add{margin:8px 0 2px}
#add #b-new{margin:0}
#bwrap{margin-top:10px}
#bwrap ul.items{margin:2px 0 6px}
#bwrap .t{font-weight:600}
</style></head><body>
<div id="panel">
  <h1>Label the map: <span id="mtitle"></span></h1>
  <div class="sub" id="msub"></div>
  <div class="sub">Page built %%BUILT%% (if this is not the latest time, reload with Ctrl+F5)</div>
  <div><button id="b-turn">Turn 180&deg;</button><button id="b-save">Save</button><button id="b-load">Load</button><button id="b-reset" class="danger">Start from the saved file</button></div>
  <input type="file" id="fileinput" accept=".json,application/json" style="display:none">
  <details id="help"><summary>How to use this page</summary>
    <p><b>1.</b> Click the place's symbol on the map (a quick click; dragging still moves the map). <kbd>N</kbd> means the map has no symbol there.</p>
    <p><b>2.</b> Trace along the baseline of the letters (the line they stand on), in reading order: click its start, each bend, and double-click its end (or press <kbd>Enter</kbd>). The band covers the letters above it and a little below for descenders; <kbd>[</kbd> and <kbd>]</kbd> make it taller or shorter. <kbd>Backspace</kbd> removes the last point; <kbd>S</kbd> skips the trace. <b>A place with a symbol but no lettering</b> (nothing to trace): after clicking its symbol press <b>Submit</b> beside Cancel; the label is made from the point alone, with the type from the gazetteer (or unsure; change it afterwards with Save changes). The picture of the name is cut along the band, so make it reach the tops of the letters, flourishes included. A finished label's band is changed the same way: select it, press <kbd>[</kbd> or <kbd>]</kbd>, then <b>Save changes</b>.</p>
    <p>Trace each name in the order you read it, even when it is upside down; that is what makes its picture come out upright.</p>
    <p>A name on two lines: trace the first line, then click the start of the second and go on; or press <kbd>L</kbd> before clicking the second line's start.</p>
    <p><b>3.</b> After the trace the page pauses with no field selected, so <kbd>[</kbd> and <kbd>]</kbd> still change the height of the band. Check the band, click into <b>Form as written on the map</b> if the lettering differs from the place's name, and click a type button to say what the map shows here (when the place is one the gazetteer knows, the type is filled in for you from its entry: a village for a village, water for a stream). A type button only chooses the type; nothing is saved until you press the red <b>Create</b> (or <kbd>Enter</kbd>). The page then goes on to the next place on the list. <b>Cancel</b> drops the label.</p>
    <p><b>Changing the type of a saved label:</b> select it, press <b>Change what it shows</b>, and click the type. A type you chose by hand is never overwritten by the gazetteer's fill.</p>
    <p><kbd>Esc</kbd> cancels the step in progress. <kbd>,</kbd> and <kbd>.</kbd> turn the map by 90&deg;. Click a ticked item, or a mark on the map, to look at a label again.</p>
    <p><b>The Place field matches without the Polish marks</b> (the editor's word, 2026-11-06): type <i>Trabczyn</i> and the page chooses <i>Trąbczyn</i> — the de-accented spellings are in the suggestions as you type, and a form written with its diacritics (<i>Wrąbczyn</i>) is filled in for you once the place is chosen. The form field takes whatever the map's lettering shows, diacritics included when the map has them.</p>
    <p><b>Changing a label already made:</b> click it in the list or on the map; change the <b>form</b>, the note, the type of place (its buttons) or the band (<kbd>[</kbd> <kbd>]</kbd>); then press the red <b>Save changes</b> (or <kbd>Enter</kbd> in the form or note field). Nothing is kept until then: the list and the map show the change once it is saved. <b>Cancel</b> (or <kbd>Esc</kbd>) puts the label back as it was. If you click elsewhere with changes not saved, the page asks whether to keep them. To put a wrong point or trace right, delete the label and mark it again.</p>
    <p><b>Windmills</b> (the editor, 2026-12-17): press <b>+ Windmill</b> (the button stays on: every click on empty map marks one more windmill, until you press it again or Esc), then click each windmill's symbol on the map. A windmill belongs to no place: it is a mark on its own, kept so that windmills on the landscape can be followed from map to map. It is saved at the click. To give one lettering (if the map prints any beside it, for example Wiatrak or Wm.) or a note, click it (it is selected) and type, then <b>Save changes</b>. A windmill's picture is cut around its symbol.</p>
    <p><b>The boundary walk</b> (where the map's texts carry the adjoining-lands list): <b>Mark the letters</b> — the letter to mark is shown in the box; click its stamp on the map, repeat (edit the letter in the box for a stamp the sequence doesn't name, <kbd>S</kbd> to leave one unmarked). <b>Walk the boundary</b> — each stretch of the list in order: trace the line from its first letter to its last (click the start, each bend, double-click the end), or <kbd>S</kbd> skips the stretch (a stretch drawn in the sub-map: skip it). Click a stretch in the list to draw it again.</p>
    <p>Your work is kept in this browser as you go. Press <b>Save</b> to download a file to bring into the edition.</p>
  </details>
  <div id="status"></div>
  <div id="counter"></div>
  <div id="add"><button id="b-new">+ New label</button><button id="b-mill">+ Windmill</button><button id="b-sym" title="A symbol with no lettering beside it (a cemetery, a tavern, a brickworks...): click the symbol, no baseline is drawn">+ Symbol only</button><div id="work" style="display:none"></div></div>
  <h2>To find</h2><ul class="items" id="find"></ul>
  <h2>Other labels</h2><ul class="items" id="other"></ul>
  <h2>Windmills</h2><ul class="items" id="mills"></ul>
  <div id="bwrap" style="display:none">
    <h2>Boundary walk</h2>
    <div><button id="b-letters">Mark the letters</button><button id="b-walk">Walk the boundary</button></div>
    <ul class="items" id="bletters"></ul>
    <ul class="items" id="bpairs"></ul>
  </div>
  <datalist id="placelist"></datalist>
  <datalist id="letterlist"></datalist>
</div>
<div id="viewer"></div>
<canvas id="overlay"></canvas>
<script src="../vendor/openseadragon.min.js"></script>
<script>
"use strict";
var DATA = /*DATA*/null;
var M = DATA.map, KEY = M.key;
// A cropped map: the tiles show the crop, the labels are stored in the
// original's pixels. CX, CY convert between the two at the page's edges.
var CROP = M.crop || null, CX = CROP ? CROP[0] : 0, CY = CROP ? CROP[1] : 0;
var SHOWS = [["1","village","Village"],["c","colony","Colony"],["t","town","Town"],["k","hamlet","Hamlet"],["2","oleder-settlement","Olęder settlement"],["3","folwark","Folwark"],["m","manor","Manor house"],["j","foresters-house","Forester's house"],["h","hunters-lodge","Hunter's lodge"],["s","settlement","Settlement (osada)"],
  ["4","tavern","Tavern"],["5","mill","Mill"],["a","apiary","Apiary"],["z","brickworks","Brickworks"],["l","school","School"],["d","distillery","Distillery"],["7","forest","Forest"],["9","water","Water"],["8","field","Field"],["o","hill","Hill or mound"],
  ["6","cemetery","Cemetery"],["=","other","Other"],["u","unknown","Unknown"]];
SHOWS.sort(function(a,b){ return a[2].localeCompare(b[2],"en"); });   // the buttons run A to Z (the editor, 2026-12-16)
// The short fixed list of what a label shows (docs/EDITOR_NOTES_2026-12-05_PLAN.md,
// section 6; the editor's yes, 2026-12-05). Labels saved under the older,
// finer types are read under the new ones.
var LEGACY_SHOWS = {"water-mill":"mill", "windmill":"mill", "city":"town",
  "road":"other", "church":"other", "unsure":"unknown"};
// The gazetteer's kind of a place, filled in as the label's type when the
// place is known (the editor's word, 2026-10-31: choosing the name fills in
// the type). Kinds the gazetteer holds that no button covers stay "unknown".
var KIND2SHOWS = {village:"village", colony:"colony", apiary:"apiary", manor:"manor", "foresters-house":"foresters-house", "hunters-lodge":"hunters-lodge", town:"town", city:"town",
  hamlet:"hamlet", settlement:"settlement", "isolated-dwellings":"hamlet", "oleder-settlement":"oleder-settlement",
  folwark:"folwark", tavern:"tavern", school:"school", "water-mill":"mill", windmill:"mill", windmills:"mill",
  forest:"forest", "forest-precinct":"forest", river:"water", stream:"water",
  mill:"mill", field:"field", hill:"hill", mound:"hill", mounds:"hill", cemetery:"cemetery", unknown:"unknown"};
var PLKEYS = null; // retired 2026-11-06 (the editor's clarification: the want was accent-insensitive matching, not letter insertion)
var LSKEY = "maplabels:" + KEY;

var labels = [];      // saved labels
var cur = null;       // the label being worked on (a draft, or an existing label)
var isDraft = false;
var editOrig = null;  // a saved label as it was when selected: its edits wait for Save changes
var step = null;      // 'point' | 'trace' | 'shows' | null
var tmp = [];         // trace being drawn
var tmpPx = [];       // screen positions of those clicks
var tmpBreaks = [];   // indices into tmp where a new line starts (key L)
var pendingBreak = false; // L pressed: the next click starts a new line
var placeMap = {};    // datalist string -> slug
var headingOf = {};
var cemTitle = {};    // cemetery slug -> the survey's title
var cemMap = {};      // datalist string -> cemetery slug
var kindOf = {};      // slug -> the gazetteer's main kind
var kindsOf = {};     // slug -> all its kinds (a place can change kind over time)
function fitsGazetteer(slug,shows){ return (kindsOf[slug]||[]).some(function(k){return KIND2SHOWS[k]===shows;}); }
var BOUNDARY = DATA.boundary || null;   // {letters, pairs} when the map's texts carry the adjoining-lands list
var walkIndex = -1;   // the pair being walked (index into BOUNDARY.pairs; -1 = not walking)

function roleOf(l){ return l.role || "place"; }

function $(id){return document.getElementById(id);}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function rnd(v){return Math.round(v);}
// the Polish letters folded away (the editor's word, 2026-11-06: typing
// "Trabczyn" must find Trąbczyn): ą→a ć→c ę→e ł→l ń→n ó→o ś→s ź→z ż→z
var PLFOLD = {"ą":"a","ć":"c","ę":"e","ł":"l","ń":"n","ó":"o","ś":"s","ź":"z","ż":"z"};
function stripPolish(s){
  return String(s).replace(/[ąćęłńóśźż]/g, function(c){ return PLFOLD[c]; });
}
function resetTmp(){ tmp=[]; tmpPx=[]; tmpBreaks=[]; pendingBreak=false; }

// Mirrors split_lines in pipeline/maps/import_labels.py exactly.
function splitLines(trace,breaks){
  var n=trace?trace.length:0, starts=[], i;
  if(!n) return [];
  if(breaks&&breaks.length){
    var seen={};
    breaks.forEach(function(b){ b=Math.round(b); if(b>0&&b<n&&!seen[b]){seen[b]=1;starts.push(b);} });
    starts.sort(function(a,b){return a-b;});
  } else if(n>2){
    var sx=trace[1][0]-trace[0][0], sy=trace[1][1]-trace[0][1];
    for(var k=1;k<n-1;k++){
      var dx=trace[k+1][0]-trace[k][0], dy=trace[k+1][1]-trace[k][1];
      if(dx*sx+dy*sy<0) starts.push(k+1);
    }
  }
  var lines=[], prev=0;
  starts.concat([n]).forEach(function(s){ lines.push(trace.slice(prev,s)); prev=s; });
  return lines;
}

// ---------- storage ----------
function normLabel(l){
  var role=l.role||"place";
  var o={id:l.id, role:role, place:l.place||null, cemetery:l.cemetery||null, new_place:l.new_place||null, form:l.form||"",
    point:l.point?[rnd(l.point[0]),rnd(l.point[1])]:null,
    trace:(l.trace&&l.trace.length)?l.trace.map(function(p){return [rnd(p[0]),rnd(p[1])];}):null};
  if(o.trace&&l.breaks&&l.breaks.length) o.breaks=l.breaks.map(rnd);
  if(role==="letter"){ o.letter=l.letter||null; o.shows=null; o.height=null; }
  else if(role==="windmill"){ o.shows=null; o.height=null; }   // a mark on its own, no place (the editor, 2026-12-17)
  else if(role==="boundary"){
    o.from=l.from||null; o.to=l.to||null; o.n=(l.n!=null)?String(l.n):null;
    if(l.skipped) o.skipped=true;
    o.shows=null; o.height=null;
  } else {
    o.height=rnd(l.height||80); o.shows=LEGACY_SHOWS[l.shows]||l.shows||"unknown";
    // a symbol with no lettering beside it (the editor, 2026-12-18): form "-", a point only, no baseline and no band
    if(o.form==="-"){ o.trace=null; delete o.breaks; o.height=null; }
    // a cemetery of the survey saved while the list had no Cemetery type
    if(o.cemetery && o.shows==="other") o.shows="cemetery";
  }
  o.note=l.note||null;
  if(l.feature && role==="place") o.feature=true;   // a feature of the place, not the place (2026-12-16)
  if(l.printed && role==="place") o.printed=true;   // the map prints the kind of place (2026-12-17)
  return o;
}
function payload(){
  return {map:KEY,width:M.width,height:M.height,saved:new Date().toISOString(),labels:labels.map(normLabel)};
}
function persist(){
  try{localStorage.setItem(LSKEY,JSON.stringify(payload()));}catch(e){}
  // whatever was pending on the selected label is now saved too
  if(cur && !isDraft) editOrig=editFields(cur);
}
// ---------- editing a saved label (the editor's report, 2026-11-14) ----------
// Changes to a saved label's form, note, type or band wait for the red Save
// changes button (or Enter in the form or note field), which saves them and
// refreshes the list; Cancel or Esc puts the label back as it was; leaving
// the label with changes not saved asks. Before, every keystroke was saved
// silently and the list kept the old form until something else redrew it.
function editFields(l){
  return {form:l.form||"", note:l.note||null, shows:l.shows||null, height:l.height||null, feature:!!l.feature, printed:!!l.printed,
          showsTouched:!!l.showsTouched, autoShows:!!l.autoShows};
}
function isDirty(){
  if(!cur || isDraft || !editOrig) return false;
  var n=editFields(cur), o=editOrig;
  return n.form!==o.form || n.note!==o.note || n.shows!==o.shows || n.height!==o.height || n.feature!==o.feature || n.printed!==o.printed;
}
function refreshShowsDisplay(){
  // the Place field can still be filled in at step 3 (a place picked after the
  // trace): the type the gazetteer fills in must show at once, not only in the
  // label (the editor's report, 2026-11-14: Trąbczyn and Nowa Wieś "unsure", now "unknown")
  var n=$("shows-now"); if(!n||!cur) return;
  n.innerHTML='What the map shows here: <b>'+esc(cur.shows)+'</b>'+(cur.autoShows?' <span class="small">(from '+(cur.autoWhy||'the gazetteer')+')</span>':'');
  var b=$("shows-btns"); if(b) Array.prototype.forEach.call(b.querySelectorAll("button"),function(x){ x.className=(x.dataset.code===cur.shows?"on":""); });
  setStatus(stepText());
}
function updateDirty(){ var b=$("b-savechg"); if(b) b.disabled=!isDirty(); setStatus(stepText()); }
function revertEdit(){
  if(!cur || isDraft || !editOrig) return;
  var o=editOrig;
  cur.form=o.form; cur.note=o.note; cur.shows=o.shows; cur.height=o.height;
  if(o.feature) cur.feature=true; else delete cur.feature;
  if(o.printed) cur.printed=true; else delete cur.printed;
  if(o.showsTouched) cur.showsTouched=true; else delete cur.showsTouched;
  if(o.autoShows) cur.autoShows=true; else delete cur.autoShows;
}
function saveEdit(){
  if(!cur || isDraft) return;
  var name=cur.form||curHeading()||"label", was=isDirty();
  persist();
  cur=null; step=null; editOrig=null; render();
  setStatus(was ? "Saved the changes to <b>"+esc(name)+"</b>. The browser keeps them; <b>Save</b> at the top downloads the file."
                : "No changes to <b>"+esc(name)+"</b>.");
}
function leaveEdit(){
  // before another label, list item or empty map takes over
  if(!cur || isDraft) return;
  if(isDirty()){
    var name=cur.form||curHeading()||"this label";
    if(confirm("Save the changes to \""+name+"\"? (Cancel puts the label back as it was.)")) persist();
    else revertEdit();
  }
  editOrig=null;
}
function loadInitial(){
  var got=null;
  try{var s=localStorage.getItem(LSKEY); if(s){got=JSON.parse(s).labels;}}catch(e){}
  if(!got) got=DATA.labels||[];
  labels=got.map(normLabel);
}

// ---------- assignments: which label satisfies which to-find item ----------
function assign(){
  var byPlace={}, used={};
  labels.forEach(function(l){ if(l.place && !l.feature){(byPlace[l.place]=byPlace[l.place]||[]).push(l);} });
  var seen={}, items=[];
  DATA.find.forEach(function(it,i){
    var n=seen[it.place]||0; seen[it.place]=n+1;
    var l=(byPlace[it.place]||[])[n]||null;
    if(l) used[l.id]=true;
    items.push({item:it,index:i,label:l});
  });
  var other=labels.filter(function(l){return !used[l.id]&&roleOf(l)==="place";});
  return {items:items,other:other};
}
function nextFree(){
  var mx=0;
  labels.concat(cur&&isDraft?[cur]:[]).forEach(function(l){
    var m=/-(\d+)$/.exec(l.id||""); if(m) mx=Math.max(mx,parseInt(m[1],10));
  });
  var n=String(mx+1); while(n.length<3) n="0"+n;
  return KEY+"-"+n;
}

// ---------- viewer ----------
// Opened from disk (file://): the tiles come from the local triebenfeld-maps
// folder, through the embedded info.json, and without a CORS request (a
// browser refuses one on file://).
var LOCAL=location.protocol==="file:" && !!M.local_info;
var viewer=OpenSeadragon({
  id:"viewer", prefixUrl:"", showNavigationControl:false, tileSources:LOCAL?M.local_info:M.tiles,
  gestureSettingsMouse:{clickToZoom:false,dblClickToZoom:false},
  crossOriginPolicy:LOCAL?false:"Anonymous", maxZoomPixelRatio:4, visibilityRatio:0.5, animationTime:0.6
});
var canvas=$("overlay"), ctx=canvas.getContext("2d");
viewer.addHandler("open",function(){
  viewer.viewport.setRotation(M.view_rotation||0,true);
  draw();
});
viewer.addHandler("open-failed",function(e){
  setStatus("The map tiles did not load ("+esc(e.message||"")+"). "+(LOCAL?"Opened from disk: is the triebenfeld-maps folder where it was when the page was made ("+esc(M.local_info.id)+")?":"Is the tile server published and this page opened through http://localhost:8765/ ?"),true);
});
["animation","update-viewport","resize","rotate","open"].forEach(function(ev){viewer.addHandler(ev,draw);});
window.addEventListener("resize",function(){sizeCanvas();draw();});

function sizeCanvas(){
  var r=$("viewer").getBoundingClientRect(), dpr=window.devicePixelRatio||1;
  canvas.style.width=r.width+"px"; canvas.style.height=r.height+"px";
  canvas.style.left=r.left+"px"; canvas.style.top=r.top+"px";
  canvas.width=Math.round(r.width*dpr); canvas.height=Math.round(r.height*dpr);
  ctx.setTransform(dpr,0,0,dpr,0,0);
}
function i2s(p){
  var q=viewer.viewport.imageToViewerElementCoordinates(new OpenSeadragon.Point(p[0]-CX,p[1]-CY));
  return [q.x,q.y];
}
function s2i(pos){
  var q=viewer.viewport.viewerElementToImageCoordinates(pos);
  return [rnd(q.x+CX),rnd(q.y+CY)];
}
var DESC=0.35; // descenders: the band reaches DESC*height below the baseline
// "up" of a line of the trace, in image pixels (y down): for the unit reading
// direction d=(dx,dy) from the line's first to its last point, up=(dy,-dx).
function upOf(ln){
  if(!ln||ln.length<2) return [0,-1];
  var dx=ln[ln.length-1][0]-ln[0][0], dy=ln[ln.length-1][1]-ln[0][1], L=Math.hypot(dx,dy);
  return L?[dy/L,-dx/L]:[0,-1];
}
function traceOf(l){ return (l===cur && step==="trace") ? tmp : l.trace; }
function linesOf(l){ return (l===cur && step==="trace") ? splitLines(tmp,tmpBreaks) : splitLines(l.trace,l.breaks); }

// a windmill: four blades round a hub, blue so that it is told from a place's red mark
function drawMill(s,sel){
  ctx.save(); ctx.translate(s[0],s[1]);
  ctx.lineCap="round";
  ctx.strokeStyle="#fff"; ctx.lineWidth=sel?6:5; ctx.beginPath();
  [[-9,-9,9,9],[-9,9,9,-9]].forEach(function(b){ctx.moveTo(b[0],b[1]);ctx.lineTo(b[2],b[3]);}); ctx.stroke();
  ctx.strokeStyle=sel?"#0a58ff":"#1f6feb"; ctx.lineWidth=sel?3:2.5; ctx.beginPath();
  [[-9,-9,9,9],[-9,9,9,-9]].forEach(function(b){ctx.moveTo(b[0],b[1]);ctx.lineTo(b[2],b[3]);}); ctx.stroke();
  ctx.beginPath(); ctx.arc(0,0,3,0,7); ctx.fillStyle="#fff"; ctx.fill(); ctx.stroke();
  ctx.restore();
}
function drawLabel(l,selected){
  var tr=traceOf(l);
  var isB=roleOf(l)==="boundary";
  var col=selected?"192,57,43":"220,60,50";
  if(tr&&tr.length){
    ctx.lineJoin="round"; ctx.lineCap="round";
    var lines=isB?[tr]:linesOf(l), prevEnd=null;
    lines.forEach(function(ln){
      var pts=ln.map(i2s);
      if(prevEnd){ // the jump to the next line: a thin dotted grey line only
        ctx.save(); ctx.setLineDash([3,5]); ctx.strokeStyle="rgba(120,120,120,.9)"; ctx.lineWidth=1;
        ctx.beginPath(); ctx.moveTo(prevEnd[0],prevEnd[1]); ctx.lineTo(pts[0][0],pts[0][1]); ctx.stroke(); ctx.restore();
      }
      var H=l.height||80, up=upOf(ln);
      if(ln.length>=2 && !isB){ // the band: H above the baseline, DESC*H below, SIDE*H beyond each end; offset in image pixels
        var rd=[-up[1],up[0]]; // reading direction, from the first point towards the last
        var SIDE=0.4*H, bp=ln.map(function(p){return [p[0],p[1]];});
        bp[0]=[bp[0][0]-SIDE*rd[0],bp[0][1]-SIDE*rd[1]];
        var lp=ln[ln.length-1]; bp[bp.length-1]=[lp[0]+SIDE*rd[0],lp[1]+SIDE*rd[1]];
        var top=bp.map(function(p){return i2s([p[0]+H*up[0],p[1]+H*up[1]]);});
        var bot=bp.map(function(p){return i2s([p[0]-DESC*H*up[0],p[1]-DESC*H*up[1]]);});
        ctx.beginPath(); top.forEach(function(p,i){i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]);});
        for(var j=bot.length-1;j>=0;j--) ctx.lineTo(bot[j][0],bot[j][1]);
        ctx.closePath(); ctx.fillStyle="rgba("+col+","+(selected?0.30:0.16)+")"; ctx.fill();
      }
      ctx.beginPath(); pts.forEach(function(p,i){i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]);});
      ctx.strokeStyle=selected?"rgb(255,40,20)":"rgb(220,50,40)"; ctx.lineWidth=2;
      if(isB){ ctx.save(); ctx.setLineDash([8,5]); ctx.lineWidth=3; }
      ctx.stroke();
      if(isB) ctx.restore();
      if(selected){ ctx.fillStyle="#fff"; pts.forEach(function(p){ctx.beginPath();ctx.arc(p[0],p[1],3,0,7);ctx.fill();ctx.strokeStyle="#c0392b";ctx.lineWidth=1;ctx.stroke();}); }
      prevEnd=pts[pts.length-1];
    });
  }
  var anchor=null;
  if(l.point){
    var s=i2s(l.point); anchor=s;
    if(roleOf(l)==="windmill"){ drawMill(s,selected); }
    else {
    ctx.beginPath(); ctx.arc(s[0],s[1],6,0,7);
    ctx.fillStyle=selected?"#ff2a14":"#d63b2f"; ctx.fill();
    ctx.strokeStyle="#fff"; ctx.lineWidth=selected?2:1; ctx.stroke();
    }
  } else if(tr&&tr.length){ anchor=i2s(tr[0]); }
  if(!selected && l.form && anchor){
    ctx.font="12px system-ui,Arial"; ctx.lineWidth=3; ctx.strokeStyle="rgba(255,255,255,.9)";
    ctx.strokeText(l.form,anchor[0]+9,anchor[1]-8); ctx.fillStyle="#a01a10"; ctx.fillText(l.form,anchor[0]+9,anchor[1]-8);
  }
}
function draw(){
  if(!canvas.width) sizeCanvas();
  var r=canvas.getBoundingClientRect();
  ctx.clearRect(0,0,r.width,r.height);
  if(!viewer.world||!viewer.world.getItemCount()) return;
  labels.forEach(function(l){ if(l!==cur) drawLabel(l,false); });
  if(cur) drawLabel(cur,true);
}

// ---------- status ----------
function setStatus(t,bad){ var s=$("status"); s.innerHTML=t; s.style.background=bad?"#fde0dc":"#fff8d8"; }
function stepText(){
  var who=cur?("<b>"+esc(cur.form||curHeading()||"new label")+"</b>: "):"";
  if(!cur&&millMode) return "Windmill mode: click each windmill's symbol on the map. Press <b>Windmill mode</b> again (or Esc) to stop.";
  if(!cur) return "Choose a place from the list, or press + New label.";
  if(cur.role==="letter"){
    if(step==="point") return who+"Click the stamp <b>"+esc(cur.letter)+"</b> on the map (<kbd>S</kbd> leaves it unmarked).";
    return who+"Saved. Use the buttons below to change it.";
  }
  if(cur.role==="windmill"){
    if(step==="point") return "Click the windmill's symbol on the map.";
    if(isDirty()) return who+"Changed, <b>not saved yet</b>: press <b>Save changes</b>, or <b>Cancel</b> to put it back.";
    return "Windmill marked. Type the lettering beside it (if any) and a note, then <b>Save changes</b>; or press <b>+ Windmill</b> for the next.";
  }
  if(cur.role==="boundary"){
    if(step==="trace") return who+"Trace the boundary line from <b>"+esc(cur.from)+"</b> to <b>"+esc(cur.to)+"</b>: click its start, each bend, double-click its end (or Enter). <kbd>S</kbd> skips this stretch (it stays on the record as skipped)."+traceInfo();
    if(step==="point") return who+"Click where the stretch begins (<kbd>S</kbd> skips).";
    return who+"Saved. Use the buttons below to change it.";
  }
  if(cur.symbolOnly && step==="point") return "Symbol only. Click the symbol on the map: no lettering, so no baseline is drawn.";
  if(cur.symbolOnly && step==="shows" && isDraft) return "Symbol marked. Choose the place ('A feature of this place' is ticked; untick it if the symbol is the place itself) and the type ("+(cur.autoShows?"filled in from the gazetteer: ":"now: ")+"<b>"+esc(cur.shows)+"</b>), then press <b>Create</b>.";
  if(step==="point") return who+"Step 1 of 3. Click the place's symbol (<kbd>N</kbd> if there is none).";
  if(step==="trace") return who+"Step 2 of 3. Trace along the baseline of the letters (the line they stand on), in reading order: click its start, each bend, double-click its end (or Enter). The band covers the letters above it and a little below for descenders; <kbd>[</kbd> <kbd>]</kbd> make it taller or shorter ("+(cur.height||80)+"). <kbd>L</kbd> starts the next line of a two-line name; <kbd>S</kbd> skips the trace. A place with a symbol but no lettering: press <b>Submit</b>."+(cur.autoShows?" The type of place is filled in from the gazetteer (<b>"+esc(cur.shows)+"</b>).":"");
  if(step==="shows" && isDraft) return who+"Step 3 of 3. <kbd>[</kbd> <kbd>]</kbd> change the band's height ("+(cur.height||80)+"). Correct the form as written on the map if need be, choose the type of place ("+(cur.autoShows?"filled in from the gazetteer: ":"now: ")+"<b>"+esc(cur.shows)+"</b>), then press <b>Create</b>.";
  if(step==="shows") return who+"Click what the map shows here.";
  if(isDirty()) return who+"Changed, <b>not saved yet</b>: press <b>Save changes</b>, or <b>Cancel</b> to put it back.";
  return who+"Change the form, the type or the band ([ ]), then press <b>Save changes</b>.";
}
function traceInfo(){
  var n=splitLines(tmp,tmpBreaks).length+(pendingBreak?1:0);
  return " ("+tmp.length+" points, line "+Math.max(1,n)+(pendingBreak?": click its start":"")+")";
}
// A feature of a place (the editor, 2026-12-16): a manor house, folwark, cemetery, tavern or the like that the map
// marks beside a place and that has no name of its own. The label keeps the place it stands by and its own type; it
// does not find the place on the "To find" list, take the gazetteer's type or align the map.
function featureBox(){
  return '<label class="f featrow" id="f-feat-row"><input type="checkbox" id="f-feature"'+(cur.feature?' checked':'')+'> A feature of this place, not the place itself (choose its type below)</label>';
}
// The map prints the kind of place beside the name (Kol., Hol., Osada, Folwark, Колонія ...): then the type below is
// the map's own; a plain name takes the place's modern kind (the editor, 2026-12-17).
var PRINTED_RX=/(^|\s)(Hol|Chol|Kol|Fol|Vw|Kar|Hut)\.?(?=\s|$)|(^|\s)(Gut|Osada|Folwark|Holendry|Cholendry|Olędry|Haulanderei|Hauländerei|Kolonia|Kolonja|Kolonie|Gajówka)(?=\s|$)|(^|\s)(Ф|Хол|Кол|Колон)\.|Колонія|Олендры|Голендры/;
function printedBox(){
  return '<label class="f featrow" id="f-printed-row"><input type="checkbox" id="f-printed"'+(cur.printed?' checked':'')+'> The map prints the kind of place (Kol., Hol., Osada, Folwark, Колонія ...)</label>';
}
function curHeading(){ return cur&&cur.place?headingOf[cur.place]:(cur&&cur.cemetery?cemTitle[cur.cemetery]:null); }
// What a printed designation says the place is (the editor, 2026-12-17): where the map prints the kind with the name
// the label keeps that kind, so the type is filled in from the designation before the gazetteer's kind.
function designationShows(form){
  var f=" "+form+" ";
  if(/(^|\s)(Kol|Kolonia|Kolonja|Kolonie|Кол|Колон|Ко|К)\.?(?=\s)|Колонія/.test(f)) return "colony";
  if(/(^|\s)(Hol|Chol|Хол|Х)\.(?=\s)|(^|\s)(Holendry|Cholendry|Olędry|Haulanderei|Hauländerei)(?=\s)|Олендры|Голендры/.test(f)) return "oleder-settlement";
  if(/(^|\s)(Fol|Vw|Ф)\.(?=\s)|(^|\s)Folwark(?=\s)/.test(f)) return "folwark";
  if(/(^|\s)Osada(?=\s)|(^|\s)(Ус)\.(?=\s)|(^|\s)G\.(?=\s)/.test(f)) return "settlement";
  if(/(^|\s)Gajówka(?=\s)/.test(f)) return "foresters-house";
  return null;
}
function autoShowsFor(slug){
  // The type of place from the gazetteer's kind (the editor's word, 2026-10-31).
  // A type the editor chose by hand is never overwritten.
  if(!cur||!slug||cur.showsTouched||cur.feature) return;
  var ds=designationShows(cur.form||"");   // the map's own printed word comes before the gazetteer's kind
  if(ds){ cur.shows=ds; cur.autoShows=true; cur.autoWhy="the printed designation"; return; }
  var s=KIND2SHOWS[kindOf[slug]];
  if(s){ cur.shows=s; cur.autoShows=true; cur.autoWhy=null; }
}

// ---------- panel ----------
function render(){
  var a=assign(), found=a.items.filter(function(x){return x.label;}).length;
  $("counter").textContent=found+" of "+a.items.length+" found"+(labels.length?" ("+labels.length+" labels in all)":"");
  var f=$("find"); f.innerHTML="";
  a.items.forEach(function(x){
    var li=document.createElement("li");
    var isSel=cur&&((x.label&&x.label===cur)||(!x.label&&isDraft&&cur.fromItem===x.index));
    li.className=(x.label?"done ":"")+(isSel?"sel":"");
    // a found item shows its label as saved - the form and the type the
    // editor gave it - so an edit shows in the list once saved (the editor,
    // 2026-11-14); an item not found yet shows the gazetteer's form
    var tl=x.label?(x.label.form||x.item.form||x.item.heading):(x.item.form||x.item.heading);
    li.innerHTML='<div class="t">'+esc(tl)+'</div><div class="h">'+esc(x.item.heading)+(x.label&&x.label.shows?" · "+esc(x.label.shows):"")+(x.item.note?" - "+esc(x.item.note):"")+'</div>';
    li.onclick=function(){ x.label?selectLabel(x.label):startItem(x.index); };
    f.appendChild(li);
  });
  var o=$("other"); o.innerHTML="";
  if(!a.other.length){o.innerHTML='<li class="h" style="cursor:default">none yet</li>';}
  a.other.forEach(function(l){
    var li=document.createElement("li"); li.className="done"+(cur===l?" sel":"");
    li.innerHTML='<div class="t">'+esc(l.form||"(no form)")+'</div><div class="h">'+esc(l.place?headingOf[l.place]:(l.cemetery?cemTitle[l.cemetery]+" (cemetery)":l.new_place?"new place: "+l.new_place:"no place"))+(l.shows?" · "+esc(l.shows):"")+(l.feature?" · feature":"")+'</div>';
    li.onclick=function(){selectLabel(l);};
    o.appendChild(li);
  });
  var ml=$("mills"); ml.innerHTML="";
  var mills=labels.filter(function(l){return roleOf(l)==="windmill";});
  if(!mills.length) ml.innerHTML='<li class="h" style="cursor:default">none marked yet</li>';
  mills.forEach(function(l,i){
    var li=document.createElement("li"); li.className="done"+(cur===l?" sel":"");
    li.innerHTML='<div class="t">Windmill '+(i+1)+(l.form?" · "+esc(l.form):"")+'</div><div class="h">'+esc(l.note||"")+'</div>';
    li.onclick=function(){selectLabel(l); goTo(l);};
    ml.appendChild(li);
  });
  renderBoundary();
  setStatus(stepText());
  renderWork();
  draw();
}
function renderBoundary(){
  var bw=$("bwrap");
  if(!BOUNDARY){ bw.style.display="none"; return; }
  bw.style.display="block";
  var bl=$("bletters"); bl.innerHTML="";
  var lets=labels.filter(function(l){return roleOf(l)==="letter";});
  if(!lets.length) bl.innerHTML='<li class="h" style="cursor:default">no letters marked yet</li>';
  lets.forEach(function(l){
    var li=document.createElement("li"); li.className="done"+(cur===l?" sel":"");
    li.innerHTML='<div class="t">'+esc(l.letter)+'</div><div class="h">stamp marked</div>';
    li.onclick=function(){selectLabel(l);};
    bl.appendChild(li);
  });
  var bp=$("bpairs"); bp.innerHTML="";
  BOUNDARY.pairs.forEach(function(p,i){
    var ex=labels.filter(function(l){return roleOf(l)==="boundary"&&l.n===p.n;})[0];
    var li=document.createElement("li"); li.className=ex?"done":"";
    var st=ex?(ex.skipped?"skipped":"drawn"):"not drawn";
    li.innerHTML='<div class="t">'+esc(p.from)+' → '+esc(p.to)+'</div><div class="h">row '+esc(p.n)+': '+esc(p.desc)+' — '+st+'</div>';
    li.onclick=function(){ redoPair(i); };
    bp.appendChild(li);
  });
}
function renderWork(){
  var w=$("work");
  if(!cur){w.style.display="none";return;}
  w.style.display="block";
  var h='';
  var role=roleOf(cur);
  if(role==="letter"){
    h+='<label class="f">The stamp being marked (edit if need be)</label><input id="f-letter" list="letterlist" value="'+esc(cur.letter||"")+'" autocomplete="off">';
    h+='<div class="small">Click the stamp on the map. <kbd>S</kbd> leaves it unmarked.</div>';
  } else if(role==="windmill"){
    h+='<div class="step"><b>Windmill</b> (a mark on its own, no place)</div>';
  } else if(role==="boundary"){
    h+='<div class="step">Stretch <b>'+esc(cur.from)+' → '+esc(cur.to)+'</b>'+(cur.n?' (row '+esc(cur.n)+')':'')+'</div>';
    h+='<div class="small">'+esc(pairDesc(cur.n))+'</div>';
  } else if(isDraft && !cur.fromItem && cur.fromItem!==0){
    h+='<label class="f">Place (type to search the gazetteer)</label><input id="f-place" list="placelist" value="'+esc(cur._placeText||"")+'" autocomplete="off">';
    h+='<div class="small" id="f-placeinfo">'+(cur.place?"Place chosen: <b>"+esc(headingOf[cur.place])+"</b>":(cur.cemetery?"Cemetery chosen: <b>"+esc(cemTitle[cur.cemetery])+"</b>":"No gazetteer place chosen."))+'</div>';
    h+=featureBox(); h+=printedBox();
    h+='<label class="f">New place (only if no place above fits)</label><input id="f-newplace" value="'+esc(cur.new_place||"")+'">';
  } else {
    h+='<div class="small">Place: <b>'+esc(cur.place?headingOf[cur.place]:(cur.cemetery?cemTitle[cur.cemetery]:(cur.new_place||"none")))+'</b></div>';
    if(role==="place"){ h+=featureBox(); h+=printedBox(); }
  }
  if(role==="place"){
    h+='<label class="f">Form as written on the map</label><input id="f-form" value="'+esc(cur.form)+'">';
    if(step==="shows" && isDraft){
      // The pause before a new label is made (the editor's report,
      // 2026-11-14): a type button only chooses the type and the panel stays
      // as it is; the label is made by Create (or Enter) alone. Before,
      // choosing another type than the gazetteer's swapped in a second row
      // of buttons that saved the label at the next click and moved on to
      // the next place, so the label seemed to vanish.
      h+='<div class="step" id="shows-now">What the map shows here: <b>'+esc(cur.shows)+'</b>'+(cur.autoShows?' <span class="small">(from '+(cur.autoWhy||'the gazetteer')+')</span>':'')+'</div>';
      h+='<div class="shows" id="shows-btns">';
      SHOWS.forEach(function(s){ h+='<button data-act="setshows" data-code="'+s[1]+'" class="'+(cur.shows===s[1]?"on":"")+'">'+esc(s[2])+'</button>'; });
      h+='</div>';
    } else if(step==="shows"){
      // a saved label's type, changed (Change what it shows): a click keeps it
      h+='<div class="step">What does the map show here?</div><div class="shows">';
      SHOWS.forEach(function(s){ h+='<button data-shows="'+s[1]+'" class="'+(cur.shows===s[1]?"on":"")+'">'+esc(s[2])+'</button>'; });
      h+='</div>';
    }
  }
  if(role==="windmill") h+='<label class="f">Lettering beside the symbol, as printed (optional, e.g. Wiatrak, Wm.)</label><input id="f-form" value="'+esc(cur.form)+'">';
  h+='<label class="f">Note (optional)</label><input id="f-note" value="'+esc(cur.note||"")+'">';
  if(!isDraft && step===null){
    if(role==="letter"){
      h+='<div><button data-act="goto">Go to</button><button data-act="redopoint">Redo point</button><button data-act="delete" class="danger">Delete label</button></div>';
    } else if(role==="windmill"){
      h+='<div><button data-act="goto">Go to</button><button data-act="redopoint">Redo point</button><button data-act="delete" class="danger">Delete windmill</button></div>';
      h+='<div><button data-act="canceledit">Cancel</button><button id="b-savechg" data-act="savechg" class="create"'+(isDirty()?'':' disabled')+'>Save changes</button></div>';
    } else if(role==="boundary"){
      h+='<div class="small">'+(cur.skipped?'<b>Skipped</b>'+(cur.trace?'':' — no line drawn'):'Line drawn'+(cur.trace?' ('+cur.trace.length+' points)':''))+'</div>';
      h+='<div><button data-act="goto">Go to</button><button data-act="redotrace">'+(cur.skipped?'Draw the line':'Redo the line')+'</button><button data-act="delete" class="danger">Delete label</button></div>';
    } else {
      h+='<div class="step">What the map shows here: <b>'+esc(cur.shows)+'</b>'+(cur.place&&fitsGazetteer(cur.place,cur.shows)?' <span class="small">(from the gazetteer)</span>':'')+'; band height '+cur.height+'</div>';
      h+='<div class="shows">';
      SHOWS.forEach(function(s){ h+='<button data-act="setshows" data-code="'+s[1]+'" class="'+(cur.shows===s[1]?"on":"")+'">'+esc(s[2])+'</button>'; });
      h+='</div>';
      // Go to, Redo point and Redo trace are gone from a place label's panel (the editor, 2026-12-16: less
      // messy); a wrong point or trace is put right by deleting the label and marking it again.
      h+='<div><button data-act="delete" class="danger">Delete label</button></div>';
      h+='<div><button data-act="canceledit">Cancel</button><button id="b-savechg" data-act="savechg" class="create"'+(isDirty()?'':' disabled')+'>Save changes</button></div>';
    }
  } else if(isDraft){
    if(role==="boundary" && step==="trace"){
      h+='<div><button data-act="skippair">Skip this pair (S)</button><button data-act="cancel">Cancel</button></div>';
    } else if(role==="place" && step==="trace"){
      // a place the map marks with a symbol and no lettering (the editor's
      // word, 2026-11-14): Submit makes the label from the point alone, with
      // no trace and so no picture of a name
      h+='<div><button data-act="cancel">Cancel</button><button data-act="submit" class="create">Submit</button></div>';
      h+='<div class="small">Submit saves the place from its point alone, for a place with no lettering on the map.</div>';
    } else {
      h+='<div><button data-act="cancel">Cancel</button>'+((role==="place" && step==="shows")?'<button data-act="create" class="create">Create</button>':'')+'</div>';
    }
  } else {
    h+='<div><button data-act="cancel">Cancel</button></div>';
  }
  w.innerHTML=h;
  var fl=$("f-letter");
  if(fl) fl.oninput=function(){ cur.letter=fl.value||null; cur.form=fl.value||""; };
  var fp=$("f-place");
  if(fp){
    fp.oninput=function(){
      cur._placeText=fp.value;
      var v=fp.value;
      var cem=cemMap[v]||null;
      if(cem){
        // a cemetery of the editor's survey, not a gazetteer place: no `place`, a `cemetery`
        cur.place=null; cur.cemetery=cem;
        $("f-placeinfo").innerHTML="Cemetery chosen: <b>"+esc(cemTitle[cem])+"</b>";
        if(!cur.showsTouched){ cur.shows="cemetery"; cur.autoShows=true; }
        var fc=$("f-form"); if(fc&&(!fc.value||fc.dataset.auto)){ fc.value=cemTitle[cem]; fc.dataset.auto="1"; cur.form=cemTitle[cem]; }
        refreshShowsDisplay();
        return;
      }
      cur.cemetery=null;
      var slug=placeMap[v]||placeMapLC[v.toLowerCase()]||null; cur.place=slug;
      $("f-placeinfo").innerHTML=slug?"Place chosen: <b>"+esc(headingOf[slug])+"</b>"+(v!==headingOf[slug]&&placeMap[v]!==slug?" <span class='small'>(matched from your spelling)</span>":""):"No gazetteer place chosen.";
      if(!slug && cur.autoShows){ cur.shows="unknown"; cur.autoShows=false; }
      if(slug){ var ff=$("f-form"); var m=/^(.*) → /.exec(fp.value); var v=m?m[1]:headingOf[slug]; if(!ff.value||ff.dataset.auto){ff.value=v;ff.dataset.auto="1";cur.form=v;} autoShowsFor(slug); }
      refreshShowsDisplay();
    };
  }
  var nn=$("f-newplace"); if(nn) nn.oninput=function(){cur.new_place=nn.value||null;};
  var ft=$("f-feature");
  if(ft) ft.onchange=function(){
    if(ft.checked){ cur.feature=true; if(cur.autoShows){ cur.shows="unknown"; cur.autoShows=false; } }
    else { delete cur.feature; if(cur.place) autoShowsFor(cur.place); }
    if(isDraft) refreshShowsDisplay(); else { updateDirty(); render(); }
  };
  var pb=$("f-printed");
  if(pb) pb.onchange=function(){ if(pb.checked) cur.printed=true; else delete cur.printed; if(!isDraft) updateDirty(); };
  var fm=$("f-form"); if(fm) fm.oninput=function(){cur.form=fm.value;fm.dataset.auto="";
    if(role==="place" && !cur.feature && PRINTED_RX.test(fm.value) && !cur.printed){ cur.printed=true; if(pb) pb.checked=true; }
    if(role==="place" && isDraft && !cur.feature && !cur.showsTouched){
      var ds=designationShows(fm.value);
      if(ds){ cur.shows=ds; cur.autoShows=true; cur.autoWhy="the printed designation"; refreshShowsDisplay(); }
    }
    if(!isDraft)updateDirty();};
  var nt=$("f-note"); if(nt) nt.oninput=function(){cur.note=nt.value||null;if(!isDraft)updateDirty();};
  Array.prototype.forEach.call(w.querySelectorAll("button"),function(b){
    b.onclick=function(){
      b.blur();
      if(b.dataset.shows) chooseShows(b.dataset.shows);
      else if(b.dataset.act==="setshows"){
        // the auto-fill pause's type buttons: set the type, keep the pause
        if(cur){ cur.shows=b.dataset.code; cur.showsTouched=true; cur.autoShows=false; render(); }
      }
      else act(b.dataset.act);
    };
  });
}

// ---------- the work ----------
function newDraft(base){
  if(millMode){ millMode=false; var mb=$("b-mill"); if(mb){ mb.className=""; } }
  cur=Object.assign({id:nextFree(),place:null,new_place:null,form:"",point:null,trace:null,height:80,shows:"unknown",note:null},base||{});
  isDraft=true;
  step=(cur.role==="boundary")?"trace":"point";
  resetTmp();
}
function startItem(i){
  leaveEdit();
  var it=DATA.find[i];
  newDraft({place:it.place,form:it.form||it.heading,fromItem:i});
  autoShowsFor(it.place);
  render();
}
function startSymbol(){
  leaveEdit();
  newDraft({form:"-",symbolOnly:true,feature:true}); cur.fromItem=null; render();
}
function startNew(){
  leaveEdit();
  newDraft({}); cur.fromItem=null; render();
}
function selectLabel(l){
  if(cur!==l) leaveEdit();
  cur=l; isDraft=false; step=null; resetTmp(); editOrig=editFields(l); render();
}
function nextUndone(){
  var a=assign();
  for(var i=0;i<a.items.length;i++) if(!a.items[i].label) return i;
  return -1;
}
function finishDraft(){
  cur.id=nextFree();
  if(cur.role==="letter"){ cur.form=cur.letter||""; }
  else if(cur.role==="windmill"){ cur.form=cur.form||""; }
  else if(cur.role==="boundary"){ cur.form=cur.form||(cur.from&&cur.to?cur.from+"–"+cur.to:""); }
  else if(!cur.form){ cur.form=cur.place?headingOf[cur.place]:(cur.new_place||""); }
  delete cur.fromItem; delete cur._placeText; delete cur.symbolOnly;
  var wasRole=cur.role||"place";
  var wasWalk=walkIndex;
  var l=normLabel(cur); labels.push(l); persist();
  cur=null; isDraft=false; step=null; walkIndex=-1;
  if(wasRole==="windmill"){ selectLabel(l); setStatus(stepText()); return; }   // stays selected: lettering and note can be typed at once
  if(wasRole==="boundary"){
    if(wasWalk>=0) advanceWalk();
    else render();
    return;
  }
  if(wasRole==="place"){
    // Nothing is started by itself (the editor, 2026-12-16): the next label begins with New label, or with a click on an
    // item of the "To find" list, never with a click on the map.
    render();
    setStatus(nextUndone()<0 ? "Every place on the list has a label. Press Save to download the file." : "Label made. Press <b>New label</b> (or click an item of the list) to start the next one.");
  } else { render(); }
}
// ---------- the boundary walk ----------
function pairDesc(n){
  if(!BOUNDARY) return "";
  var p=BOUNDARY.pairs.filter(function(x){return x.n===String(n);})[0];
  return p?(p.desc||""):"";
}
function firstUndonePair(){
  if(!BOUNDARY) return -1;
  for(var i=0;i<BOUNDARY.pairs.length;i++){
    var p=BOUNDARY.pairs[i];
    var ex=labels.filter(function(l){return roleOf(l)==="boundary"&&l.n===p.n;})[0];
    if(!ex) return i;
  }
  return -1;
}
function guardDraft(){
  if(!(cur&&isDraft)) return true;
  return confirm("Discard the label being made?");
}
// Windmill mode (the editor, 2026-12-17): the button stays on, and every click on empty map marks a windmill,
// until the button is pressed again (or Esc). A click on a windmill already marked selects it, for its lettering and note.
var millMode=false;
function setMill(on){
  if(on&&!millMode){ if(!guardDraft()) return; leaveEdit(); cur=null; isDraft=false; step=null; resetTmp(); }
  millMode=on;
  var b=$("b-mill"); if(b){ b.className=on?"on":""; }
  render();
}
function startWindmill(){ setMill(!millMode); }
function addMill(p){
  if(cur&&!isDraft) leaveEdit();
  cur=null; step=null; editOrig=null;
  labels.push(normLabel({id:nextFree(),role:"windmill",point:p,form:""})); persist();
  render();
  var n=labels.filter(function(l){return roleOf(l)==="windmill";}).length;
  setStatus("Windmill "+n+" marked. Click the next one, or press <b>Windmill mode</b> again to stop. Click a marked windmill to give it lettering or a note.");
}
function startLetters(){
  if(!BOUNDARY||!guardDraft()) return;
  newDraft({role:"letter",letter:nextLetter(),form:""});
  render();
}
function nextLetter(){
  var marked={};
  labels.forEach(function(l){ if(roleOf(l)==="letter"&&l.letter) marked[l.letter]=1; });
  for(var i=0;i<BOUNDARY.letters.length;i++) if(!marked[BOUNDARY.letters[i]]) return BOUNDARY.letters[i];
  return BOUNDARY.letters[0];
}
function beginPair(i){
  walkIndex=i;
  var p=BOUNDARY.pairs[i];
  newDraft({role:"boundary",from:p.from,to:p.to,n:p.n,form:p.from+"–"+p.to});
  render();
}
function startWalk(){
  if(!BOUNDARY||!guardDraft()) return;
  var i=firstUndonePair();
  if(i<0){ setStatus("Every stretch of the boundary is drawn or skipped. Press Save to download the file."); render(); return; }
  beginPair(i);
}
function skipPair(){
  if(!cur||roleOf(cur)!=="boundary") return;
  var p=BOUNDARY.pairs[walkIndex>=0?walkIndex:BOUNDARY.pairs.length-1];
  var lb=normLabel({id:cur.id||nextFree(),role:"boundary",from:cur.from,to:cur.to,n:cur.n,
    form:cur.from+"–"+cur.to,skipped:true,trace:null,point:null,note:cur.note||null});
  labels.push(lb); persist();
  cur=null; isDraft=false; step=null; resetTmp();
  advanceWalk();
}
function advanceWalk(){
  var i=firstUndonePair();
  if(i<0){ walkIndex=-1; render(); setStatus("The boundary walk is done. Press Save to download the file."); return; }
  beginPair(i);
}
function redoPair(i){
  if(!BOUNDARY||!guardDraft()) return;
  var p=BOUNDARY.pairs[i];
  labels=labels.filter(function(l){return !(roleOf(l)==="boundary"&&l.n===p.n);});
  beginPair(i);
}
function createLabel(){
  // the red Create button (and Enter) of step 3: the label is made
  var ff=$("f-form"); if(ff) cur.form=ff.value;
  var ss=cur.shows;
  var name=cur.form||curHeading()||cur.new_place||"label";
  finishDraft();
  setStatus("Created <b>"+esc(name)+"</b> ("+esc(ss)+"). "+stepText());
}
function chooseShows(code){
  // The type of place, chosen: in the shows step, or on a selected existing
  // label (step null; the type keys were retired 2026-11-14). A type the
  // editor chose by hand is never overwritten.
  if(!cur) return;
  if(step!=="shows" && !(step===null && !isDraft)) return;
  cur.shows=code; cur.showsTouched=true; cur.autoShows=false;
  if(isDraft){ finishDraft(); }
  else { step=null; persist(); render(); }
}
function isTypeKey(k){
  var lk=k.length===1?k.toLowerCase():k;
  for(var i=0;i<SHOWS.length;i++) if(SHOWS[i][0]===lk) return SHOWS[i][1];
  return null;
}
function setPoint(p){
  cur.point=p;
  if(isDraft){
    if(cur.role==="letter"||cur.role==="windmill"){ if(!p){ return; } finishDraft(); return; }
    if(cur.symbolOnly && roleOf(cur)==="place" && p){ cur.trace=null; delete cur.breaks; step="shows"; resetTmp(); }
    else { step="trace"; resetTmp(); }
  } else { step=null; persist(); }
  render();
  // a new label's point is marked: the cursor goes to the Place field, so
  // the name can be typed at once (the editor's word, 2026-11-06 - they
  // had to click into the field first)
  if(isDraft && roleOf(cur)==="place" && !cur.fromItem && cur.fromItem!==0){
    var fp=$("f-place"); if(fp) fp.focus();
  }
}
function endTrace(){
  if(tmp.length<2){ setStatus("A trace needs at least two points (start and end). Click more points, or press S to skip.",true); return; }
  cur.trace=tmp.map(function(p){return [p[0],p[1]];});
  var br=tmpBreaks.filter(function(i){return i>0&&i<tmp.length;});
  if(br.length) cur.breaks=br; else delete cur.breaks;
  delete cur.skipped;
  resetTmp();
  if(isDraft){
    if(cur.role==="boundary"){ finishDraft(); return; }
    step="shows";
  } else { step=null; persist(); }
  render();
  // nothing is focused (the editor's word, 2026-11-14): [ and ] must still
  // change the band's height after the trace; the form is clicked into
  // only when it needs changing
  var ae=document.activeElement; if(ae && ae.blur && ae!==document.body) ae.blur();
}
function skipTrace(){
  cur.trace=null; delete cur.breaks; resetTmp();
  if(isDraft){ step="shows"; } else { step=null; persist(); }
  render();
  var ae=document.activeElement; if(ae && ae.blur && ae!==document.body) ae.blur();
}
function cancelStep(){
  if(!cur) return;
  if(step==="trace" && tmp.length){ resetTmp(); render(); return; }
  if(isDraft){ cur=null; isDraft=false; step=null; resetTmp(); render(); return; }
  step=null; resetTmp(); render();
}
function act(a){
  if(a==="cancel") cancelStep();
  else if(a==="create"){ if(cur&&isDraft&&step==="shows") createLabel(); }
  else if(a==="submit"){ if(cur&&isDraft&&step==="trace"&&roleOf(cur)==="place"){ skipTrace(); createLabel(); } }
  else if(a==="savechg") saveEdit();
  else if(a==="canceledit"){ var was=isDirty(); revertEdit(); cur=null; step=null; editOrig=null; render(); if(was) setStatus("The changes were dropped; the label is as it was."); }
  else if(a==="skippair") skipPair();
  else if(a==="goto") goTo(cur);
  else if(a==="redopoint"){step="point";render();}
  else if(a==="redotrace"){step="trace";resetTmp();render();}
  else if(a==="redoshows"){step="shows";render();}
  else if(a==="delete"){
    if(confirm("Delete the label \""+cur.form+"\"?")){
      labels=labels.filter(function(l){return l!==cur;}); cur=null; step=null; persist(); render();
    }
  }
}
function goTo(l){
  var pts=[]; if(l.point) pts.push(l.point); if(l.trace) pts=pts.concat(l.trace);
  if(!pts.length){setStatus("This label has no point or trace to go to.",true);return;}
  var x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  pts.forEach(function(p){x0=Math.min(x0,p[0]);y0=Math.min(y0,p[1]);x1=Math.max(x1,p[0]);y1=Math.max(y1,p[1]);});
  var pad=Math.max(150,(l.height||80)*3);
  x0-=pad;y0-=pad;x1+=pad;y1+=pad;
  viewer.viewport.fitBounds(viewer.viewport.imageToViewportRectangle(x0-CX,y0-CY,x1-x0,y1-y0));
}

// ---------- map events ----------
function hit(pos){
  var best=null,bd=14;
  labels.forEach(function(l){
    var d=1e9;
    if(l.point){var s=i2s(l.point);d=Math.min(d,Math.hypot(s[0]-pos.x,s[1]-pos.y));}
    if(l.trace&&l.trace.length){
      var P=l.trace.map(i2s);
      for(var i=0;i<P.length;i++){
        d=Math.min(d,Math.hypot(P[i][0]-pos.x,P[i][1]-pos.y));
        if(i){d=Math.min(d,segDist(pos,P[i-1],P[i]));}
      }
    }
    if(d<bd){bd=d;best=l;}
  });
  return best;
}
function segDist(p,a,b){
  var dx=b[0]-a[0],dy=b[1]-a[1],L=dx*dx+dy*dy;
  var t=L?Math.max(0,Math.min(1,((p.x-a[0])*dx+(p.y-a[1])*dy)/L)):0;
  return Math.hypot(p.x-(a[0]+t*dx),p.y-(a[1]+t*dy));
}
viewer.addHandler("canvas-click",function(e){
  if(!e.quick) return;
  e.preventDefaultAction=true;
  if(millMode && (!cur||(step===null&&!isDraft))){
    var hm=hit(e.position);
    if(hm&&roleOf(hm)==="windmill") selectLabel(hm); else addMill(s2i(e.position));
    return;
  }
  if(cur&&step==="point"){ setPoint(s2i(e.position)); }
  else if(cur&&step==="trace"){
    if(pendingBreak){ if(tmp.length) tmpBreaks.push(tmp.length); pendingBreak=false; }
    tmp.push(s2i(e.position)); tmpPx.push([e.position.x,e.position.y]); draw(); setStatus(stepText()+traceInfo());
  } else if(!cur||step===null){
    var l=hit(e.position);
    if(l) selectLabel(l);
    else if(cur){ leaveEdit(); cur=null; render(); }   // a click on empty map: done with this label (asks if changes are not saved)
  }
});
viewer.addHandler("canvas-double-click",function(e){
  e.preventDefaultAction=true;
  if(cur&&step==="trace"){
    // the two clicks of the double-click each added a point at the same place: keep one
    if(tmpPx.length){
      var q=tmpPx[tmpPx.length-1];
      if(Math.hypot(q[0]-e.position.x,q[1]-e.position.y)<10 && tmp.length>=1){ tmp.pop(); tmpPx.pop(); }
    }
    if(pendingBreak){ if(tmp.length) tmpBreaks.push(tmp.length); pendingBreak=false; }
    tmp.push(s2i(e.position)); tmpPx.push([e.position.x,e.position.y]);
    // a repeated point from the second click: drop exact duplicates at the end
    while(tmp.length>1 && tmp[tmp.length-1][0]===tmp[tmp.length-2][0] && tmp[tmp.length-1][1]===tmp[tmp.length-2][1]){tmp.pop();tmpPx.pop();}
    endTrace();
  }
});

document.addEventListener("keydown",function(e){
  var t=e.target, tag=t&&t.tagName;
  if(tag==="INPUT"||tag==="TEXTAREA"||tag==="SELECT"){
    // Enter in the form or note field of an existing label commits the
    // edit: the label is deselected and its name shows on the map again
    // (the editor's report, 2026-11-06: an edit seemed unsavable and the
    // name did not appear — a selected label draws no name, and nothing
    // deselected it).
    if(e.key==="Enter" && cur && !isDraft && step===null && (t.id==="f-form"||t.id==="f-note")){
      e.preventDefault(); saveEdit(); return;
    }
    // Enter in a field of step 3 makes the label, as Create does. The type
    // keys are gone (the editor's word, 2026-11-14): the type is a button.
    if(e.key==="Enter" && cur && isDraft && step==="shows" && (t.id==="f-form"||t.id==="f-note")){
      e.preventDefault(); createLabel(); return;
    }
    return;
  }
  if(e.ctrlKey||e.metaKey||e.altKey) return;
  var k=e.key, lk=k.length===1?k.toLowerCase():k;
  if(k===","){rotateBy(-90);return;}
  if(k==="."){rotateBy(90);return;}
  if(k==="Escape"){
    if(millMode && (!cur||(!isDraft&&step===null&&!isDirty()))){ cur=null; step=null; editOrig=null; setMill(false); return; }
    if(cur && !isDraft && step===null){ act("canceledit"); }   // nothing in progress: the label put back as it was and released
    else cancelStep();
    return;
  }
  if(!cur) return;
  if(k==="["||k==="]"){
    cur.height=Math.max(10,(cur.height||80)+(k==="]"?20:-20));
    if(!isDraft){ render(); return; }   // the panel's height and the Save changes button follow
    setStatus(stepText()); draw(); return;
  }
  if(step==="point"&&lk==="n"&&cur.role!=="letter"&&cur.role!=="windmill"){setPoint(null);return;}
  if(step==="point"&&cur.role==="letter"&&lk==="s"){cancelStep();return;}
  if(step==="trace"){
    if(k==="Enter"){e.preventDefault();endTrace();return;}
    if(k==="Backspace"){
      e.preventDefault();
      if(pendingBreak){pendingBreak=false;}
      else if(tmp.length){
        tmp.pop(); tmpPx.pop();
        tmpBreaks=tmpBreaks.filter(function(i){return i!==tmp.length;});
      }
      draw(); setStatus(stepText()+traceInfo()); return;
    }
    if(lk==="l"&&cur.role!=="boundary"){
      if(tmp.length){ pendingBreak=true; setStatus(stepText()+traceInfo()); }
      return;
    }
    if(lk==="s"){ if(cur.role==="boundary"){ skipPair(); } else { skipTrace(); } return; }
  }
  if(step==="shows" && isDraft && k==="Enter"){ e.preventDefault(); createLabel(); return; }
});
function rotateBy(d){ viewer.viewport.setRotation(viewer.viewport.getRotation()+d); }

// ---------- buttons ----------
document.addEventListener("click",function(e){ if(e.target.tagName==="BUTTON") e.target.blur(); });
$("b-turn").onclick=function(){rotateBy(180);};
$("b-new").onclick=startNew;
$("b-sym").onclick=startSymbol;
$("b-mill").onclick=startWindmill;
$("b-letters").onclick=startLetters;
$("b-walk").onclick=startWalk;
function stamp(){
  var d=new Date(),p=function(n){return (n<10?"0":"")+n;};
  return d.getFullYear()+p(d.getMonth()+1)+p(d.getDate())+"-"+p(d.getHours())+p(d.getMinutes());
}
$("b-save").onclick=function(){
  var blob=new Blob([JSON.stringify(payload(),null,1)],{type:"application/json"});
  var a=document.createElement("a"); a.href=URL.createObjectURL(blob);
  a.download="labels_"+KEY+"_"+stamp()+".json"; document.body.appendChild(a); a.click();
  setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);
  setStatus("Downloaded "+esc(a.download)+" (to your Downloads folder).");
};
$("b-load").onclick=function(){$("fileinput").click();};
$("fileinput").onchange=function(){
  var f=this.files[0]; if(!f) return; var inp=this;
  var r=new FileReader();
  r.onload=function(){
    try{
      var d=JSON.parse(r.result); var L=Array.isArray(d)?d:d.labels;
      if(!L) throw new Error("no labels");
      if(d.map&&d.map!==KEY&&!confirm("This file is for the map "+d.map+", not "+KEY+". Load it anyway?")) return;
      if(labels.length&&!confirm("Replace the "+labels.length+" labels now on the page with the "+L.length+" in the file?")) return;
      labels=L.map(normLabel); cur=null; step=null; persist(); afterLoad();
    }catch(err){ setStatus("That file could not be read: "+esc(err.message),true); }
    inp.value="";
  };
  r.readAsText(f);
};
$("b-reset").onclick=function(){
  if(!confirm("Discard what this browser has kept and start again from the file the page was made with?")) return;
  try{localStorage.removeItem(LSKEY);}catch(e){}
  labels=(DATA.labels||[]).map(normLabel); cur=null; step=null; afterLoad();
};
function afterLoad(){
  render();    // no label is started by itself (the editor, 2026-12-16)
}

// ---------- start ----------
(function init(){
  $("mtitle").textContent=M.cited_as;
  $("msub").textContent=M.title+" ("+M.width+" × "+M.height+" px)";
  var dl=$("placelist");
  var placeMapLC={};   // lowercase, de-accented: "trabczyn" -> slug
  DATA.places.forEach(function(p){
    headingOf[p.slug]=p.heading;
    kindOf[p.slug]=p.kind; kindsOf[p.slug]=p.kinds||[p.kind];
    var add=function(s){
      if(s in placeMap) return;
      placeMap[s]=p.slug;
      var o=document.createElement("option"); o.value=s; dl.appendChild(o);
      // the de-accented twin: typed as pronounced ("Trabczyn") it matches
      // (the editor's word, 2026-11-06), and the browser suggests it while
      // an accented form would not
      var st=stripPolish(s);
      if(st!==s && !(st in placeMap) && !placeMapLC[st.toLowerCase()]){
        placeMap[st]=p.slug;
        placeMapLC[st.toLowerCase()]=p.slug;
        var o2=document.createElement("option"); o2.value=st; dl.appendChild(o2);
      }
      // a composite option's form part alone ("Kolonia Wrąbczyn"): its
      // de-accented spelling matches too
      var fi=s.indexOf(" → ");
      if(fi>0){
        var stf=stripPolish(s.slice(0,fi));
        if(stf!==s.slice(0,fi) && !(stf in placeMap) && !placeMapLC[stf.toLowerCase()]){
          placeMap[stf]=p.slug;
          placeMapLC[stf.toLowerCase()]=p.slug;
        }
      }
      placeMapLC[s.toLowerCase()]=placeMapLC[s.toLowerCase()]||p.slug;
    };
    add(p.heading);
    p.forms.forEach(function(f){ if(f!==p.heading) add(f+" → "+p.heading); });
  });
  (DATA.cemeteries||[]).forEach(function(c){
    cemTitle[c.slug]=c.title;
    var s=c.title+" [cemetery]";
    cemMap[s]=c.slug;
    var o=document.createElement("option"); o.value=s; dl.appendChild(o);
  });
  if(BOUNDARY){
    var ll=$("letterlist");
    BOUNDARY.letters.forEach(function(L){ var o=document.createElement("option"); o.value=L; ll.appendChild(o); });
  }
  loadInitial();
  sizeCanvas();
  afterLoad();
})();
</script></body></html>
"""

if __name__ == "__main__":
    main()
