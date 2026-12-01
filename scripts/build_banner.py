#!/usr/bin/env python3
"""Generate assets/banner.png for itba-agent-skills.

Minimalist editorial split-banner style:
- Soft cool off-white canvas (#EEF2F6 -> #F8FAFC -> #EEF2F6)
- Left column: tracked uppercase mono eyebrow + bold 2-line deep-ink title (#0F172A)
- Center: single 1px hairline vertical divider (#CBD5E1)
- Right column: airy minimalist Emerald (#059669) line-art BPMN / Spec flow motif
- Rendered at 2x supersampling and downsampled with LANCZOS.
"""

from __future__ import annotations

import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(ROOT, "assets", "banner.png")

SANS_BOLD = "/usr/share/fonts/noto/NotoSans-Bold.ttf"
MONO_REG = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Regular.ttf"
MONO_BOLD = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Bold.ttf"


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_dashed_arc(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    peak_y: float,
    color: tuple[int, int, int, int],
    width: int,
    steps: int = 36,
) -> None:
    """Draw a smooth dashed quadratic Bezier arc from (x0, y0) to (x1, y1)."""
    cx = (x0 + x1) * 0.5
    cy = 2 * peak_y - 0.5 * (y0 + y1)
    pts = []
    for i in range(steps + 1):
        t = i / steps
        px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t**2 * x1
        py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t**2 * y1
        pts.append((px, py))
    for i in range(0, len(pts) - 1, 2):
        draw.line([pts[i], pts[i + 1]], fill=color, width=width)


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    S = 2
    W, H = 1200 * S, 360 * S

    # Soft cool off-white studio gradient (#EEF2F5 -> #F8FAFC -> #EDF1F5)
    im = Image.new("RGBA", (W, H), (242, 245, 248, 255))
    draw = ImageDraw.Draw(im)
    for x in range(W):
        t = x / (W - 1)
        # Subtle brighter center
        bell = math.sin(math.pi * t)
        r = int(236 + 13 * bell)
        g = int(240 + 11 * bell)
        b = int(243 + 10 * bell)
        draw.line([(x, 0), (x, H)], fill=(r, g, b, 255))

    # --- LEFT COLUMN (Left-aligned editorial typography) ---
    f_eyebrow = load_font(MONO_REG, 17 * S)
    f_title = load_font(SANS_BOLD, 68 * S)

    lx = 92 * S
    eyebrow = "AGENTSKILLS.IO  ·  EN / VI  /  ITBA SUITE"
    draw.text((lx, 76 * S), eyebrow, font=f_eyebrow, fill=(71, 85, 105, 255))

    # Bold 2-line title with tight leading (#0F172A)
    draw.text((lx - 2 * S, 112 * S), "ITBA", font=f_title, fill=(15, 23, 42, 255))
    draw.text((lx - 2 * S, 188 * S), "Agent Skills", font=f_title, fill=(15, 23, 42, 255))

    # --- CENTER HAIRLINE VERTICAL DIVIDER ---
    div_x = 648 * S
    draw.line([(div_x, 76 * S), (div_x, 284 * S)], fill=(203, 213, 225, 255), width=1 * S)

    # --- RIGHT COLUMN (Minimalist Emerald Line-Art Spec / BPMN Motif) ---
    emerald = (5, 150, 105, 255)      # #059669
    emerald_soft = (236, 253, 245, 230)  # #ECFDF5
    ink = (15, 23, 42, 255)
    slate_muted = (100, 116, 139, 255)

    # Bottom sleek window/bar (direct visual echo of the reference bar)
    bar_x0, bar_y0, bar_x1, bar_y1 = 720 * S, 228 * S, 1112 * S, 254 * S
    draw.rounded_rectangle(
        (bar_x0, bar_y0, bar_x1, bar_y1),
        radius=7 * S,
        fill=emerald_soft,
        outline=emerald,
        width=int(1.5 * S),
    )
    # 3 tiny emerald dots on the left of the bar
    for idx in range(3):
        dx = bar_x0 + (16 + idx * 11) * S
        dy = (bar_y0 + bar_y1) // 2
        draw.ellipse((dx - 2.5 * S, dy - 2.5 * S, dx + 2.5 * S, dy + 2.5 * S), fill=emerald)

    # Minimalist spec document card sitting cleanly on top of the bar
    doc_x0, doc_y0, doc_x1, doc_y1 = 804 * S, 100 * S, 944 * S, 228 * S
    # Crisp white card with ink outline
    draw.rounded_rectangle(
        (doc_x0, doc_y0, doc_x1, doc_y1),
        radius=10 * S,
        fill=(255, 255, 255, 255),
        outline=ink,
        width=2 * S,
    )
    # Top header accent inside document
    f_doc = load_font(MONO_BOLD, 12 * S)
    draw.text((doc_x0 + 18 * S, doc_y0 + 18 * S), "SKILL.md", font=f_doc, fill=emerald)
    draw.line(
        [(doc_x0 + 18 * S, doc_y0 + 42 * S), (doc_x1 - 18 * S, doc_y0 + 42 * S)],
        fill=(226, 232, 240, 255),
        width=1 * S,
    )
    # Minimalist spec lines inside the document
    line_specs = [
        (56, 86, ink),
        (74, 102, slate_muted),
        (92, 72, slate_muted),
        (110, 94, emerald),
    ]
    for ly_off, lw, col in line_specs:
        draw.rounded_rectangle(
            (doc_x0 + 18 * S, doc_y0 + ly_off * S, doc_x0 + (18 + lw) * S, doc_y0 + (ly_off + 4) * S),
            radius=2 * S,
            fill=col,
        )

    # Dashed emerald trajectory arc leaping from the bar to a crisp verification node
    arc_x0, arc_y0 = 986 * S, bar_y0
    arc_x1, arc_y1 = 1094 * S, 162 * S
    draw_dashed_arc(draw, arc_x0, arc_y0, arc_x1, arc_y1, peak_y=124 * S, color=emerald, width=int(1.5 * S))

    # Crisp emerald terminal dot at the end of the arc
    r_dot = 6 * S
    draw.ellipse(
        (arc_x1 - r_dot, arc_y1 - r_dot, arc_x1 + r_dot, arc_y1 + r_dot),
        fill=emerald,
    )

    final = im.resize((1200, 360), Image.Resampling.LANCZOS)
    final.save(OUT_PATH, "PNG")
    print(f"Generated editorial split banner: {OUT_PATH}")


if __name__ == "__main__":
    main()
