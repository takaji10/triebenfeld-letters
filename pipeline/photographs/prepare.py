# -*- coding: utf-8 -*-
"""The archival photographs: straighten, crop, levels, web copies (docs/PHOTOGRAPHS_PLAN.md, section 2).

    python pipeline/photographs/prepare.py <slug> --propose   # find angle and crop, write crops.json
    python pipeline/photographs/prepare.py <slug>             # make the pictures from crops.json
    python pipeline/photographs/prepare.py <slug> --sheet DIR # contact sheets of the results, to look at

Reads  photographs/<slug>/collection.yml (raw_dir) and photos.yml (id, file, detail).
Writes photographs/<slug>/crops.json, and in the repository triebenfeld-photos beside this one (or where
TRIEBENFELD_PHOTOS points) <slug>/<id>.jpg, 1600 pixels on the long side, and <slug>/<id>-480.jpg.
photographs/<slug>/sizes.json gives each picture's width and height, for the page.

crops.json: {id: {angle, box: [left, top, right, bottom] as fractions of the turned original, by, flags}}.
An entry whose `by` is not "script" was set by eye or by the editor and is never proposed again.
The originals are only read. The picture is turned once by a small angle, cropped, its brightness stretched and
lightly sharpened; the colour is left alone, and nothing is retouched.
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np, yaml
from PIL import Image, ImageDraw

cv2.setNumThreads(1)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = os.environ.get('TRIEBENFELD_PHOTOS') or os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
WORK = 1400            # the long side, in pixels, at which edges are looked for


def load(slug):
    d = os.path.join(ROOT, 'photographs', slug)
    with open(os.path.join(d, 'collection.yml'), encoding='utf-8') as f:
        c = yaml.safe_load(f)
    with open(os.path.join(d, 'photos.yml'), encoding='utf-8') as f:
        photos = yaml.safe_load(f)
    raw = os.path.expanduser(c['raw_dir'])
    files = {}
    for p in photos:
        files[p['id']] = os.path.join(raw, p['file'])
        if p.get('detail'):
            files[p['detail']['id']] = os.path.join(raw, p['detail']['file'])
    return d, files


def read(path):
    im = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR)
    assert im is not None, path
    return im


def turn(im, angle, centre=None):
    h, w = im.shape[:2]
    m = cv2.getRotationMatrix2D(centre or (w / 2, h / 2), angle, 1)
    return cv2.warpAffine(im, m, (w, h), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0))


def depth(lines, white):
    """How far the border reaches in from one side, looked for in five stretches of that side (a curled
    print's border is not straight). None for a stretch with no border."""
    lim = int(lines.shape[0] * .14)
    out = []
    for seg in np.array_split(lines[:, lines.shape[1] // 14:-(lines.shape[1] // 14)], 5, axis=1):
        paper = [i for i in range(lim) if (seg[i] < white - 28).mean() < .15]
        out.append(paper[-1] + 1 if len(paper) > 8 else None)
    return out


def propose(path):
    im = read(path)
    s = WORK / max(im.shape[:2])
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    m = (cv2.GaussianBlur(g, (9, 9), 0) > 95).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25)))
    big = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
    angle = cv2.minAreaRect(cv2.convexHull(big))[2]
    angle = (angle + 45) % 90 - 45          # OpenCV answers near -90 as well as near 0
    flags = []
    if abs(angle) > 4:
        flags.append(f'angle {angle:.1f} not used')
        angle = 0.0
    r = cv2.cvtColor(turn(im, angle), cv2.COLOR_BGR2GRAY)
    x, y, w, h = cv2.boundingRect(cv2.transform(big.astype(np.float32), cv2.getRotationMatrix2D(
        (im.shape[1] / 2, im.shape[0] / 2), angle, 1)).astype(np.int32))
    x, y = max(x, 0), max(y, 0)
    q = r[y:y + h, x:x + w].astype(float)
    h, w = q.shape
    white = np.percentile(q, 97)
    sides = {'top': depth(q, white), 'right': depth(q.T[::-1], white),
             'bottom': depth(q[::-1], white), 'left': depth(q.T, white)}
    known = [v for seg in sides.values() for v in seg if v]
    usual = float(np.median(known)) if len(known) >= 6 else 0
    cut = {}
    for name, seg in sides.items():
        ok = [v for v in seg if v and v <= usual * 1.6]
        deep = [v for v in seg if v and v > usual * 1.6]
        if usual and len(ok) >= 2:
            cut[name] = max(ok) + 5
        elif usual and deep:                # a pale sky, or a wide white foot: a person looks
            cut[name] = usual + 8
            flags.append(f'{name}: border or pale picture?')
        else:                               # no border on this side: only the paper's own edge
            cut[name] = 10
    if len(deep_all := [n for n, seg in sides.items() if sum(v is None for v in seg) >= 4]) == 4:
        flags.append('no border')
    H, W = r.shape
    box = [(x + cut['left']) / W, (y + cut['top']) / H, (x + w - cut['right']) / W, (y + h - cut['bottom']) / H]
    return {'angle': round(float(angle), 2), 'box': [round(float(b), 4) for b in box], 'by': 'script', 'flags': flags}


def finish(im):
    """Brightness only: the darkest and lightest half per cent to black and white, then a light sharpening."""
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)
    L = lab[..., 0].astype(np.float32)
    lo, hi = np.percentile(L, [.5, 99.5])
    L = np.clip((L - lo) / max(hi - lo, 1), 0, 1) * 255
    L = L + .5 * (L - cv2.GaussianBlur(L, (0, 0), 1.2))
    lab[..., 0] = np.clip(L, 0, 255).astype(np.uint8)
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)


def make(path, crop, out):
    r = turn(read(path), crop['angle'])
    H, W = r.shape[:2]
    a, b, c, d = crop['box']
    r = r[round(b * H):round(d * H), round(a * W):round(c * W)]
    size = None
    for long_side, name, q in ((1600, out + '.jpg', 86), (480, out + '-480.jpg', 80)):
        s = min(1, long_side / max(r.shape[:2]))
        v = finish(cv2.resize(r, None, fx=s, fy=s, interpolation=cv2.INTER_AREA))
        Image.fromarray(cv2.cvtColor(v, cv2.COLOR_BGR2RGB)).save(name, quality=q, optimize=True, progressive=True)
        size = size or [v.shape[1], v.shape[0]]
    return size


def dump(path, data):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('{\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}'
                                   for k, v in data.items()) + '\n}\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('slug')
    ap.add_argument('--propose', action='store_true')
    ap.add_argument('--sheet')
    a = ap.parse_args()
    d, files = load(a.slug)
    cp = os.path.join(d, 'crops.json')
    crops = json.load(open(cp, encoding='utf-8')) if os.path.exists(cp) else {}
    out = os.path.join(REPO, a.slug)
    with ThreadPoolExecutor(6) as ex:
        if a.propose:
            todo = [k for k in files if crops.get(k, {}).get('by', 'script') == 'script']
            crops.update(zip(todo, ex.map(lambda k: propose(files[k]), todo)))
            dump(cp, {k: crops[k] for k in files})
            for k in todo:
                print(k, crops[k]['angle'], '; '.join(crops[k]['flags']))
        elif not a.sheet:
            missing = [k for k in files if k not in crops]
            if missing:
                sys.exit('no crop for ' + ', '.join(missing) + ': run --propose')
            os.makedirs(out, exist_ok=True)
            sizes = dict(zip(files, ex.map(lambda k: make(files[k], crops[k], os.path.join(out, k)), files)))
            dump(os.path.join(d, 'sizes.json'), sizes)
            stray = [f for f in os.listdir(out) if f.replace('-480.jpg', '').replace('.jpg', '') not in files]
            print(len(files), 'pictures in', out, '; not in photos.yml:', stray or 'none')
    if a.sheet:
        ids = list(files)
        for n in range(0, len(ids), 12):
            page = Image.new('RGB', (2000, 1530), '#d0f')
            dr = ImageDraw.Draw(page)
            for i, k in enumerate(ids[n:n + 12]):
                im = Image.open(os.path.join(out, k + '.jpg'))
                im.thumbnail((480, 480))
                x, y = i % 4 * 500 + 8, i // 4 * 510 + 20
                page.paste(im, (x, y))
                dr.text((x, y - 14), k, fill='white')
            page.save(os.path.join(a.sheet, f'{a.slug}_{n // 12}.jpg'), quality=90)


if __name__ == '__main__':
    main()
