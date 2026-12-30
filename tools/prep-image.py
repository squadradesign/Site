#!/usr/bin/env python3
"""Prepares a project image: crops to the right proportion, resizes,
saves JPG (quality 85, under 500 KB) and a WebP copy in assets/projects/.

    python3 tools/prep-image.py <photo> <name.jpg> <full|pair|portrait|43|native>

full = 16:9 2400x1350 (cover and image-full) · pair = 1:1 1200x1200 · portrait = 4:5 1200x1500 · 43 = 4:3 1600x1200 · native = keeps the photo's own proportion (no crop), max 1500 px
"""
import os, sys
from PIL import Image, ImageOps

SIZES = {'full': (2400, 1350), 'pair': (1200, 1200), 'portrait': (1200, 1500), '43': (1600, 1200)}
src, name, kind = sys.argv[1], sys.argv[2], sys.argv[3]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(root, 'assets', 'projects', name)
im = ImageOps.exif_transpose(Image.open(src))
if im.mode in ('RGBA', 'LA', 'P'):  # transparent corners become the page color
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (251, 252, 255, 255))
    im = Image.alpha_composite(bg, im)
im = im.convert('RGB')
if kind == 'native':
    scale = min(1, 1500 / im.width, 1500 / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
else:
    W, H = SIZES[kind]
    scale = min(1, im.width / W, im.height / H)  # never upscale
    W, H = round(W * scale), round(H * scale)
    im = ImageOps.fit(im, (W, H), Image.LANCZOS)
q = 85
while True:
    im.save(out, 'JPEG', quality=q, progressive=True, optimize=True)
    if os.path.getsize(out) < 500 * 1024 or q <= 60: break
    q -= 5
im.save(os.path.splitext(out)[0] + '.webp', 'WEBP', quality=80)
print(out, os.path.getsize(out) // 1024, 'KB, quality', q)
