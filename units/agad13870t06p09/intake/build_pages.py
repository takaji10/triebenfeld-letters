# -*- coding: utf-8 -*-
"""Stage scans 5 and 6 of AGAD 1/387/0/-/t.06 p.09 into pages/ (copies, uncut)."""
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
import unitlib

UNIT = unitlib.one_unit('agad13870t06p09')
os.makedirs(os.path.join(ROOT, 'pages'), exist_ok=True)
rename = {}
for n in (5, 6):
    src = f'{n:02d}.jpg'
    staged = f'AGAD_1_387_0_t06_09_{n:04d}_a1.jpg'
    dst = os.path.join(ROOT, 'pages', staged)
    if not os.path.isfile(dst):
        shutil.copyfile(os.path.join(UNIT.raw_dir, src), dst)
    rename[src] = staged
path = os.path.join(UNIT.dir, 'scan_rename_map.json')
if not os.path.isfile(path):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(rename, f, ensure_ascii=False, indent=1)
        f.write('\n')
