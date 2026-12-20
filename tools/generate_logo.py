"""Generate the glossary logo and platform launcher images (requires Pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageChops

ROOT = Path(__file__).resolve().parents[1]
GREEN = (88, 204, 2)
S = 4
def logo():
    mask = Image.new("L", (176*S, 232*S))
    d = ImageDraw.Draw(mask)
    def box(b):
        return tuple(round(v*S) for v in b)
    def rounded(b, r, fill):
        d.rounded_rectangle(box(b), radius=r*S, fill=fill)
    rounded((16, 32, 176, 232), 24, 255)
    rounded((0, 0, 160, 232), 24, 255)
    rounded((16, 16, 144, 32), 8, 0)
    d.rectangle(box((136, 24, 144, 32)), fill=0)
    d.line(box((40, 184, 84, 140)), fill=0, width=16*S)
    for x,y in [(40,184),(84,140)]:
        d.ellipse(box((x-8,y-8,x+8,y+8)), fill=0)
    d.ellipse(box((64,80,144,160)), fill=0)
    d.ellipse(box((80,96,128,144)), fill=255)
    result = Image.new("RGBA", mask.size, GREEN + (255,))
    result.putalpha(mask)
    return result

mark = logo()
mark.resize((352,464), Image.Resampling.LANCZOS).save(ROOT / "assets/branding/glossary_logo.png")

def launcher(size, adaptive=False):
    scale = 4
    n = size*scale
    canvas = Image.new("RGBA", (n,n), (0,0,0,0))
    if not adaptive:
        d = ImageDraw.Draw(canvas)
        d.rounded_rectangle((0,0,n-1,n-1), radius=round(n*.20), fill="white")
    # Adaptive icon artwork fits within Android's central safe area.
    h = round(n * (.54 if adaptive else .76))
    w = round(h*176/232)
    im = mark.resize((w,h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(im, ((n-w)//2,(n-h)//2))
    return canvas.resize((size,size), Image.Resampling.LANCZOS)

res = ROOT / "android/app/src/main/res"
for density, size in {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}.items():
    launcher(size).save(res / f"mipmap-{density}/ic_launcher.png")
launcher(256).save(ROOT / "windows/runner/resources/app_icon.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
