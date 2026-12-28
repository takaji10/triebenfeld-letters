# -*- coding: utf-8 -*-
"""The editor's own photographs: levels, orientation, web copies, data files.

    python pipeline/photos/prepare_photos.py
    python pipeline/photos/prepare_photos.py --only <slug>
    python pipeline/photos/prepare_photos.py --sheet DIR

Reads  reference/photos/photo_folders.yml (folder -> place or cemetery target)
       reference/photos/curation.yml (first-pass status and captions; used only
       when an entry is first created)
       the originals in J:/Documents/Archive/Genealogy/References/Photos
       (read-only)
Writes triebenfeld-photos/places/<slug>/<id>.jpg and <id>-480.jpg (or
       cemeteries/<slug>/ for a cemetery target), 1600 and 480 pixels on the
       long side, EXIF stripped;
       place_photos/<slug>/photos.yml (or merges into cemeteries/<slug>/photos.yml
       for a cemetery target, keeping every existing entry from the earlier
       cemetery archive).

The source is the camera's own full-size JPEG when the folder holds both a
CR2 and a JPEG of the same shot (the 2025 trip has both; the JPEG is the
camera's 10 MB full-size file); otherwise the CR2's embedded JPEG. The CR2
orientation tag is applied for this archive's 2023 photographs (their preview
is stored sideways); the earlier cemetery archive keeps its own rule (its
preview is upright as stored). EXIF orientation is applied for camera and
phone JPEGs. Brightness is handled as the Photographs section: the darkest
and lightest half per cent to black and white, then a light sharpening; colour
is left alone and nothing is retouched. No crop or straightening.
"""
import argparse
import io
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import cv2
import numpy as np
import yaml
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'cemeteries'))
import prepare_photos as cpp  # noqa: E402
import store  # noqa: E402

cv2.setNumThreads(1)


def folder_photos(src, excluded=()):
    """One entry per shot: (id, filename), preferring a JPEG over its CR2 pair."""
    excluded = set(excluded or ())
    groups = {}
    for fn in sorted(os.listdir(src)):
        if fn in excluded:
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext not in ('.cr2', '.jpg', '.jpeg'):
            continue
        groups.setdefault(os.path.splitext(fn)[0], []).append(fn)
    out = []
    for stem in sorted(groups):
        fs = groups[stem]
        jp = [f for f in fs if f.lower().endswith(('.jpg', '.jpeg'))]
        fn = jp[0] if jp else fs[0]
        out.append((stem, fn))
    return out


def make_entry(stem, fn, w, h, taken, rot, prev, cur, folder_cur, straighten=0):
    e = {
        'id': stem, 'file': fn, 'width': w, 'height': h,
    }
    if taken:
        e['taken'] = str(taken)
    if rot:
        e['rotate'] = rot
    if straighten:
        e['straighten'] = straighten
    if prev:
        e['status'] = prev.get('status', 'unassigned')
        if e['status'] == 'linked':
            e['headstones'] = [int(x) for x in (prev.get('headstones') or [])]
        for k in ('caption_en', 'caption_de', 'text_pl', 'text_en'):
            if prev.get(k):
                e[k] = prev[k]
    else:
        status = str(cur.get('status') or folder_cur.get('default_status') or 'unassigned')
        e['status'] = status
        if status == 'linked':
            e['headstones'] = [int(x) for x in (cur.get('headstones') or [])]
        if status in ('view', 'linked'):
            for k in ('caption_en', 'caption_de'):
                v = cur.get(k)
                if not v and status == 'view':
                    v = folder_cur.get('default_' + k)
                if v:
                    e[k] = str(v)
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', help='one target slug')
    ap.add_argument('--sheet', help='write contact sheets here')
    ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    manifest = store.load_manifest()
    curation = store.load_curation()
    extra_cur = store.load_curation_extra()
    base = manifest.get('source_dir')
    folders = manifest.get('folders') or {}
    # group every job by its target (kind, slug), in manifest order; a folder
    # may send one photograph elsewhere through its `photos:` map, and the
    # top-level `extra_photos` list carries photographs from other folders.
    targets = {}

    def add_job(kind, slug, job):
        if kind not in ('place', 'cemetery'):
            sys.exit(f'bad target {kind!r} for {job["stem"]}')
        if a.only and slug != a.only:
            return
        targets.setdefault((kind, slug), []).append(job)

    for folder, cfg in folders.items():
        src_dir = os.path.join(base, folder)
        if not os.path.isdir(src_dir):
            sys.exit('not a folder: ' + src_dir)
        excluded = set(cfg.get('excluded') or [])
        for stem, fn in folder_photos(src_dir, excluded):
            tgt = (cfg.get('photos') or {}).get(stem) or cfg
            add_job(tgt.get('target'), tgt.get('slug'), {
                'folder': folder, 'stem': stem, 'fn': fn,
                'src': os.path.join(src_dir, fn)})
    for item in manifest.get('extra_photos') or []:
        stem = str(item['id'])
        raw = str(item.get('source') or '')
        src = raw if os.path.isabs(raw) else os.path.join(base, raw)
        if not os.path.isfile(src):
            sys.exit('not a file: ' + src)
        for tgt in item.get('targets') or []:
            add_job(tgt.get('target'), tgt.get('slug'), {
                'folder': None, 'stem': stem, 'fn': os.path.basename(raw), 'src': src})
    t0 = time.time()
    total = 0
    for (kind, slug), jobs in targets.items():
        # existing entries
        if kind == 'place':
            data_dir = os.path.join(store.PLACE_PHOTOS, slug)
            old_path = os.path.join(data_dir, 'photos.yml')
            out_dir = os.path.join(store.REPO, 'places', slug)
        else:
            data_dir = os.path.join(store.CEM, slug)
            old_path = os.path.join(data_dir, 'photos.yml')
            out_dir = os.path.join(store.REPO, 'cemeteries', slug)
        old = []
        if os.path.isfile(old_path):
            with io.open(old_path, encoding='utf-8') as f:
                old = yaml.safe_load(f) or []
        old_by_id = {str(e['id']): e for e in old}
        os.makedirs(out_dir, exist_ok=True)
        new_entries = {}

        def work(job):
            folder, stem = job['folder'], job['stem']
            if folder is None:
                folder_cur = {}
                cur = extra_cur.get(stem) or {}
            else:
                folder_cur = curation.get(folder) or {}
                cur = (folder_cur.get('photos') or {}).get(stem) or {}
            prev = old_by_id.get(stem) or {}
            rot = store.normalize_rotate(prev.get('rotate'))
            st = store.normalize_straighten(prev.get('straighten'))
            (w, h), taken = cpp.make(job['src'], os.path.join(out_dir, stem), rot,
                                     apply_cr2_orientation=True, straighten=st)
            return job, w, h, taken, rot, prev, cur, folder_cur, st

        with ThreadPoolExecutor(a.jobs) as ex:
            results = list(ex.map(work, jobs))
        for job, w, h, taken, rot, prev, cur, folder_cur, st in results:
            stem, fn = job['stem'], job['fn']
            new_entries[stem] = make_entry(stem, fn, w, h, taken, rot, prev, cur, folder_cur, st)
        if kind == 'place':
            entries = [new_entries[k] for k in sorted(new_entries)]
            # retain any old entry not generated now (should not happen, but never lose one)
            for old_e in old:
                if str(old_e.get('id')) not in new_entries:
                    entries.append(old_e)
            store.dump_place_photos(slug, entries)
        else:
            entries = []
            for old_e in old:
                k = str(old_e.get('id'))
                entries.append(new_entries.pop(k, old_e))
            entries.extend(new_entries[k] for k in sorted(new_entries))
            cpp.dump_photos(slug, entries)
        total += len(results)
        print(f'{kind} {slug}: {len(results)} photographs prepared ({len(old)} entries before)')
        if a.sheet:
            os.makedirs(a.sheet, exist_ok=True)
            for n in range(0, len(results), 12):
                page = Image.new('RGB', (2000, 1530), '#d0f')
                dr = ImageDraw.Draw(page)
                for i, (job, *_rest) in enumerate(results[n:n + 12]):
                    im = Image.open(os.path.join(out_dir, job['stem'] + '-480.jpg'))
                    im.thumbnail((480, 480))
                    x, y = i % 4 * 500 + 8, i // 4 * 510 + 20
                    page.paste(im, (x, y))
                    dr.text((x, y - 14), job['stem'], fill='white')
                safe = slug.replace('/', '_')
                page.save(os.path.join(a.sheet, f'{safe}_{n // 12}.jpg'), quality=90)
    print(f'{total} photographs in {time.time() - t0:.1f}s')


if __name__ == '__main__':
    main()
