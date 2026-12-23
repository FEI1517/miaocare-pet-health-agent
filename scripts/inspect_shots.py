from PIL import Image
from pathlib import Path
for p in sorted(Path('research/shots').glob('raw_*.webp')):
    im=Image.open(p).convert('RGB')
    w,h=im.size
    # find where left sidebar dark region starts
    start=None
    for y in range(h):
        r,g,b=im.getpixel((10,y))
        if r<90 and g<70 and b<90:
            start=y; break
    print(p.name, im.size, 'sidebar_start',start)
