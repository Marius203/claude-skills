---
name: <business-slug>-frontend
description: Frontend design brief for the <Business Name> website. Read this skill at the start of the build and consult it whenever you're about to make a brand, layout, or content decision. All site copy must be in English. Proper nouns (business name, dish names, street names, regional terms) keep their original spelling.
---

# Frontend Design Brief — <Business Name>

## Business identity
- **Name:** <official name, including diacritics>
- **Type:** <pension / restaurant / barbershop / etc.>
- **Address:** <full street address>
- **Town / Region:** <town, region/county>
- **Phone:** <phone number>
- **Email:** <email>
- **Social:** <Instagram URL>, <Facebook URL>, <other>
- **Maps:** <Google Maps URL or embed coordinates>

## What they offer

<For lodging — list rooms:>
| Room type | Capacity | Price / night |
|-----------|----------|---------------|
| <name>    | <2 guests> | <amount + currency> |

<For services — bullet list with prices.>
<For restaurants — menu categories + signature items.>
<Be specific. If a price isn't published, write "Contact us for pricing".>

## Hours
<Opening hours by day. Note seasonal closures.>
<For lodging: check-in / check-out times.>

## Vibe
<2–4 sentences, grounded in evidence from the research. Specific, not generic.>

## Color palette

| Role     | Hex       | Name              | Use for                                |
|----------|-----------|-------------------|----------------------------------------|
| Primary  | `#XXXXXX` | <descriptive>     | Headers, primary buttons, brand color  |
| Accent   | `#XXXXXX` | <descriptive>     | Highlights, secondary CTAs, hover      |
| Neutral  | `#XXXXXX` | <descriptive>     | Page background, large surfaces        |

## Audience / positioning
<One paragraph: who is this site for? What are they trying to do when they land on it?>

## Notable details to weave into copy
<Anything specific to this business that gives it character — the owner's story, the building's history, a local specialty, a signature dish, a recurring event.>

---

## Section structure (in this order)

Omit any section that doesn't apply to this business.

1. **Hero** — full-width image, business name, one-line value prop (English), single CTA.
2. **About** — short English paragraph + one supporting image, symmetrical two-column on desktop.
3. **Single display section** — <rooms | services | menu | experiences>. ALL items of this type in ONE section.
4. **Gallery** — fixed-size photo tile grid.
5. **Contact + map** — phone, address, hours, embedded map, optional contact form. Symmetrical info-left / map-right on desktop.

## Hard layout rules (non-negotiable)

These exist to prevent the lopsided "data-driven" look that happens when cards scale with their content. Keep them tight:

- **Symmetrical layouts.** Mirror across the vertical axis where possible.
- **Fixed component sizes.** Cards, tiles, and feature blocks have explicit width and height. They do NOT scale with content. Use `line-clamp-2` (or similar) for long text and `object-cover` for images.
- **No filter UIs.** No "filter by type / price / amenity" sections. No tabs that switch between subsets of items.
- **One display section per content type.** All rooms together. All services together. Never split.
- **Mobile = horizontal snap-scroll carousel.** Multi-item sections become Instagram-style snap carousels on mobile (`snap-x snap-mandatory overflow-x-auto`), more compact than desktop, fixed card width.
- **English copy throughout.** Headings, body, CTAs, alt text, meta tags — all English. Proper nouns (business name, dish names, street names, regional terms) keep their original spelling.

## Stack
- **Node.js** for build / server logic
- **Tailwind CSS** for all styling — no other CSS frameworks
- Static site preferred (Astro, Eleventy, or Next.js static export)

## Assets
Photos live in `assets/`, downloaded from the social URLs above. Reference them by relative path. Do not hot-link from Instagram or Facebook.

## SEO basics
- `<title>` and `<