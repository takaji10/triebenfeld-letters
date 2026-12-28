# -*- coding: utf-8 -*-
"""Shared store for the editor's place photographs (docs/PLACE_PHOTOS_PLAN.md).

place_photos/<slug>/photos.yml holds one entry per photograph of the place
(the editor's own photographs, not the archival units under photographs/).
The web copies live in the sibling repository triebenfeld-photos under
places/<slug>/<id>.jpg and <id>-480.jpg.

The cemetery photographs keep their own files under cemeteries/<slug>/photos.yml;
the manifest helpers here also find their originals so the linking tool can
rotate and preview both kinds of photograph.
"""
import io
import json
import os

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLACE_PHOTOS = os.path.join(ROOT, 'place_photos')
REPO = os.environ.get('TRIEBENFELD_PHOTOS') or os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
NEW_MANIFEST = os.path.join(ROOT, 'reference', 'photos', 'photo_folders.yml')
OLD_MANIFEST = os.path.join(ROOT, 'reference', 'cemeteries', 'photo_folders.yml')
CEM = os.path.join(ROOT, 'cemeteries')
PENDING_TITLE = 'Pending — for later texts'


def load_manifest():
    with io.open(NEW_MANIFEST, encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def load_old_manifest():
    if not os.path.isfile(OLD_MANIFEST):
        return {}
    with io.open(OLD_MANIFEST, encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def load_curation():
    p = os.path.join(ROOT, 'reference', 'photos', 'curation.yml')
    if not os.path.isfile(p):
        return {}
    with io.open(p, encoding='utf-8') as f:
        return (yaml.safe_load(f) or {}).get('folders') or {}


def load_curation_extra():
    p = os.path.join(ROOT, 'reference', 'photos', 'curation.yml')
    if not os.path.isfile(p):
        return {}
    with io.open(p, encoding='utf-8') as f:
        return (yaml.safe_load(f) or {}).get('extra_photos') or {}


def normalize_rotate(value):
    try:
        deg = int(value or 0) % 360
    except (TypeError, ValueError):
        deg = 0
    return deg if deg in (0, 90, 180, 270) else 0


def normalize_straighten(value):
    try:
        deg = float(value or 0)
    except (TypeError, ValueError):
        deg = 0.0
    if abs(deg) < 0.05 or abs(deg) > 45:
        return 0.0
    return round(deg, 2)


def load_place_photos(slug):
    p = os.path.join(PLACE_PHOTOS, slug, 'photos.yml')
    if not os.path.isfile(p):
        return []
    with io.open(p, encoding='utf-8') as f:
        return yaml.safe_load(f) or []


def dump_place_photos(slug, entries):
    d = os.path.join(PLACE_PHOTOS, slug)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, 'photos.yml')
    lines = [
        f'# The editor\'s photographs of {slug} (docs/PLACE_PHOTOS_PLAN.md).',
        '# Generated first by pipeline/photos/prepare_photos.py; status, rotation and',
        '# captions are the editor\'s and are kept when the script runs again.',
        '# status: unassigned | view (shown on the place page) | hidden (not shown)',
        '# rotate: clockwise degrees (90, 180 or 270; absent for upright), applied to the web copies',
        '# straighten: clockwise degrees a crooked photograph is levelled by; absent when straight',
        '# text_pl / text_en: the inscription as printed and its English translation, shown on the place page with language tabs',
    ]
    if not entries:
        lines.append('[]')
    for e in entries:
        lines.append(f'- id: {json.dumps(str(e["id"]))}')
        lines.append(f'  file: {json.dumps(str(e.get("file") or ""))}')
        if e.get('taken'):
            lines.append(f'  taken: {json.dumps(str(e["taken"]))}')
        lines.append(f'  width: {int(e.get("width") or 1600)}')
        lines.append(f'  height: {int(e.get("height") or 1067)}')
        rot = normalize_rotate(e.get('rotate'))
        if rot:
            lines.append(f'  rotate: {rot}')
        st = normalize_straighten(e.get('straighten'))
        if st:
            lines.append(f'  straighten: {st}')
        lines.append(f'  status: {e.get("status", "unassigned")}')
        for k in ('caption_en', 'caption_de'):
            if e.get(k):
                lines.append(f'  {k}: {json.dumps(str(e[k]), ensure_ascii=False)}')
        for k in ('text_pl', 'text_en'):
            v = e.get(k)
            if not v:
                continue
            if isinstance(v, (list, tuple)):
                lines.append(f'  {k}:')
                for item in v:
                    lines.append(f'    - {json.dumps(str(item), ensure_ascii=False)}')
            else:
                lines.append(f'  {k}: {json.dumps(str(v), ensure_ascii=False)}')
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


def place_title(slug):
    if slug == '_pending':
        return PENDING_TITLE
    p = os.path.join(ROOT, 'site', '_data', 'places_pages.yml')
    if os.path.isfile(p):
        with io.open(p, encoding='utf-8') as f:
            data = yaml.safe_load(f) or {}
        row = data.get(slug) or {}
        if row.get('heading'):
            return row['heading']
    return slug


def original_for(kind, slug, pid, file_name=None):
    """Find the original on J: and whether the CR2 orientation tag applies.
    Searches the editor's Photos manifest and the earlier cemetery manifest.
    Returns (path, apply_cr2_orientation) or (None, False)."""
    if file_name is None:
        if kind == 'place':
            entries = load_place_photos(slug)
        else:
            p = os.path.join(CEM, slug, 'photos.yml')
            entries = []
            if os.path.isfile(p):
                with io.open(p, encoding='utf-8') as f:
                    entries = yaml.safe_load(f) or []
        hit = next((x for x in entries if str(x.get('id')) == str(pid)), None)
        if not hit:
            return None, False
        file_name = hit.get('file')
        if not file_name:
            return None, False
    m = load_manifest()
    base = os.environ.get('TRIEBENFELD_PHOTOS_SOURCE') or m.get('source_dir')
    for item in m.get('extra_photos') or []:
        if str(item.get('id')) != str(pid):
            continue
        if not any(t.get('target') == kind and t.get('slug') == slug
                   for t in (item.get('targets') or [])):
            continue
        src = str(item.get('source') or '')
        path = src if os.path.isabs(src) else os.path.join(base, src)
        if os.path.isfile(path):
            return path, True
    for folder, cfg in (m.get('folders') or {}).items():
        over = (cfg.get('photos') or {}).get(str(pid))
        if over:
            if over.get('target') != kind or over.get('slug') != slug:
                continue
        elif cfg.get('target') != kind or cfg.get('slug') != slug:
            continue
        path = os.path.join(base, folder, str(file_name))
        if os.path.isfile(path):
            return path, True
    if kind == 'cemetery':
        om = load_old_manifest()
        base = os.environ.get('TRIEBENFELD_CEMETERIES') or om.get('source_dir')
        for folder, cfg in (om.get('folders') or {}).items():
            if cfg.get('cemetery') != slug:
                continue
            path = os.path.join(base, folder, str(file_name))
            if os.path.isfile(path):
                return path, False
    return None, False
