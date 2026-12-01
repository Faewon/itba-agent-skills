#!/usr/bin/env python3
"""Generate assets/banner.png for the itba-agent-skills GitHub README.

Matches the institutional deep-slate visual language:
- Deep Slate canvas (#0F172A -> #162235) with subtle hairline grid
- Cyan (#0EA5E9), Emerald (#10B981), and Amber (#F59E0B) restrained accents
"""

from __future__ import annotations

import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(ROOT, "assets", "banner.png")

ORBITRON = "/usr/share/fonts/sddm-astronaut-theme/Orbitron Black.ttf"
MONO_BOLD = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Bold.ttf"
MONO_REG = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Regular.ttf"


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    W, H = 1200, 340
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Deep slate vertical gradient
    bg = Image.new("RGBA", (W, H), (15, 23, 42, 255))
    bdraw = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / (H - 1)
        r = int(15 + 7 * t)
        g = int(23 + 11 * t)
        b = int(42 + 13 * t)
        bdraw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Subtle hairline grid
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grid)
    for gx in range(0, W, 32):
        gdraw.line([(gx, 0), (gx, H)], fill=(148, 163, 184, 18), width=1)
    for gy in range(0, H, 32):
        gdraw.line([(0, gy), (W, gy)], fill=(148, 163, 184, 18), width=1)
    bg = Image.alpha_composite(bg, grid)

    # Restrained ambient accents (Cyan, Emerald, Amber)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for step in range(4):
        pad = step * 28
        a = 10 - step * 2
        glow_draw.ellipse((24 - pad, 16 - pad, 460 + pad, 300 + pad), fill=(14, 165, 233, a))
        glow_draw.ellipse((740 - pad, 30 - pad, 1020 + pad, 300 + pad), fill=(16, 185, 129, max(a - 2, 2)))
        glow_draw.ellipse((940 - pad, 40 - pad, 1185 + pad, 310 + pad), fill=(245, 158, 11, max(a - 3, 2)))
    bg = Image.alpha_composite(bg, glow)

    # Rounded card mask & border
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((2, 2, W - 3, H - 3), radius=20, fill=255)
    im.paste(bg, (0, 0), mask)
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((2, 2, W - 3, H - 3), radius=20, outline=(51, 65, 85, 255), width=2)

    f_title = load_font(ORBITRON, 50)
    f_sub = load_font(MONO_BOLD, 16)
    f_pill = load_font(MONO_BOLD, 13)
    f_small = load_font(MONO_REG, 12)
    f_card_hdr = load_font(MONO_BOLD, 13)
    f_badge = load_font(MONO_BOLD, 11)

    # Top pill tag
    pill_txt = "AGENTSKILLS.IO STANDARD // EN + VI BILINGUAL SUITE"
    pill_w = int(draw.textlength(pill_txt, font=f_pill))
    draw.rounded_rectangle(
        (56, 38, 56 + pill_w + 26, 66),
        radius=8,
        fill=(14, 34, 54, 240),
        outline=(14, 165, 233, 220),
        width=1,
    )
    draw.text((69, 44), pill_txt, font=f_pill, fill=(56, 189, 248, 255))

    # Hero Title
    title = "ITBA AGENT SKILLS"
    draw.text((59, 91), title, font=f_title, fill=(14, 165, 233, 110))
    draw.text((56, 88), title, font=f_title, fill=(248, 250, 252, 255))

    # Subtitle
    draw.text(
        (56, 158),
        "Modular Business Analysis Workflows, Guardrails & Traceable Specs",
        font=f_sub,
        fill=(203, 213, 225, 255),
    )
    draw.text(
        (56, 186),
        "Discovery  ->  Elicitation  ->  BRD & NFRs  ->  Modeling  ->  Cross-Artifact QA",
        font=f_small,
        fill=(148, 163, 184, 255),
    )

    # Bottom capability chips
    chips = [
        ("ANTI-HALLUCINATION GATE", (14, 165, 233)),
        ("BR / FR / NFR TRACEABILITY", (16, 185, 129)),
        ("EN <-> VI PARITY CI", (245, 158, 11)),
    ]
    cx = 56
    for label, (cr, cg, cb) in chips:
        cw = int(draw.textlength(label, font=f_badge)) + 24
        draw.rounded_rectangle(
            (cx, 256, cx + cw, 286),
            radius=8,
            fill=(15, 23, 42, 220),
            outline=(cr, cg, cb, 200),
            width=1,
        )
        draw.text((cx + 12, 264), label, font=f_badge, fill=(cr, cg, cb, 255))
        cx += cw + 12

    # Right-side status architecture card
    card_x0, card_y0, card_x1, card_y1 = 790, 42, 1148, 298
    draw.rounded_rectangle(
        (card_x0, card_y0, card_x1, card_y1),
        radius=14,
        fill=(15, 23, 42, 235),
        outline=(51, 65, 85, 255),
        width=1,
    )
    draw.text((card_x0 + 20, card_y0 + 18), "PIPELINE MODULES", font=f_card_hdr, fill=(56, 189, 248, 255))
    draw.line([(card_x0 + 20, card_y0 + 42), (card_x1 - 20, card_y0 + 42)], fill=(51, 65, 85, 255), width=1)

    rows = [
        ("01", "ba-stakeholder-scope", "READY", (16, 185, 129)),
        ("02", "ba-meeting-minutes", "READY", (16, 185, 129)),
        ("03", "ba-brd-writer", "READY", (16, 185, 129)),
        ("04", "ba-gap-ooa / bpmn / uml", "NEXT", (245, 158, 11)),
        ("05", "ba-user-story / reviewer", "NEXT", (245, 158, 11)),
    ]
    ry = card_y0 + 58
    for num, label, status, (sr, sg, sb) in rows:
        draw.text((card_x0 + 20, ry), num, font=f_small, fill=(100, 116, 139, 255))
        draw.text((card_x0 + 48, ry), label, font=f_small, fill=(226, 232, 240, 255))
        sw = int(draw.textlength(status, font=f_badge)) + 16
        draw.rounded_rectangle(
            (card_x1 - 20 - sw, ry - 3, card_x1 - 20, ry + 18),
            radius=6,
            fill=(15, 23, 42, 255),
            outline=(sr, sg, sb, 210),
            width=1,
        )
        draw.text((card_x1 - 20 - sw + 8, ry), status, font=f_badge, fill=(sr, sg, sb, 255))
        ry += 38

    im.save(OUT_PATH, "PNG")
    print(f"Generated banner: {OUT_PATH}")


if __name__ == "__main__":
    main()
