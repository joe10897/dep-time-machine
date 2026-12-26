"""Probe: pillow behaviour across eras (offline, deterministic).

In-memory image creation, format encoding sizes, mode conversion,
resampling constants, error paths on bad data.

Note: Pillow 8.4.0 (2021) has no cp312 wheel, so the 2021 era slot uses
10.0.0, the earliest release with linux cp312 wheels
(9.5.0 shipped cp312 wheels for Windows only; its sdist fails to build).
"""
import io

from PIL import Image, ImageDraw, ImageFont, features

# 1. creation + pixel access
img = Image.new("RGB", (10, 8), (255, 0, 0))
print("new mode/size:", img.mode, img.size)
print("pixel:", img.getpixel((0, 0)))
print("bands:", img.getbands())

# 2. format encoding sizes (bundled codecs)
for fmt in ("PNG", "JPEG", "BMP", "GIF"):
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    print(f"{fmt} bytes:", len(buf.getvalue()))
print("webp supported:", features.check("webp"))
print("png extension maps to:", Image.registered_extensions().get(".png"))
print("avif extension maps to:", Image.registered_extensions().get(".avif"))

# 3. mode conversion values
print("convert L pixel:", img.convert("L").getpixel((0, 0)))
print("convert RGBA pixel:", img.convert("RGBA").getpixel((0, 0)))
print("convert CMYK pixel:", img.convert("CMYK").getpixel((0, 0)))

# 4. resampling constants + resize behaviour
print("has Resampling enum:", hasattr(Image, "Resampling"))
print("NEAREST value:", Image.NEAREST)
print("BILINEAR value:", Image.BILINEAR)
gradient = Image.linear_gradient("L")
print("gradient size/mode:", gradient.size, gradient.mode)
small = gradient.resize((16, 16), Image.BILINEAR)
print("resized corner pixels:", small.getpixel((0, 0)), small.getpixel((15, 15)))
print("transpose flip value:", Image.Transpose.FLIP_LEFT_RIGHT if hasattr(Image, "Transpose") else "missing")

# 5. drawing + default font metrics
canvas = Image.new("RGB", (100, 40), "white")
draw = ImageDraw.Draw(canvas)
font = ImageFont.load_default()
print("default font type:", type(font).__name__)
print("textbbox Hello:", draw.textbbox((0, 0), "Hello", font=font))
print("textlength Hello:", draw.textlength("Hello", font=font))

# 6. bad data error paths
try:
    Image.open(io.BytesIO(b"not an image at all"))
    print("bad data: no error")
except Exception as exc:
    print("bad data raises:", type(exc).__name__, str(exc)[:140])

buf = io.BytesIO()
img.save(buf, format="PNG")
truncated = buf.getvalue()[:40]
try:
    broken = Image.open(io.BytesIO(truncated))
    broken.load()
    print("truncated: no error", broken.size)
except Exception as exc:
    print("truncated raises:", type(exc).__name__, str(exc)[:140])

# 7. point operation + histogram
gray = Image.new("L", (4, 4), 100)
print("point pixel:", gray.point(lambda p: p * 2).getpixel((0, 0)))
hist = gray.histogram()
print("histogram len/sum/peak:", len(hist), sum(hist), hist.index(max(hist)))

# 8. save with unsupported mode/format combination
try:
    out = io.BytesIO()
    Image.new("RGBA", (4, 4), (0, 0, 0, 0)).save(out, format="JPEG")
    print("rgba jpeg: saved", len(out.getvalue()))
except Exception as exc:
    print("rgba jpeg raises:", type(exc).__name__, str(exc)[:140])
