"""
Slide 6 — principles (text-only closing slide).

Usage:
    from compose_principles import render_principles
    render_principles({
        "headline_lines": ["Design curat nu", "înseamnă gol."],
        "headline_italic": "Înseamnă intenționat.",
        "principles": [
            "Spațiul alb e încredere — nu trebuie să umpli fiecare colț.",
            "Tipografia e ton — alege cum vrei să sune brand-ul.",
            "Un singur accent. Totul restul, neutru.",
        ],
        "vol_label": "VOL. 06 · PRINCIPII",
    }, "/path/to/slide_06.png")
"""
from PIL import Image, ImageDraw, ImageFont
import sys
import os

# Reuse tokens and helpers from the main composer
_here = os.path.dirname(os.path.abspath(__file__))
if _here not in sys.path:
    sys.path.insert(0, _here)
from compose_slide import (
    W, H, BG, TEXT_PRIMARY, TEXT_MUTED, TEXT_RULE, ACCENT,
    F_SERIF, F_SERIF_ITALIC, F_SANS,
    HANDLE, TOTAL_SLIDES, draw_tracked, tracked_width,
)


def render_principles(cfg, out_path):
    """
    cfg keys:
        vol_label (str)               — e.g. "VOL. 06 · PRINCIPII"
        headline_lines (list[str])    — 2 lines of regular serif
        headline_italic (str)         — 1 italic line (the reframe)
        principles (list[str])        — 3 italic principles with 01/02/03 numbering
        accent (tuple | None)         — override accent color
    """
    canvas = Image.new("RGB", (W, H), BG).convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    accent = cfg.get("accent", ACCENT)

    # ---- top bar ----
    font_label = ImageFont.truetype(F_SANS, 18)
    TOP_Y = 90
    draw_tracked(draw, (80, TOP_Y), cfg["vol_label"], font_label, TEXT_MUTED, tracking_em=0.22)
    rule_y = TOP_Y + 36
    draw.line([(80, rule_y), (W - 80, rule_y)], fill=TEXT_RULE, width=1)

    # ---- headline ----
    font_head = ImageFont.truetype(F_SERIF, 68)
    font_head_it = ImageFont.truetype(F_SERIF_ITALIC, 68)

    headline_y = 310
    line_gap = 86
    italic_gap = 100

    for i, line in enumerate(cfg["headline_lines"]):
        draw.text((80, headline_y + i * line_gap), line, font=font_head, fill=TEXT_PRIMARY)
    italic_y = headline_y + len(cfg["headline_lines"]) * line_gap + (italic_gap - line_gap)
    draw.text((80, italic_y), cfg["headline_italic"], font=font_head_it, fill=TEXT_PRIMARY)

    # ---- accent rule under headline ----
    rule2_y = italic_y + 120
    draw.line([(80, rule2_y), (140, rule2_y)], fill=accent, width=2)

    # ---- three principles ----
    font_small_label = ImageFont.truetype(F_SANS, 14)
    font_princ = ImageFont.truetype(F_SERIF_ITALIC, 26)
    princ_y = rule2_y + 40
    row_gap = 58

    for i, text in enumerate(cfg["principles"]):
        y = princ_y + i * row_gap
        num = f"0{i + 1}"
        draw_tracked(draw, (80, y + 6), num, font_small_label, accent, tracking_em=0.20)
        draw.text((140, y), text, font=font_princ, fill=TEXT_PRIMARY)

    # ---- bottom mark ----
    font_foot = ImageFont.truetype(F_SANS, 16)
    bot_y = H - 70
    draw_tracked(draw, (80, bot_y), f"0{TOTAL_SLIDES} / 0{TOTAL_SLIDES}", font_foot, TEXT_MUTED, tracking_em=0.20)
    hw = tracked_width(HANDLE, font_foot, 0.18)
    draw_tracked(draw, (W - 80 - hw, bot_y), HANDLE, font_foot, TEXT_MUTED, tracking_em=0.18)

    canvas.convert("RGB").save(out_path, quality=95)
    return out_path


if __name__ == "__main__":
    example = {
        "vol_label": "VOL. 06 · PRINCIPII",
        "headline_lines": ["Design curat nu", "înseamnă gol."],
        "headline_italic": "Înseamnă intenționat.",
        "principles": [
            "Spațiul alb e încredere — nu trebuie să umpli fiecare colț.",
            "Tipografia e ton — alege cum vrei să sune brand-ul.",
            "Un singur accent. Totul restul, neutru.",
        ],
    }
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/test_principles.png"
    render_principles(example, out)
    print(f"Wrote {out}")
