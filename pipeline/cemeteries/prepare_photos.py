# -*- coding: utf-8 -*-
"""The cemetery photographs: embedded JPEGs from the CR2s, levels, web copies.

    python pipeline/cemeteries/prepare_photos.py
    python pipeline/cemeteries/prepare_photos.py --sheet DIR
    python pipeline/cemeteries/prepare_photos.py --only slug

Reads  reference/cemeteries/photo_folders.yml (the folders, their cemetery
       slugs and the excluded files) and the CR2 files on the editor's drive
       (read-only; the originals are never changed).
Writes cemeteries/<slug>/photos.yml  one entry per kept photograph, keeping
       any links and captions already given to an entry;
       and in the repository triebenfeld-photos beside this one (or where
       TRIEBENFELD_PHOTOS points) cemeteries/<slug>/<id>.jpg (1600 pixels on
       the long side) and <id>-480.jpg.

The picture is the camera's own embedded JPEG. That preview is already upright:
the CR2's orientation tag (1, 6 or 8) describes the raw data for a raw
converter, and turning the preview by it turns upright photographs sideways
(checked against the photographs, 2026-12-27). Its brightness is handled as
the Photographs section's (pipeline/photographs/prepare.py, finish): the
darkest and lightest half per cent are set to black and white, then a light
sharpening. The colour is left alone, and nothing is retouched. A photograph
the editor has ruled is crooked is levelled by its `straighten` field (degrees
clockwise, the frame kept and the picture zoomed just enough to fill it); the
rest are left as the camera took them. The Lightroom
sidecars hold no edits (the editor, 2026-12-27: Lightroom was used for
organisation only).

The CR2s are not in the repository and neither are their file names on the
site: photos.yml keeps the original name for the record, and the pages show
the id alone.
"""
import argparse, io, json, math, os, struct, sys, time
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np, yaml
from PIL import Image, ImageDraw

cv2.setNumThreads(1)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = os.environ.get('TRIEBENFELD_PHOTOS') or os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
MANIFEST = os.path.join(ROOT, 'reference', 'cemeteries', 'photo_folders.yml')
CEM = os.path.join(ROOT, 'cemeteries')


def cr2_info(path):
    """The embedded JPEG, the camera's orientation and the time, read from a CR2's IFD0."""
    with open(path, 'rb') as f:
        hdr = f.read(8)
        if hdr[:2] != b'II':
            raise ValueError('not a little-endian CR2: ' + path)
        off = struct.unpack_from('<I', hdr, 4)[0]
        f.seek(off)
        n = struct.unpack('<H', f.read(2))[0]
        raw = f.read(12 * n)
        tags = {}
        for i in range(n):
            tag, typ, count, val = struct.unpack_from('<HHII', raw, i * 12)
            tags[tag] = (typ, count, val)
        joff, jlen = tags[0x111][2], tags[0x117][2]
        orient = tags[0x112][2] if 0x112 in tags else 1
        taken = None
        if 0x8769 in tags:
            try:
                f.seek(tags[0x8769][2])
                n2 = struct.unpack('<H', f.read(2))[0]
                raw2 = f.read(12 * n2)
                for i in range(n2):
                    tag, typ, count, val = struct.unpack_from('<HHII', raw2, i * 12)
                    if tag == 0x9003:
                        if count <= 4:
                            dt = struct.pack('<I', val)
                        else:
                            f.seek(val)
                            dt = f.read(count)
                        taken = dt.split(b'\x00')[0].decode('ascii', 'replace')
                        break
            except Exception:
                pass
        f.seek(joff)
        jpg = f.read(jlen)
    return jpg, orient, taken


def finish(im):
    """Brightness only, as the Photographs section: the darkest and lightest half per cent to black and
    white, then a light sharpening."""
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)
    L = lab[..., 0].astype(np.float32)
    lo, hi = np.percentile(L, [.5, 99.5])
    L = np.clip((L - lo) / max(hi - lo, 1), 0, 1) * 255
    L = L + .5 * (L - cv2.GaussianBlur(L, (0, 0), 1.2))
    lab[..., 0] = np.clip(L, 0, 255).astype(np.uint8)
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)


def normalize_rotate(value):
    try:
        deg = int(value or 0) % 360
    except (TypeError, ValueError):
        deg = 0
    return deg if deg in (0, 90, 180, 270) else 0


def rotate_im(im, rotate=0):
    """Clockwise by the editor's ruling (cemeteries/<slug>/photos.yml rotate)."""
    deg = normalize_rotate(rotate)
    if deg == 90:
        return cv2.rotate(im, cv2.ROTATE_90_CLOCKWISE)
    if deg == 180:
        return cv2.rotate(im, cv2.ROTATE_180)
    if deg == 270:
        return cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)
    return im


def normalize_straighten(value):
    try:
        deg = float(value or 0)
    except (TypeError, ValueError):
        deg = 0.0
    if abs(deg) < 0.05 or abs(deg) > 45:
        return 0.0
    return round(deg, 2)


def straighten_im(im, straighten=0):
    """Turn a crooked photograph clockwise by `straighten` degrees, the frame
    kept at its size and the picture zoomed just enough to fill it, so the
    corners stay empty of wedges (cemeteries/<slug>/photos.yml straighten)."""
    deg = normalize_straighten(straighten)
    if not deg:
        return im
    h, w = im.shape[:2]
    th = math.radians(deg)
    c, s = math.cos(th), math.sin(th)
    zoom = max((w * c + h * s) / w, (w * s + h * c) / h)
    M = cv2.getRotationMatrix2D((w / 2.0, h / 2.0), -deg, zoom)
    return cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_CUBIC,
                          borderMode=cv2.BORDER_REPLICATE)


def _orient_im(im, orient):
    """Apply a CR2 IFD0 orientation tag when the archive needs it (the editor's own Photos folder)."""
    if orient == 6:
        return cv2.rotate(im, cv2.ROTATE_90_CLOCKWISE)
    if orient == 8:
        return cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)
    if orient == 3:
        return cv2.rotate(im, cv2.ROTATE_180)
    return im


def read_photo(path, apply_cr2_orientation=False):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.cr2':
        jpg, orient, taken = cr2_info(path)
        im = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            raise ValueError('cannot decode the embedded JPEG of ' + path)
        # In the cemetery folder the embedded JPEG is upright as stored; the CR2
        # orientation tag is for raw converters only (docs/CEMETERY_PHOTOS_PLAN.md).
        # The editor's own Photos folder has the opposite case for its 2023 CR2s:
        # the preview is stored sideways and the tag is needed (docs/PLACE_PHOTOS_PLAN.md).
        if apply_cr2_orientation:
            im = _orient_im(im, orient)
        # A photograph the editor turns is turned here by its rotate field (0, 90, 180 or 270).
        return im, taken
    # A camera or phone JPEG: EXIF orientation is the camera's own, and DateTimeOriginal
    # (or ModifyDate) supplies the taken date.
    from PIL import Image, ImageOps
    with Image.open(path) as pil:
        ex = pil.getexif()
        taken = ex.get(36867) or ex.get(306)
        if isinstance(taken, bytes):
            taken = taken.decode('ascii', 'replace')
        pil = ImageOps.exif_transpose(pil).convert('RGB')
        im = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    return im, taken


def rotate_jpeg(jpg_bytes, rotate=0):
    """The embedded JPEG turned for the full-size preview in the linking tool."""
    deg = normalize_rotate(rotate)
    if not deg:
        return jpg_bytes
    im = cv2.imdecode(np.frombuffer(jpg_bytes, np.uint8), cv2.IMREAD_COLOR)
    if im is None:
        raise ValueError('cannot decode the embedded JPEG')
    ok, buf = cv2.imencode('.jpg', rotate_im(im, deg), [int(cv2.IMWRITE_JPEG_QUALITY), 90])
    if not ok:
        raise ValueError('cannot encode the rotated JPEG')
    return buf.tobytes()


def preview_jpeg(path, rotate=0, apply_cr2_orientation=False, straighten=0):
    """A full-size JPEG preview of an original file (CR2 embedded JPEG or camera/phone JPEG),
    with the archive's orientation and the editor's turn applied."""
    ext = os.path.splitext(path)[1].lower()
    deg = normalize_rotate(rotate)
    st = normalize_straighten(straighten)
    if ext == '.cr2':
        jpg, orient, _ = cr2_info(path)
        if not apply_cr2_orientation and not deg and not st:
            return jpg
        im = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            raise ValueError('cannot decode the embedded JPEG')
        if apply_cr2_orientation:
            im = _orient_im(im, orient)
        im = straighten_im(rotate_im(im, deg), st)
        ok, buf = cv2.imencode('.jpg', im, [int(cv2.IMWRITE_JPEG_QUALITY), 90])
        if not ok:
            raise ValueError('cannot encode the rotated JPEG')
        return buf.tobytes()
    from PIL import Image, ImageOps
    with Image.open(path) as pil:
        pil = ImageOps.exif_transpose(pil).convert('RGB')
        im = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    im = straighten_im(rotate_im(im, deg), st)
    ok, buf = cv2.imencode('.jpg', im, [int(cv2.IMWRITE_JPEG_QUALITY), 90])
    if not ok:
        raise ValueError('cannot encode the preview JPEG')
    return buf.tobytes()


def make(path, out_base, rotate=0, apply_cr2_orientation=False, straighten=0):
    im, taken = read_photo(path, apply_cr2_orientation=apply_cr2_orientation)
    im = straighten_im(rotate_im(im, rotate), straighten)
    size = None
    for long_side, name, q in ((1600, out_base + '.jpg', 86), (480, out_base + '-480.jpg', 80)):
        s = min(1, long_side / max(im.shape[:2]))
        v = finish(cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA))
        Image.fromarray(cv2.cvtColor(v, cv2.COLOR_BGR2RGB)).save(
            name, quality=q, optimize=True, progressive=True)
        size = size or [int(v.shape[1]), int(v.shape[0])]
    return size, taken


def dump_photos(slug, entries):
    path = os.path.join(CEM, slug, 'photos.yml')
    lines = [
        f'# The photographs of the cemetery at {slug} (docs/CEMETERY_PHOTOS_PLAN.md).',
        '# Generated by pipeline/cemeteries/prepare_photos.py; status, headstones and',
        '# captions are the editor\'s and are kept when the script runs again.',
        '# status: unassigned | linked (headstone row numbers in this cemetery) | view | hidden',
        '# rotate: clockwise degrees (90, 180 or 270; absent for upright), applied to the web copies',
        '# straighten: clockwise degrees a crooked photograph is levelled by (the editor\'s ruling); absent when straight',
    ]
    if not entries:
        lines.append('[]')
    else:
        for e in entries:
            lines.append(f'- id: {json.dumps(e["id"])}')
            lines.append(f'  file: {json.dumps(e["file"])}')
            if e.get('taken'):
                lines.append(f'  taken: {json.dumps(e["taken"])}')
            lines.append(f'  width: {e["width"]}')
            lines.append(f'  height: {e["height"]}')
            rot = normalize_rotate(e.get('rotate'))
            if rot:
                lines.append(f'  rotate: {rot}')
            st = normalize_straighten(e.get('straighten'))
            if st:
                lines.append(f'  straighten: {st}')
            lines.append(f'  status: {e.get("status", "unassigned")}')
            hs = e.get('headstones') or []
            if hs:
                lines.append('  headstones:')
                for r in hs:
                    lines.append(f'    - {int(r)}')
            else:
                lines.append('  headstones: []')
            for k in ('caption_en', 'caption_de'):
                if e.get(k):
                    lines.append(f'  {k}: {json.dumps(e[k], ensure_ascii=False)}')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


def load_manifest():
    with open(MANIFEST, encoding='utf-8') as f:
        m = yaml.safe_load(f)
    return m, os.environ.get('TRIEBENFELD_CEMETERIES') or m['source_dir']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sheet')
    ap.add_argument('--only')
    ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    manifest, base = load_manifest()
    folders = manifest.get('folders') or {}
    if a.only:
        folders = {k: v for k, v in folders.items() if v['cemetery'] == a.only}
        if not folders:
            sys.exit('no folder for cemetery ' + a.only)
    for folder, cfg in folders.items():
        slug = cfg['cemetery']
        excluded = set(cfg.get('excluded') or [])
        src = os.path.join(base, folder)
        if not os.path.isdir(src):
            sys.exit('not a folder: ' + src)
        cr2s = sorted(f for f in os.listdir(src) if f.lower().endswith('.cr2'))
        kept = [f for f in cr2s if f not in excluded]
        missing_ex = sorted(excluded - set(cr2s))
        if missing_ex:
            print(f'  warning {folder}: excluded file not found: {", ".join(missing_ex)}')
        pp = os.path.join(CEM, slug, 'photos.yml')
        old = []
        if os.path.isfile(pp):
            with open(pp, encoding='utf-8') as f:
                old = yaml.safe_load(f) or []
        old_by_id = {str(e['id']): e for e in old}
        out = os.path.join(REPO, 'cemeteries', slug)
        os.makedirs(out, exist_ok=True)

        def work(fn):
            stem = os.path.splitext(fn)[0]
            prev = old_by_id.get(stem, {})
            rot = normalize_rotate(prev.get('rotate'))
            st = normalize_straighten(prev.get('straighten'))
            (w, h), taken = make(os.path.join(src, fn), os.path.join(out, stem), rot,
                                 straighten=st)
            return stem, fn, w, h, taken, rot, st

        t0 = time.time()
        with ThreadPoolExecutor(a.jobs) as ex:
            results = list(ex.map(work, kept))
        entries = []
        for stem, fn, w, h, taken, rot, st in results:
            prev = old_by_id.get(stem, {})
            e = {
                'id': stem, 'file': fn, 'taken': taken, 'width': w, 'height': h,
                'status': prev.get('status', 'unassigned'),
                'headstones': [int(x) for x in (prev.get('headstones') or [])],
            }
            if rot:
                e['rotate'] = rot
            if st:
                e['straighten'] = st
            for k in ('caption_en', 'caption_de'):
                if prev.get(k):
                    e[k] = prev[k]
            entries.append(e)
        # Keep photographs added to this cemetery from another folder (the editor's own
        # Photos archive, docs/PLACE_PHOTOS_PLAN.md): this script only governs its own manifest.
        have_ids = {str(e['id']) for e in entries}
        for old_e in old:
            if str(old_e.get('id')) not in have_ids:
                entries.append(old_e)
        dump_photos(slug, entries)
        stray = [f for f in os.listdir(out)
                 if f.replace('-480.jpg', '').replace('.jpg', '') not in {e['id'] for e in entries}]
        print(f'{slug}: {len(entries)} photographs ({len(excluded)} excluded) in {time.time() - t0:.1f}s'
              + (f'; stray files: {stray}' if stray else ''))
        if a.sheet:
            os.makedirs(a.sheet, exist_ok=True)
            for n in range(0, len(entries), 12):
                page = Image.new('RGB', (2000, 1530), '#d0f')
                dr = ImageDraw.Draw(page)
                for i, e in enumerate(entries[n:n + 12]):
                    im = Image.open(os.path.join(out, e['id'] + '-480.jpg'))
                    im.thumbnail((480, 480))
                    x, y = i % 4 * 500 + 8, i // 4 * 510 + 20
                    page.paste(im, (x, y))
                    dr.text((x, y - 14), e['id'], fill='white')
                page.save(os.path.join(a.sheet, f'{slug}_{n // 12}.jpg'), quality=90)


if __name__ == '__main__':
    main()
