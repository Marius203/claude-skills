# Visual system — design tokens and rules

This is the spec that makes every carousel recognizable as TakeoverLabs's work. Do not tweak values without reason.

## Canvas

- **Dimensions:** 1080 × 1350 (Instagram 4:5 portrait)
- **Background:** `#F5F0E8` (warm paper)
- **Safe margins:** 80px left/right, 90px top, 70px bottom

The background is intentionally warmer than most sites' own neutral backgrounds. When the captured component's background is a similar off-white (like `#FAFAF7`), the warmth differential makes the tile read as a distinct object.

## Typography

### Fonts

- **Serif:** EB Garamond (Regular 400, Medium 500, Italic 400).
  - Required — do not substitute Cormorant Garamond. Cormorant's lowercase `î` and `â` render with a floating circumflex in upright weights; EB Garamond handles Romanian correctly.
- **Sans:** Inter Tight (Medium 500). Used only for tracked uppercase labels and the bottom mark.

### Sizes

| Element | Font | Size | Tracking |
|---|---|---|---|
| Top label ("VOL. 01 · HERO") | Inter Tight | 18px | 0.22em |
| Sub-label ("COMPONENT · HERO") | Inter Tight | 17px | 0.22em |
| Caption line 1 | EB Garamond Regular | 46px | — |
| Caption line 2 | EB Garamond Italic | 46px | — |
| Slide 6 headline | EB Garamond Regular | 68px | — |
| Slide 6 italic reframe | EB Garamond Italic | 68px | — |
| Principle numbers (01/02/03) | Inter Tight | 14px | 0.20em |
| Principle text | EB Garamond Italic | 26px | — |
| Bottom counter + handle | Inter Tight | 16px | 0.20em / 0.18em |

### Line gaps

- Between caption line 1 and line 2: 58px
- Between sub-label and caption line 1: 42px
- Between headline lines (slide 6): 86px
- Between regular headline and italic reframe (slide 6): 100px (one extra gap)

## Color system

| Token | Value | Use |
|---|---|---|
| `BG` | `#F5F0E8` (245, 240, 232) | Canvas background |
| `TEXT_PRIMARY` | (28, 26, 24) | Captions, headlines |
| `TEXT_MUTED` | (138, 128, 115) | Top labels, bottom marks, secondary text |
| `TEXT_RULE` | (222, 212, 198) | Top hairline rule |
| `BG_SHADOW` | (62, 42, 28) | Shadow tint — never pure black |
| `ACCENT` | terracotta (158, 76, 50) — default | Sub-label color, ticks, principle numbers |

### Accent color policy

The accent is the one chromatic note in the slide. Pull it from the captured site when there's an obvious signal — a warm hero background, a brand color on the logotype, a consistent highlight hue. When the site is visually neutral (all grayscale, very soft palette), **propose 2-3 options to the user** and let them pick. Only use warm-family or refined hues:

- Terracotta (158, 76, 50) — default, warm, editorial
- Rust (143, 64, 38) — darker, punchier
- Muted gold (180, 140, 70) — for sites with a yellow/beige feel
- Deep sage (90, 110, 90) — for sites with cool/green tones
- Ink blue (55, 75, 105) — for sites with navy or slate
- Dusty rose (180, 110, 110) — for sites with pink/coral hints

Never use: pure primary red/blue/yellow, neon colors, pastels, rainbow gradients. The accent should read as considered, not loud.

## Shadows

Every tile gets **two shadows**, composited in order:

### Ambient shadow (wide, soft, far)
- Offset: y+28, x+0
- Blur: 48px Gaussian
- Opacity: 90/255 (~35%)
- Color: `BG_SHADOW` (62, 42, 28)
- Purpose: the floating feel — ceiling light above, ambient darkening below

### Contact shadow (tight, dense, close)
- Offset: y+8, x+0
- Blur: 14px Gaussian
- Opacity: 140/255 × 0.55 multiplier (~30%)
- Color: `BG_SHADOW` (62, 42, 28)
- Purpose: the "pressed into paper" feel — stops the tile from looking pasted

**Pure black shadows are forbidden.** They kill the warmth of the paper and turn the whole slide gray. Always use `BG_SHADOW` or a similar warm-dark tint.

## Tile specs

- **Width:** 920-960px, centered horizontally. 940 is the safe default.
- **Corner radius:** 8px. Intentionally tiny — at phone scale it reads as a whisper, not a card.
- **Top Y:** 250-290px. Push up (250) for tall components with important bottom content; push down (290) for shorter/horizontal components.

## Layout — the invariant elements

Every slide has these, in these positions:

1. **Top label** — left-aligned at x=80, y=90, tracked Inter Tight. Format: `VOL. 0N · LABEL`
2. **Hairline rule** — from x=80 to x=W-80, at y=126. Color `TEXT_RULE`. Width 1px.
3. **Tile + caption** (component slides) OR **headline + principles** (slide 6)
4. **Bottom marks** — at y=H-70. Left: `0N / 06`. Right: `TakeoverLabs`.

The top label and bottom marks are the skeleton that makes the 6 slides feel like a set. Don't remove them, don't move them.

## The bottom mark — handle

Always `TakeoverLabs`. Not `@TakeoverLabs`, not `takeoverlabs.com`, not `Takeover Labs` with a space. Hardcoded per this skill's spec.

## What breaks this system

These will make the output look like a Canva template instead of editorial work. Avoid:

- Gradients anywhere except inside the captured component itself
- Emoji or icons outside the captured component
- Drop shadows with pure black
- Corner radius >12px (looks like a card)
- Full-width tiles (960+ with no margins — loses the "object on paper" feel)
- More than one accent color per carousel
- Center-aligned body text
- Stock "modern design" typography (sans-serif headlines, "MODERN", "DESIGN", "CREATIVE" labels)
- Multiple competing marks at the top (logo + brand + label — pick one)
