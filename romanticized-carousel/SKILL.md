---
name: romanticized-carousel
description: Use this skill whenever TakeoverLabs wants to turn a web design (a live site, a Claude Artifact preview URL, or a Vercel deployment) into a romanticized Instagram carousel — editorial-style component photography with warm paper backgrounds, soft long shadows, terracotta accents, and Romanian captions. Trigger on phrases like "make a carousel", "turn this site into Instagram slides", "romanticized components", "editorial post of this site", "slides for Instagram/TikTok showcasing my design", or any request to showcase a website as premium product photography for social media. Also trigger when the user shares a URL (claudeusercontent.com, vercel.app, or any live site) and asks for Instagram/carousel content, or when they mention a new demo site and want social posts. Do NOT trigger for generic social media planning, content strategy advice, or carousels that aren't about showcasing a website's UI.
---

# Romanticized Carousel

Produce a 6-slide Instagram carousel (1080×1350 each) that showcases a website's components as editorial product photography. Warm paper canvas, soft long shadows, terracotta accent, EB Garamond serif captions in Romanian, "TakeoverLabs" handle on every slide. The pipeline renders the live site in a headless browser, crops each section, then composites each component into a slide with Pillow.

This is **not** a generic template. The output mirrors the visual vocabulary of Emil Kowalski / Rauno Freiberg / Linear's marketing — restrained, high-craft, magazine-shaped. Canva cannot produce this. Figma could but would take hours; this pipeline does it in minutes.

## When and why to use this

Trigger this skill when TakeoverLabs shares a URL (live domain, Claude Artifact `claudeusercontent.com`, or a `*.vercel.app` deployment) and wants Instagram-ready carousel slides. Don't use it for: generic content strategy, carousels that aren't about showcasing a site, or requests to build the site itself.

## The six-slide structure

Every carousel follows the same shape. This is intentional — a recognizable post format is how the account builds visual memory.

1. **Hero** — the hero section of the site
2. **Second component** — typically the main grid, catalog, or featured content below the hero
3. **Third component** — typically products, services, or offerings
4. **Fourth component** — typically the "about/founders/team" section (humanizes the site)
5. **Fifth component** — typically the contact or CTA section
6. **Principles** — text-only closing slide with a short editorial statement about design craft

For sites that don't map to this structure cleanly (e.g., single-page landing with no "about" section), pick the five strongest components in visual reading order and keep slide 6 as the text-only closer.

## Workflow

Follow these steps in order. Do not skip the elicitation step even if the user seems impatient — the captions and accent color are what separate this from Canva output.

### Step 1 — Elicitation (ask before rendering)

The source site defines most of the visual decisions, but a few things must be confirmed with the user. **Use the `ask_user_input_v0` tool** (tappable options on mobile) rather than asking in prose. Ask for:

1. **Client / demo name** — what's the business being showcased? (e.g., "GH Collective — modeling agency")
2. **The five components to feature** — if the user hasn't specified, list what you see in the rendered site and confirm the picks
3. **Accent color guidance** — if the site has an obvious accent (terracotta, sage, a specific blue pulled from a hero image), use it. **If the site is neutral/monochrome with no obvious accent, propose 2-3 options and let the user pick.** Always propose warm-family hues (terracotta, rust, deep sage, muted gold, dusty rose, ink blue) — never saturated pure primaries.
4. **Caption angle per component** — two options for each:
   - *Utility-focused* ("what this does for the business")
   - *Provocative/belief-breaking* ("what the visitor believes in 2 seconds")

The user said this:

> "the user will be asked whatever is unclear or open ended like general vibe, fonts, or whatever else is needed for the carousel to look good and professional"

So: when anything is ambiguous, ask. Don't guess on the accent color, the component selection, or the caption framing. Do silently decide on: canvas dimensions (always 1080×1350), font (always EB Garamond + Inter Tight), handle (always "TakeoverLabs"), slide count (always 6), background tone (always warm paper `#F5F0E8` unless the user specifies dark mode).

### Step 2 — Render the source site

The rendering method depends on where the site is hosted. See `references/hosting.md` for the full matrix. Quick version:

- **Claude Artifact URL** (`*.claudeusercontent.com`): use Playwright directly on the URL. The `web_fetch` tool cannot access these domains, but Playwright in the sandbox can.
- **Vercel deployment** (`*.vercel.app` or custom domain hosted on Vercel): same approach — Playwright on the live URL. Works out of the box. If the deployment has authentication protection, use the Vercel tool `get_access_to_vercel_url` first to create a temporary bypass link, then point Playwright at that link.
- **Any other live URL**: Playwright directly. If the site uses client-side routing with anchor navigation (e.g., `#section`), no action needed — full-page screenshots capture everything.
- **Local file / uploaded HTML**: serve it with `python -m http.server` in the sandbox, then Playwright against `localhost`.

Use `scripts/render_site.js` as a starting point. Required steps regardless of source:
- viewport 1600×1000, `deviceScaleFactor: 2` (retina)
- `waitUntil: "networkidle"` + explicit 3-5 second wait after
- `await document.fonts.ready` to ensure typography loads
- **Scroll through the full page at ~400px increments with 180ms delays** to trigger lazy-loaded images. Many sites (especially those using Intersection Observer for images) render empty sections until scrolled into view.
- Inspect the DOM for component boundaries — prefer elements with semantic IDs (`#hero`, `#models`, `#about`, etc.), fall back to `main > section:nth-child(N)` if not.
- Screenshot each identified section individually with `el.screenshot()` — not the full page, then crop. Per-element screenshots are cleaner.

### Step 3 — Compose each slide

Use `scripts/compose_slide.py`. Each slide is a dict passed to `render_slide()`. The function handles: warm paper canvas, tile positioning, dual-shadow compositing (contact + ambient), tracked all-caps top labels, terracotta accent tick with subtitle, serif caption with italic second line, bottom page counter + TakeoverLabs handle.

Key parameters per slide:
- `source_image` — path to the captured section PNG
- `crop_box` — `(left, top, right, bottom)` on the 2x source. Use diagnostic crops if boundaries aren't obvious.
- `tile_w` — 920-960 for most slides, 940 is the safe default
- `tile_y` — 250-290 is the healthy range; tall components push this up
- `sub_label` — uppercase, e.g., "COMPONENT · HERO"
- `caption_line1`, `caption_line2` — Romanian, with the italic line for rhythm
- `slide_num` — 1-6

Slide 6 is text-only and uses `scripts/compose_principles.py`. It needs: a headline (two lines of regular serif + one italic line for the reframe), three micro-principles with 01/02/03 accent numbers.

### Step 4 — Verify diacritics and output

Before presenting, inspect the captions for Romanian rendering issues. **Known gotcha:** Cormorant Garamond renders lowercase `î` and `â` with a floating circumflex in upright weights. EB Garamond renders correctly. This skill hardcodes EB Garamond for that reason — do not substitute other serifs without testing the diacritics.

Copy finals to `/mnt/user-data/outputs/` with names `01_<component>.png` through `06_principles.png`, then call `present_files` with all six in order.

## Handling ambiguity — what to ask vs. what to decide

### Always ask the user
- Component selection when the site has more than 5 candidates, or when the user hasn't specified
- Accent color when the site is visually neutral (propose 2-3 options)
- Caption angle per component (utility vs. provocative)
- Whether to include a specific component if it's unusually weak visually (empty state, error, placeholder)
- If the site has multiple visual modes (light/dark, color themes), ask which to use or whether to mix

### Silently decide (do not ask)
- Canvas size — always 1080×1350
- Font — always EB Garamond + Inter Tight
- Handle — always "TakeoverLabs" (hardcoded for this skill)
- Language — always Romanian
- Slide count — always 6
- Background color — always warm paper `#F5F0E8` unless user specifies dark
- File naming, output directory, file format (PNG)
- Shadow values, corner radius, font sizes — these are tuned and should not be touched without reason

### Caption writing guidance

See `references/captions.md` for the full playbook. Core principles:

- Romanian always. No English, no mixing.
- 6-10 words per line. Two lines total per component slide.
- Line 2 is italic — this is the rhythm anchor.
- Describe what the component **does for the business**, not what it **is**. "Three fields and a space that says: we're real" beats "Contact form with name, email, message."
- Use em-dashes for reframes. Avoid exclamation marks entirely.
- Banned phrases (these make it sound like a template): "descoperă", "contactează-ne", "vizitează", "urmărește-ne".

## Variables at a glance

| Variable | Default | Ask the user? |
|---|---|---|
| Client name | — | Yes, always |
| Components to feature | Auto-detect from site | Ask if >5 candidates |
| Accent color | Pull from site | Ask if neutral site |
| Caption tone | — | Ask per slide |
| Background tone | Warm paper `#F5F0E8` | Only if user mentions dark mode |
| Handle | "TakeoverLabs" | Never (hardcoded) |
| Language | Romanian | Never (hardcoded) |
| Font | EB Garamond + Inter Tight | Never (hardcoded — see diacritics note) |
| Canvas | 1080×1350 | Never |
| Slide count | 6 | Never |

## Bundled resources

- `scripts/render_site.js` — Playwright script: scrolls, captures full page, captures per-section
- `scripts/compose_slide.py` — the unified slide composition system with design tokens, shadow function, render_slide()
- `scripts/compose_principles.py` — slide 6 builder (text-only)
- `scripts/download_fonts.sh` — grabs EB Garamond + Inter Tight TTFs from Google Fonts CDN
- `references/hosting.md` — how to render from Claude Artifacts, Vercel, localhost, and arbitrary live URLs, including the Vercel auth-bypass flow
- `references/captions.md` — Romanian caption framing, the utility/provocative matrix, banned phrases, examples from real slides
- `references/visual-system.md` — the design tokens: colors, shadow values, typography hierarchy, layout rules
- `assets/fonts/` — leave empty; fonts are downloaded on first run via `download_fonts.sh` (keeps the skill bundle small)

## Reading order when the skill triggers

1. This SKILL.md (you're reading it)
2. If hosting is unclear → `references/hosting.md`
3. Before writing captions → `references/captions.md`
4. Before tweaking visual parameters → `references/visual-system.md`

Scripts are executed, not read into context, unless you need to modify them.
