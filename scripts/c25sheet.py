import sys, glob, os
from PIL import Image, ImageDraw
d, out, cols = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6
fs = sorted(glob.glob(d + '/*.jpg')); tw, th = 270, 480
rows = (len(fs) + cols - 1) // cols; c = Image.new('RGB', (cols * tw, rows * th))
for k, f in enumerate(fs):
    im = Image.open(f).resize((tw, th)); ImageDraw.Draw(im).text((6, 4), os.path.basename(f)[1:6], fill=(255, 255, 0)); c.paste(im, ((k % cols) * tw, (k // cols) * th))
c.save(out, quality=82)
