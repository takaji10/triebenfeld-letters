# Stacks named strips into one image for checking. usage: python strips_sheet.py folder out name name ...
import sys
from PIL import Image, ImageDraw

folder, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
ims = []
for n in names:
    im = Image.open('%s/%s.jpg' % (folder, n)).convert('RGB')
    im.thumbnail((1400, 1400))
    ImageDraw.Draw(im).text((8, 8), n, fill='red')
    ims.append(im)
sheet = Image.new('RGB', (1400, sum(i.height + 10 for i in ims)), (255, 0, 255))
y = 0
for i in ims:
    sheet.paste(i, (0, y))
    y += i.height + 10
sheet.save(out, quality=88)
