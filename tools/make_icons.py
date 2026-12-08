#!/usr/bin/env python3
"""生成 PWA 图标：黑底 + 白色光圈 + 红点。纯本地绘制，无外部依赖。"""
from PIL import Image, ImageDraw
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "icons")
os.makedirs(OUT, exist_ok=True)

BG = (10, 10, 11, 255)
RING = (245, 245, 247, 255)
RED = (255, 69, 58, 255)

def make(size, pad_ratio=0.0):
    ss = 4  # 超采样，边缘更顺
    S = size * ss
    img = Image.new("RGBA", (S, S), BG)
    d = ImageDraw.Draw(img)

    cx = cy = S / 2
    r_outer = S * (0.345 - pad_ratio)
    r_inner = r_outer - S * 0.062

    # 外环
    d.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=RING)
    # 挖空
    d.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=BG)
    # 中心红点
    r_dot = S * 0.072
    d.ellipse([cx - r_dot, cy - r_dot, cx + r_dot, cy + r_dot], fill=RED)

    return img.resize((size, size), Image.LANCZOS)

for s in (180, 192, 512, 1024):
    # maskable 版本留更多边距
    img = make(s, pad_ratio=0.055 if s >= 512 else 0.0)
    img.save(os.path.join(OUT, f"icon-{s}.png"))
    print("wrote", os.path.join(OUT, f"icon-{s}.png"))

print("done")
