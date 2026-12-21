# -*- coding: utf-8 -*-
"""
The sources lists' pictures: one thumbnail per card of the four lists.

The materials lists (the archival holdings, the newspapers, the literature,
the maps) show each item as a card with a picture of the thing itself, a
first page. The thumbs are reduced to 400px wide and kept in
site/assets/thumbs/ under kind-prefixed names, so the four kinds of item
cannot collide:

  holding-<slug>.jpg   a holding's first page, from the scan derivative of
                       the first document in the holding's archival order
                       (the same first page the holding's own list shows)
  np-<slug>.jpg        a press item's first clipping page, from the item's
                       picture in site/assets/newspapers/<slug>/
  lit-<slug>.jpg       a work's cover where literature/<slug>/cover.jpg
                       exists (the editor's), else its first imaged page,
                       from its figures (dataset/literature/index.json)
  map-<key>.jpg        a map's whole face, fetched from its published
                       tiles' lowest whole-map level (scale 1/32; the tile
                       service has no other whole-map level)

The generators write `thumb:` into the site's data only when the file is
here, so the pages never show an image the site does not carry. Re-running
skips what is already current (the source's stamp against the thumb's), so
it is cheap to call after the lists change. Runs in pipeline/regenerate.py
after the literature is built and before the site's pages are generated.

    python pipeline/build/make_thumbs.py           # make what's missing
    python pipeline/build/make_thumbs.py --force   # rebuild everything
    python pipeline/build/make_thumbs.py --prune   # also delete orphans
"""
import io, os, re, sys, time, json
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unitlib
import yaml
from PIL import Image
import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THUMBS = os.path.join(ROOT, 'site', 'assets', 'thumbs')
SCANS = os.path.join(ROOT, 'site', 'assets', 'scans')
NP_ASSETS = os.path.join(ROOT, 'site', 'assets', 'newspapers')
LIT_ASSETS = os.path.join(ROOT, 'site', 'assets', 'literature')
MAPS_YML = os.path.join(ROOT, 'reference', 'maps.yml')

WIDTH = 400
QUALITY = 80

FORCE = '--force' in sys.argv
PRUNE = '--prune' in sys.argv


def reduce_to_thumb(src, dst):
    """One file's thumb: open, downscale to WIDTH, save beside the others."""
    with Image.open(src) as im:
        # draft() lets the JPEG decoder downscale while reading - much faster
        # than decoding at full size and resizing afterwards.
        im.draft('RGB', (WIDTH * 2, WIDTH * 2))
        im = im.convert('RGB')
        im.thumbnail((WIDTH, WIDTH * 4), Image.LANCZOS)
        im.save(dst, 'JPEG', quality=QUALITY, optimize=True, progressive=True)


def make(src, dst, expected):
    """Make one thumb if wanted: returns 'made' or 'current'."""
    expected.add(os.path.basename(dst))
    if not FORCE and os.path.isfile(dst) \
            and os.path.getmtime(dst) >= os.path.getmtime(src):
        return 'current'
    reduce_to_thumb(src, dst)
    return 'made'


def first_page_scan():
    """unit slug -> the first page's scan file, in the holdings' own order.

    The same reading the units.yml row and the holding's own list stand on:
    the first document of the archival order, and the lowest numbered page
    of it whose scan is mapped."""
    out = {}
    def num_of(lid):
        return int(re.match(r'(\d+)', lid).group(1))
    for r in unitlib.load_documents(ROOT):
        for p in (r.get('pages') or []):
            if p.get('scan'):
                key = (num_of(r['letter_id']), p['page'])
                cur = out.get(r['unit'])
                if cur is None or key < cur[0]:
                    out[r['unit']] = (key, p['scan'])
    return {slug: fp[1] for slug, fp in out.items()}


def holdings(expected):
    made = 0
    count = 0
    for slug, scan in sorted(first_page_scan().items()):
        src = os.path.join(SCANS, scan)
        if not os.path.isfile(src):
            print(f'holding {slug}: scan derivative {scan} missing, no thumb')
            continue
        count += 1
        dst = os.path.join(THUMBS, f'holding-{slug}.jpg')
        if make(src, dst, expected) == 'made':
            made += 1
    return made, count


def newspapers(expected):
    made = 0
    count = 0
    for slug in sorted(os.listdir(os.path.join(ROOT, 'newspapers'))):
        item_p = os.path.join(ROOT, 'newspapers', slug, 'item.yml')
        if not os.path.isfile(item_p):
            continue
        with open(item_p, encoding='utf-8') as f:
            it = yaml.safe_load(f)
        img = (it or {}).get('image')
        src = os.path.join(NP_ASSETS, slug, img or '')
        if not img or not os.path.isfile(src):
            continue
        count += 1
        dst = os.path.join(THUMBS, f'np-{slug}.jpg')
        if make(src, dst, expected) == 'made':
            made += 1
    return made, count


def literature(expected):
    made = 0
    count = 0
    with open(os.path.join(ROOT, 'dataset', 'literature', 'index.json'),
              encoding='utf-8') as f:
        works = json.load(f)
    for w in works:
        figs = w.get('figures') or {}
        # A cover the editor supplied (literature/<slug>/cover.jpg, 2026-12-21)
        # is the work's thumb; only where there is none, its first imaged page.
        cover = os.path.join(ROOT, 'literature', w['slug'], 'cover.jpg')
        src = cover if os.path.isfile(cover) else None
        if src is None and not figs:
            continue
        # the work's first numbered page of those that have a picture,
        # imaged or not
        for key in ([] if src else sorted(
                figs, key=lambda k: int(re.match(r'\d+', k).group())
                if re.match(r'\d+', k) else 10 ** 9)):
            candidate = os.path.join(LIT_ASSETS, w['slug'], figs[key])
            if os.path.isfile(candidate):
                src = candidate
                break
        if src is None:
            continue
        count += 1
        dst = os.path.join(THUMBS, f"lit-{w['slug']}.jpg")
        if make(src, dst, expected) == 'made':
            made += 1
    return made, count


def turned_face(content, degrees):
    """A map that opens turned in the viewer (open_rotation, degrees clockwise) shows its card the same way
    (the editor, 2026-12-20). A turn that is not a multiple of 90 leaves white corners: the face is cropped to
    the paper (cream pixels), which is also what leaves out the photograph's black surround."""
    import io
    from PIL import Image
    im = Image.open(io.BytesIO(content)).convert('RGB')
    im = im.rotate(-degrees, expand=True, resample=Image.BICUBIC, fillcolor=(255, 255, 255))
    if degrees % 90:
        import numpy as np
        a = np.asarray(im).astype(int)
        paper = (a[..., 0] > 90) & ((a[..., 0] - a[..., 2]) > 25)
        ys, xs = np.nonzero(paper)
        x0, x1 = np.percentile(xs, [0.05, 99.95])
        y0, y1 = np.percentile(ys, [0.05, 99.95])
        im = im.crop((int(x0), int(y0), int(x1) + 1, int(y1) + 1))
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=85)
    return buf.getvalue()


def maps(expected):
    """The maps' whole faces, fetched from the tiles' lowest whole-map level.

    The static IIIF of the tiles' site is level 0: it serves a whole-image
    region only where the scaled image fits in one tile (lukom1766 at 1/32
    is 322 px wide, inside the 512-px tile; pelzucki1896 at 1/32 is 679 px
    wide and the request 404s). So the level to ask for is read from the
    service's own info.json: the smallest scale factor whose whole map fits
    one tile. The result is the map's whole face as the service itself
    renders it - a few hundred px, wide enough for a card - fetched as the
    tiles are, so no new picture is made of the map."""
    made = 0
    count = 0
    with open(MAPS_YML, encoding='utf-8') as f:
        reg = yaml.safe_load(f)
    for key, m in (reg.get('maps') or {}).items():
        if not m.get('in_project') or not m.get('tiles'):
            continue
        base = m['tiles'].rsplit('/info.json', 1)[0]
        # the scale factors and the tile size, from the service itself
        # A map whose tiles are cut but not yet published (the plans of 2026-12-19) is read from the local tile
        # repository, which is what will be published.
        local = None
        try:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'maps'))
            from common import maps_repo
            local = os.path.join(str(maps_repo(key)), key)
        except Exception:
            local = None
        try:
            try:
                with urllib.request.urlopen(m['tiles'], timeout=60) as r:
                    info = json.load(r)
            except Exception:
                if not (local and os.path.isfile(os.path.join(local, 'info.json'))):
                    raise
                with open(os.path.join(local, 'info.json'), encoding='utf-8') as lf:
                    info = json.load(lf)
            tile_w = (info.get('tiles') or [{}])[0].get('width') or 512
            sfs = sorted((info.get('tiles') or [{}])[0].get('scaleFactors')
                         or [1, 2, 4, 8, 16, 32])
        except Exception as e:
            print(f'map {key}: the tiles\' info.json did not load ({e}), no thumb')
            continue
        w, h = info.get("width") or m["width"], info.get("height") or m["height"]
        fit = [sf for sf in sfs
               if -(-w // sf) <= tile_w and -(-h // sf) <= tile_w]
        if not fit:
            print(f'map {key}: no whole-map level inside one tile, no thumb')
            continue
        sf = fit[0]
        cw, ch = -(-w // sf), -(-h // sf)
        url = f'{base}/full/{cw},{ch}/0/default.jpg'
        content = None
        try:
            r = requests.get(url, timeout=60)
            if r.status_code == 200 and 'jpeg' in r.headers.get('content-type', ''):
                content = r.content
        except Exception as e:
            print(f'map {key}: the tiles did not answer ({e})')
        if content is None and local:
            lp = os.path.join(local, 'full', f'{cw},{ch}', '0', 'default.jpg')
            if os.path.isfile(lp):
                with open(lp, 'rb') as lf:
                    content = lf.read()
        if content is None:
            print(f'map {key}: the tiles served no whole map, no thumb')
            continue
        count += 1
        if m.get('open_rotation'):
            content = turned_face(content, float(m['open_rotation']))
        dst = os.path.join(THUMBS, f'map-{key}.jpg')
        expected.add(os.path.basename(dst))
        # The tiles are the source and can be cut again (a map re-backed onto
        # another image, Lukom 1766 on 2026-11-06, kept its old face for eight
        # days because "already there" was taken as current): the served
        # picture is compared with the thumb's bytes and the thumb is written
        # whenever they differ.
        same = False
        if os.path.isfile(dst):
            with open(dst, 'rb') as fb:
                same = fb.read() == content
        if FORCE or not same:
            with open(dst, 'wb') as fb:
                fb.write(content)
            made += 1
    return made, count


def main():
    os.makedirs(THUMBS, exist_ok=True)
    expected = set()
    t0 = time.time()
    parts = [('holdings', holdings), ('newspapers', newspapers),
             ('literature', literature), ('maps', maps)]
    for name, fn in parts:
        made, count = fn(expected)
        print(f'thumbs {name:10s} {made} made, {count - made} already current (of {count})')

    orphans = [f for f in os.listdir(THUMBS)
               if f.lower().endswith('.jpg') and f not in expected]
    if orphans:
        if PRUNE:
            for f in orphans:
                os.remove(os.path.join(THUMBS, f))
            print(f'pruned {len(orphans)} thumb(s) with no item: {orphans[:3]}')
        else:
            print(f'NOTE: {len(orphans)} thumb(s) have no item '
                  f'(run with --prune to remove): {orphans[:3]}')

    print(f'thumbs in {time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
