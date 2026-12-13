# Strips for the small draft hand: the text column at full resolution, the margin column separately.
import glob
import os
import shutil
from PIL import Image

src = r'C:/Users/Tersnaus/Downloads/74371_Lacko/I_HA_Rep_7_C_Nr_1413/processed'
out = r'C:/Users/Tersnaus/AppData/Local/Temp/claude/s/421235077233/scratchpad/dr'
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
for suffix in ['0002_a2', '0004_a2', '0010_a2', '0011_a1', '0014_a2', '0019_a2', '0020_a2', '0021_a2', '0030_a2']:
    im = Image.open(glob.glob('%s/*_%s.jpg' % (src, suffix))[0]).convert('RGB')
    w, h = im.size
    x0 = int(w * 0.36) if suffix != '0011_a1' else 0
    y, k = 0, 1
    while y < h - 100:
        band = im.crop((x0, y, w, min(h, y + 500)))
        if band.width > 1800:
            band = band.resize((1800, round(band.height * 1800 / band.width)), Image.LANCZOS)
        band.save('%s/%s_%02d.jpg' % (out, suffix, k), quality=90)
        y += 430
        k += 1
    margin = im.crop((0, 0, int(w * 0.45), h))
    margin.thumbnail((1000, 2000))
    margin.save('%s/%s_margin.jpg' % (out, suffix), quality=88)
    whole = im.copy()
    whole.thumbnail((1200, 1900))
    whole.save('%s/%s_whole.jpg' % (out, suffix), quality=85)
    print(suffix, k - 1)
