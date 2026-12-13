"""Contact sheet of a few frames of each GIF, for eyeballing: python tools/sheet.py out.png"""
import os, sys
from PIL import Image, ImageSequence

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', sys.argv[2] if len(sys.argv) > 2 else 'v5')
rows = []
for n in sorted(os.listdir(A)):
    if not n.endswith('.gif'):
        continue
    fr = [f.convert('RGB') for f in ImageSequence.Iterator(Image.open(os.path.join(A, n)))]
    pick = [fr[i * len(fr) // 4] for i in range(4)]
    s = .5 if pick[0].width > 600 else 1
    pick = [p.resize((int(p.width * s), int(p.height * s)), Image.NEAREST) for p in pick]
    rows.append(pick)
W = max(sum(p.width + 8 for p in r) for r in rows)
H = sum(r[0].height + 8 for r in rows)
out = Image.new('RGB', (W, H), (255, 255, 255))
y = 0
for r in rows:
    x = 0
    for p in r:
        out.paste(p, (x, y)); x += p.width + 8
    y += r[0].height + 8
out.save(sys.argv[1])
