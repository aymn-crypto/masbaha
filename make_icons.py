import math, os
from PIL import Image, ImageDraw
os.makedirs('assets', exist_ok=True)
S = 2048
def ring(size, rf, bead):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = size / 2; R = size * rf; n = 24
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2
        x, y = c + R * math.cos(a), c + R * math.sin(a)
        r = bead * (1.55 if i == 0 else 1)
        col = (214, 176, 92, 255) if i == 0 else (245, 250, 248, 255)
        d.ellipse([x + r*.08 - r, y + r*.12 - r, x + r*.08 + r, y + r*.12 + r], fill=(0, 0, 0, 50))
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        d.ellipse([x - r*.55, y - r*.65, x - r*.05, y - r*.2], fill=(255, 255, 255, 90))
    return im
def grad(size):
    im = Image.new('RGB', (size, size)); px = im.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * size)
            px[x, y] = (int(58 - 18*t), int(104 - 30*t), int(88 - 26*t))
    return im
bg = grad(256).resize((S, S), Image.BILINEAR).convert('RGBA')
fg = ring(S, .215, S * .032)
save = lambda im, p, s: im.resize((s, s), Image.LANCZOS).save(p)
save(bg, 'assets/icon-background.png', 1024)
save(fg, 'assets/icon-foreground.png', 1024)
full = bg.copy(); full.alpha_composite(fg); save(full, 'assets/icon-only.png', 1024)
sp = grad(256).resize((2732, 2732), Image.BILINEAR).convert('RGBA')
sp.alpha_composite(ring(2732, .1, 2732 * .014))
sp.save('assets/splash.png'); sp.save('assets/splash-dark.png')
