#!/usr/bin/env python3
"""Run this to generate icon PNGs if you have Pillow installed: pip install Pillow"""
try:
    from PIL import Image, ImageDraw, ImageFont
    for size in [192, 512]:
        img = Image.new('RGB', (size, size), '#0d0d0d')
        draw = ImageDraw.Draw(img)
        # Draw a green circle
        m = size // 8
        draw.ellipse([m, m, size-m, size-m], fill='#1db954')
        # Draw music note shape
        s = size // 2
        x, y = size//2 - s//4, size//2 - s//3
        draw.rectangle([x, y, x+s//6, y+s//2], fill='white')
        draw.rectangle([x+s//4, y-s//6, x+s//4+s//6, y+s//3], fill='white')
        draw.ellipse([x-s//8, y+s//2-s//8, x+s//4, y+s//2+s//8], fill='white')
        draw.ellipse([x+s//8, y+s//3-s//8, x+s//2, y+s//3+s//8], fill='white')
        img.save(f'icon-{size}.png')
    print("Icons generated!")
except ImportError:
    print("Pillow not available — icons skipped. App still works without them.")
