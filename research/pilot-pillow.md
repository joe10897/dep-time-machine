# dep-time-machine report

Snippet: `research/probes/pillow_probe.py`  ·  Eras: `research/probes/eras_pillow.json`

# dep-time-machine results

## Summary

Era                                                                         | Exit | Stdout   | Stderr  | Warnings | Time  | Installed     
--------------------------------------------------------------------------- | ---- | -------- | ------- | -------- | ----- | --------------
2021 (pillow 10.0 (earliest linux cp312; 2021 8.4.0 uninstallable on 3.12)) | 0    | 27 lines | 0 lines | 0        | 0.13s | pillow==10.0.0
2024 (pillow 11.0)                                                          | 0    | 27 lines | 0 lines | 0        | 0.51s | pillow==11.0.0
2026 (pillow 13.0)                                                          | 0    | 27 lines | 0 lines | 0        | 0.51s | pillow==13.0.0

## Warnings

No warnings captured in stderr.

## 2021 (pillow 10.0 (earliest linux cp312; 2021 8.4.0 uninstallable on 3.12))

Exit code: 0  |  0.13s  |  pillow==10.0.0

### stdout
```
new mode/size: RGB (10, 8)
pixel: (255, 0, 0)
bands: ('R', 'G', 'B')
PNG bytes: 75
JPEG bytes: 633
BMP bytes: 310
GIF bytes: 56
webp supported: True
png extension maps to: PNG
avif extension maps to: None
convert L pixel: 76
convert RGBA pixel: (255, 0, 0, 255)
convert CMYK pixel: (0, 255, 255, 0)
has Resampling enum: True
NEAREST value: 0
BILINEAR value: 2
gradient size/mode: (256, 256) L
resized corner pixels: 9 246
transpose flip value: 0
default font type: ImageFont
textbbox Hello: (0, 0, 30, 11)
textlength Hello: 30
bad data raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x7d0b765866b0>
truncated raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x7d0b764712b0>
point pixel: 200
histogram len/sum/peak: 256 16 100
rgba jpeg raises: OSError cannot write mode RGBA as JPEG
```

## 2024 (pillow 11.0)

Exit code: 0  |  0.51s  |  pillow==11.0.0

### stdout
```
new mode/size: RGB (10, 8)
pixel: (255, 0, 0)
bands: ('R', 'G', 'B')
PNG bytes: 75
JPEG bytes: 633
BMP bytes: 310
GIF bytes: 56
webp supported: True
png extension maps to: PNG
avif extension maps to: None
convert L pixel: 76
convert RGBA pixel: (255, 0, 0, 255)
convert CMYK pixel: (0, 255, 255, 0)
has Resampling enum: True
NEAREST value: 0
BILINEAR value: 2
gradient size/mode: (256, 256) L
resized corner pixels: 9 246
transpose flip value: 0
default font type: FreeTypeFont
textbbox Hello: (0, 2, 25, 10)
textlength Hello: 25.0
bad data raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x7d0ec937f010>
truncated raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x7d0ec937f1a0>
point pixel: 200
histogram len/sum/peak: 256 16 100
rgba jpeg raises: OSError cannot write mode RGBA as JPEG
```

## 2026 (pillow 13.0)

Exit code: 0  |  0.51s  |  pillow==13.0.0

### stdout
```
new mode/size: RGB (10, 8)
pixel: (255, 0, 0)
bands: ('R', 'G', 'B')
PNG bytes: 75
JPEG bytes: 633
BMP bytes: 310
GIF bytes: 56
webp supported: True
png extension maps to: PNG
avif extension maps to: AVIF
convert L pixel: 76
convert RGBA pixel: (255, 0, 0, 255)
convert CMYK pixel: (0, 255, 255, 0)
has Resampling enum: True
NEAREST value: 0
BILINEAR value: 2
gradient size/mode: (256, 256) L
resized corner pixels: 9 246
transpose flip value: 0
default font type: FreeTypeFont
textbbox Hello: (0, 2, 25, 10)
textlength Hello: 25.0
bad data raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x763c17d358a0>
truncated raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x763c17d35a80>
point pixel: 200
histogram len/sum/peak: 256 16 100
rgba jpeg raises: OSError cannot write mode RGBA as JPEG
```

## Diffs (consecutive eras)

--- stdout: 2021 (pillow 10.0 (earliest linux cp312; 2021 8.4.0 uninstallable on 3.12)) → 2024 (pillow 11.0) ---
--- 2021 (pillow 10.0 (earliest linux cp312; 2021 8.4.0 uninstallable on 3.12)) stdout
+++ 2024 (pillow 11.0) stdout
@@ -17,9 +17,9 @@
 gradient size/mode: (256, 256) L
 resized corner pixels: 9 246
 transpose flip value: 0
-default font type: ImageFont
-textbbox Hello: (0, 0, 30, 11)
-textlength Hello: 30
+default font type: FreeTypeFont
+textbbox Hello: (0, 2, 25, 10)
+textlength Hello: 25.0
 bad data raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x...>
 truncated raises: UnidentifiedImageError cannot identify image file <_io.BytesIO object at 0x...>
 point pixel: 200

--- stderr: 2021 (pillow 10.0 (earliest linux cp312; 2021 8.4.0 uninstallable on 3.12)) → 2024 (pillow 11.0): identical ---

--- stdout: 2024 (pillow 11.0) → 2026 (pillow 13.0) ---
--- 2024 (pillow 11.0) stdout
+++ 2026 (pillow 13.0) stdout
@@ -7,7 +7,7 @@
 GIF bytes: 56
 webp supported: True
 png extension maps to: PNG
-avif extension maps to: None
+avif extension maps to: AVIF
 convert L pixel: 76
 convert RGBA pixel: (255, 0, 0, 255)
 convert CMYK pixel: (0, 255, 255, 0)

--- stderr: 2024 (pillow 11.0) → 2026 (pillow 13.0): identical ---
