"""
Romanticized carousel — slide composition system.

Usage:
    from compose_slide import render_slide
    render_slide(slide_config, "/path/to/output.png")

A slide_config is a dict with keys (see full spec at bottom of this file):
    slide_num, vol_label, source_image, crop_box, tile_w, tile_y,
    sub_label, caption_line1, caption_line2

Run this file directly to render a single test slide.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import sys

# ============================================================
# DESIGN TOKENS — these are tuned. Do not change without reason.
# ============================================================

W, H = 1080, 1350                     # Instagram 4:5 carousel

BG = (245, 240, 232)                  # #F5F0E8 — warm paper
BG_SHADOW = (62, 42, 28)              # warm-dark shadow tint. NEVER use pure black here.
TEXT_PRIMARY = (28, 26, 24)           # near-black with slight warm bias
TEXT_MUTED = (138, 128, 115)          # warm taupe for secondary type
TEXT_RULE = (222, 212, 198)           # hairline rule across the top

# Default accent is terracotta. Override per-project by reassigning ACCENT
# before calling render_slide, or pass an accent key in the slide config.
ACCENT = (158, 76, 50)                # terracotta

# Font paths. EB Garamond is required (renders Romanian diacritics correctly
# where Cormorant fails on lowercase î/â). See references/visual-system.md.
FONTS_DIR = os.environ.get("ROMCAROUSEL_FONTS", "/home/claude/fonts")
F_SERIF = os.path.join(FONTS_DIR, "EB-Regular.ttf")
F_SERIF_MED = os.path.join(FONTS_DIR, "EB-Medium.ttf")
F_SERIF_ITALIC = os.path.join(FONTS_DIR, "EB-Italic.ttf")
F_SANS = os.path.join(FONTS_DIR, "InterTight-Medium.ttf")

# Hardcoded handle per user spec.
HANDLE = "TakeoverLabs"

TOTAL_SLIDES = 6


# ============================================================
# HELPERS
# ============================================================

def round_corners(im, radius):
    """Apply rounded corners to an RGB image. Returns RGBA."""
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, im.size[0], im.size[1]), radius=radius, fill=255
    )
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    return out


def tracked_width(text, font, tracking_em):
    """Compute rendered width of a tracked (letter-spaced) string."""
    if not text:
        return 0
    extra = int(font.size * tracking_em)
    w = 0
    for ch in text:
        bb = font.getbbox(ch)
        w += (bb[2] - bb[0]) + extra
    return w - extra


def draw_tracked(draw, xy, text, font, fill, tracking_em=0.20):
    """Draw tracked uppercase text char-by-char with extra spacing."""
    x, y = xy
    extra = int(font.size * tracking_em)
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        bb = font.getbbox(ch)
        x += (bb[2] - bb[0]) + extra
    return x


def paste_tile_with_shadow(canvas_rgba, tile_img, tile_x, tile_y, corner_radius=8, accent=None):
    """
    Paste a component screenshot ("tile") onto the canvas with dual shadows:
    - a wide ambient shadow (soft, far), creates floating feel
    - a tight contact shadow (dense, close), creates pressed-into-paper feel

    Both shadows are warm-tinted, never pure black.
    """
    tile_rounded = round_corners(tile_img, corner_radius)
    a = tile_rounded.split()[3]

    # Ambient shadow — wide, soft, offset downward
    ambient = Image.new("RGBA", canvas_rgba.size, (0, 0, 0, 0))
    silh = Image.new("RGBA", tile_rounded.size, BG_SHADOW + (90,))
    silh.putalpha(Image.eval(a, lambda v: int(v * (90 / 255))))
    ambient.paste(silh, (tile_x, tile_y + 28), silh)
    ambient = ambient.filter(ImageFilter.GaussianBlur(48))
    canvas_rgba = Image.alpha_composite(canvas_rgba, ambient)

    # Contact shadow — tighter, denser
    contact = Image.new("RGBA", canvas_rgba.size, (0, 0, 0, 0))
    silh2 = Image.new("RGBA", tile_rounded.size, BG_SHADOW + (140,))
    silh2.putalpha(Image.eval(a, lambda v: int(v * 0.55)))
    contact.paste(silh2, (tile_x, tile_y + 8), silh2)
    contact = contact.filter(ImageFilter.GaussianBlur(14))
    canvas_rgba = Image.alpha_composite(canvas_rgba, contact)

    # The tile itself, on top
    layer = Image.new("RGBA", canvas_rgba.size, (0, 0, 0, 0))
    layer.paste(tile_rounded, (tile_x, tile_y), tile_rounded)
    canvas_rgba = Image.alpha_composite(canvas_rgba, layer)
    return canvas_rgba


# ============================================================
# MAIN RENDERER
# ============================================================

def render_slide(cfg, out_path):
    """
    Render one carousel slide.

    cfg keys:
        slide_num (int, 1-6)         — page counter
        vol_label (str)              — top-left tracked label, e.g. "VOL. 01 · HERO"
        source_image (str | None)    — path to component PNG, or None for text-only
        crop_box (tuple | None)      — (l, t, r, b) on the 2x source
        tile_w (int)                 — target tile width on canvas (920-960 typical)
        tile_y (int)                 — top-y of the tile (250-290 typical)
        corner_radius (int)          — default 8
        sub_label (str | None)       — small uppercase accent label, e.g. "COMPONENT · HERO"
        caption_line1 (str | None)   — regular serif line
        caption_line2 (str | None)   — italic serif line
        caption_top_y (int | None)   — override caption Y position (defaults to below tile)
        accent (tuple | None)        — override (r,g,b) accent color
    """
    canvas = Image.new("RGB", (W, H), BG).convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    accent = cfg.get("accent", ACCENT)

    # ---- top: single tracked label + hairline rule ----
    font_label = ImageFont.truetype(F_SANS, 18)
    TOP_Y = 90
    draw_tracked(draw, (80, TOP_Y), cfg["vol_label"], font_label, TEXT_MUTED, tracking_em=0.22)
    rule_y = TOP_Y + 36
    draw.line([(80, rule_y), (W - 80, rule_y)], fill=TEXT_RULE, width=1)

    # ---- tile (if present) ----
    caption_top_y = cfg.get("caption_top_y")
    if cfg.get("source_image"):
        src = Image.open(cfg["source_image"]).convert("RGB")
        if cfg.get("crop_box"):
            src = src.crop(cfg["crop_box"])
        tw = cfg["tile_w"]
        th = round(src.height * tw / src.width)
        tile = src.resize((tw, th), Image.LANCZOS)
        tile_x = (W - tw) // 2
        tile_y = cfg["tile_y"]
        canvas = paste_tile_with_shadow(
            canvas, tile, tile_x, tile_y,
            corner_radius=cfg.get("corner_radius", 8),
            accent=accent,
        )
        if caption_top_y is None:
            caption_top_y = tile_y + th + 80

    # ---- caption block ----
    draw = ImageDraw.Draw(canvas)  # re-bind after compositing
    font_sub = ImageFont.truetype(F_SANS, 17)
    font_cap = ImageFont.truetype(F_SERIF, 46)
    font_cap_italic = ImageFont.truetype(F_SERIF_ITALIC, 46)

    tick_x = 80
    if cfg.get("sub_label"):
        sub_y = caption_top_y
        draw.line([(tick_x, sub_y + 7), (tick_x + 24, sub_y + 7)], fill=accent, width=2)
        draw_tracked(draw, (tick_x + 40, sub_y - 3), cfg["sub_label"], font_sub, accent, tracking_em=0.22)
        main_y = sub_y + 42
    else:
        main_y = caption_top_y

    if cfg.get("caption_line1"):
        draw.text((tick_x, main_y), cfg["caption_line1"], font=font_cap, fill=TEXT_PRIMARY)
    if cfg.get("caption_line2"):
        draw.text((tick_x, main_y + 58), cfg["caption_line2"], font=font_cap_italic, fill=TEXT_PRIMARY)

    # ---- bottom: page counter left, handle right ----
    font_foot = ImageFont.truetype(F_SANS, 16)
    bot_y = H - 70
    draw_tracked(draw, (80, bot_y), f"0{cfg['slide_num']} / 0{TOTAL_SLIDES}", font_foot, TEXT_MUTED, tracking_em=0.20)
    hw = tracked_width(HANDLE, font_foot, 0.18)
    draw_tracked(draw, (W - 80 - hw, bot_y), HANDLE, font_foot, TEXT_MUTED, tracking_em=0.18)

    canvas.convert("RGB").save(out_path, quality=95)
    return out_path


# ============================================================
# STANDALONE TEST
# ============================================================

if __name__ == "__main__":
    # Example config — update paths for your own test.
    example = {
        "slide_num": 1,
        "vol_label": "VOL. 01 · HERO",
        "source_image": sys.argv[1] if len(sys.argv) > 1 else "/home/claude/hero_clean.png",
        "crop_box": None,
        "tile_w": 960,
        "tile_y": 280,
        "sub_label": "COMPONENT · HERO",
        "caption_line1": "Prima impresie — în două secunde",
        "caption_line2": "știi unde ești și ce poți face.",
    }
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/test_slide.png"
    render_slide(example, out)
    print(f"Wrote {out}")
