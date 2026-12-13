# -*- coding: utf-8 -*-
"""How the scans of I. HA GR, Rep. 7 C, Nr. 1413 become this unit's page images.

    python units/ihagrrep7cnr1413/intake/holding.py --crop    # cut the page images (raw_dir/processed/)
    ... --sheet                                       # the fold page (review/ihagrrep7cnr1413/folds/index.html)

The page folds and edges here are first proposals; the editor's saved folds
in intake/folds.json win over them (courtbook.placed). The text part of this
script is added when the holding is transcribed.

The scans: the archive's own, 33 of them (the order's folder 74371_Lacko; its
Auftragsblatt is ignored, editor 2026-12-13). Not staged: a blank side, the
archive's slips, the back cover, and a side that another scan shows whole
where this one has it covered by a flap or a loose sheet (0008 right and 0009 are under a flap; 0031 to 0033 hold no page).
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

SLUG = 'ihagrrep7cnr1413'
REF = 'I. HA GR, Rep. 7 C, Nr. 1413'
PREFIX = 'I_HA_Rep_7_C_Nr_1413_'
RAW = r'C:\Users\Tersnaus\Downloads\74371_Lacko\I_HA_Rep_7_C_Nr_1413'


def _p(s):
    return PREFIX + s


# (scan, proposed fold or None for one page, which sides are pages)
PLAN = [
    ('0001', None, '1'),
    ('0002', 2672, 'R'),
    ('0003', 2684, 'R'),
    ('0004', 2674, 'R'),
    ('0005', 2691, 'R'),
    ('0006', 2662, 'R'),
    ('0007', 2697, 'LR'),
    ('0008', 2679, 'L'),
    ('0009', 2721, '-'),
    ('0010', 2682, 'R'),
    ('0011', 2716, 'LR'),
    ('0012', 2630, 'LR'),
    ('0013', 2644, 'L'),
    ('0014', 2705, 'R'),
    ('0015', 2712, 'R'),
    ('0016', 2710, 'LR'),
    ('0017', 2727, 'LR'),
    ('0018', 2733, 'L'),
    ('0019', 2733, 'R'),
    ('0020', 2721, 'R'),
    ('0021', 2712, 'R'),
    ('0022', 2695, 'R'),
    ('0023', 2722, 'LR'),
    ('0024', 2729, 'L'),
    ('0025', 2732, 'R'),
    ('0026', 2735, 'LR'),
    ('0027', 2738, 'R'),
    ('0028', 2751, 'LR'),
    ('0029', 2758, 'R'),
    ('0030', 2751, 'LR'),
    ('0031', 2772, '-'),
    ('0032', 2751, '-'),
    ('0033', None, '-'),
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
