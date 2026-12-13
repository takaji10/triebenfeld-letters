# -*- coding: utf-8 -*-
"""How the scans of I. HA Rep. 74, Nr. 4680 become this unit's page images.

    python units/iharep74nr4680/intake/holding.py --crop    # cut the page images (raw_dir/processed/)
    ... --sheet                                       # the fold page (review/iharep74nr4680/folds/index.html)

The page folds and edges here are first proposals; the editor's saved folds
in intake/folds.json win over them (courtbook.placed). The text part of this
script is added when the holding is transcribed.

The scans: the archive's own, 42 of them (the order's folder 74371_Lacko; its
Auftragsblatt is ignored, editor 2026-12-13). Not staged: a blank side, the
archive's slips, the back cover, and a side that another scan shows whole
where this one has it covered by a flap or a loose sheet (0002 is the cover again; 0030 repeats the margin of 0028 under a slip).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(UNIT_DIR))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'intake'))
import courtbook  # noqa: E402

SLUG = 'iharep74nr4680'
REF = 'I. HA Rep. 74, Nr. 4680'
PREFIX = 'I_HA_Rep_74_Nr_4680_'
RAW = r'C:\Users\Tersnaus\Downloads\74371_Lacko\I_HA_Rep_74_Nr_4680'


def _p(s):
    return PREFIX + s


# (scan, proposed fold or None for one page, which sides are pages)
PLAN = [
    ('0001', None, '1'),
    ('0002', None, '-'),
    ('0003', 2735, 'R'),
    ('0004', 2738, 'R'),
    ('0005', 2770, 'R'),
    ('0006', 2721, 'LR'),
    ('0007', 2749, 'LR'),
    ('0008', 2755, 'LR'),
    ('0009', 2754, 'LR'),
    ('0010', 2751, 'LR'),
    ('0011', 2734, 'L'),
    ('0012', 2736, '-'),
    ('0013', 2731, '-'),
    ('0014', 2738, 'R'),
    ('0015', 2744, 'LR'),
    ('0016', 2757, 'LR'),
    ('0017', 2759, 'LR'),
    ('0018', 2773, 'LR'),
    ('0019', 2781, 'LR'),
    ('0020', 2771, 'LR'),
    ('0021', 2760, 'LR'),
    ('0022', 2772, 'LR'),
    ('0023', 2784, 'LR'),
    ('0024', 2780, 'LR'),
    ('0025', 2779, 'LR'),
    ('0026', 2783, 'LR'),
    ('0027', 2782, 'LR'),
    ('0028', 2800, 'LR'),
    ('0029', 2792, 'L'),
    ('0030', 2802, '-'),
    ('0031', 2807, 'R'),
    ('0032', 2815, 'LR'),
    ('0033', 2810, 'LR'),
    ('0034', 2817, 'LR'),
    ('0035', 2798, 'L'),
    ('0036', 2817, '-'),
    ('0037', 2819, 'R'),
    ('0038', 2791, 'LR'),
    ('0039', 2815, 'LR'),
    ('0040', 2815, 'R'),
    ('0041', 2863, '-'),
    ('0042', None, '-'),
]
SCANS, SKIP = [], set()
for n, fold, keep in PLAN:
    if fold is None:
        SCANS.append((_p(n + '.jpg'), None, _p(n + '_a'), None))
        SKIP |= {_p(n + '_a')} if keep == '-' else set()
    else:
        SCANS.append((_p(n + '.jpg'), fold, _p(n + '_a1'), _p(n + '_a2')))
        SKIP |= {_p(n + '_a1')} if 'L' not in keep else set()
        SKIP |= {_p(n + '_a2')} if 'R' not in keep else set()
TURN_PAGES = ()       # pages turned 180 degrees after the cut
NOTE = 'A side marked "left out" is not cut; the green lines are the page edges kept.'


def edges():
    from PIL import Image
    out = {}
    for name, *_ in SCANS:
        with Image.open(os.path.join(RAW, name)) as im:
            out[name] = (30, im.width - 150)     # inside the dark ground, short of the ruler
    return out


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    arg = sys.argv[1:]
    scans = courtbook.placed(HERE, SCANS, edges())
    if '--crop' in arg:
        courtbook.cut(RAW, scans, SKIP, keep_skipped=False)
        from PIL import Image
        for pid in TURN_PAGES:
            p = os.path.join(RAW, 'processed', pid + '.jpg')
            with Image.open(p) as im:
                turned = im.rotate(180)
            turned.save(p, quality=92)
    if '--sheet' in arg:
        courtbook.fold_sheet(ROOT, SLUG, REF, RAW, scans, SKIP, note=NOTE)


if __name__ == '__main__':
    main()
