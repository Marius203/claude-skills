---
name: website-briefing
description: Use this skill whenever scoping a new website for a small business — researching the business and producing Claude Code planning files (frontend_design_skill.md + TASK.md) for the build. Trigger on prompts like "find everything you can about [business] for a website", "research [business] + here's their social", "what would a website for [business] look like", "vibe and color palette for [business]", "create a frontend_design_skill.md for Claude Code", "make a TASK.md so Claude Code can build this", or when the user shares a business name plus an Instagram/Facebook/Maps URL and wants a buildable web project. Two phases (research → planning files) — trigger on either. Copy is English; stack is Node.js + Tailwind; layouts symmetrical with fixed component sizes and a single display section per content type (no filter UIs). Do NOT trigger for actually building the site, cold outreach copy (use cold-outreach), closing a sale (use closer-web-sales-ro), or social carousels (use romanticized-carousel).
---

# Website Briefing

This skill turns a small business + a social media link into a clean handoff package Claude Code can build from: a research dossier, a brand mini-brief, and two planning files (`frontend_design_skill.md` + `TASK.md`). Site copy is written in English by default.

The whole point is that you do the messy thinking up front — research, vibe, palette, section choices, layout constraints — so that the downstream build agent gets an unambiguous spec and the user gets a consistent-looking site across every project.

## When to use this skill

Two clear phases. Trigger on either; the user usually runs them in sequence.

**Phase 1 — Research.** The user shares a business name (and ideally a social URL) and asks you to find everything relevant for a website. You produce a research report + a proposed vibe + a 3-color palette.

**Phase 2 — Plan.** The user asks you to think about what the website would look like and to create `frontend_design_skill.md` and `TASK.md` for Claude Code. You produce both files in the per-business workspace folder.

Phase 1's output is structured so Phase 2 can pick it up in a fresh session — you don't need both phases to happen in the same chat.

## Inputs you should expect

- **Business name** (often alongside a town/region hint)
- **One or more social URLs** — usually Instagram or Facebook; sometimes a Google Maps listing or a Booking.com page

If a social URL is missing, do the research anyway and flag what's missing in the report. Don't block on it.

## Output structure

Everything for a given business lives in one subfolder of the workspace:

```
C:\proiecte\claude_skills\claude-skills\<business-slug>\
├── research.md              (from Phase 1)
├── frontend_design_skill.md (from Phase 2)
├── TASK.md                  (from Phase 2)
└── assets/                  (empty — Claude Code fills it)
```

Use a clean kebab-case slug for the folder name (e.g., "Pensiunea Bradul" → `pensiunea-bradul`, "Cabana Râul Mic" → `cabana-raul-mic`). Strip diacritics for the folder name. If the business's official name includes diacritics or non-Latin characters, keep them in the H1/title (e.g., "Cabana Râul Mic"); everything else on the page is in English.

---

## Phase 1 — Research

Goal: gather everything a designer/copywriter would need to make a real website for this business. You are NOT writing site copy yet — you are collecting raw material.

### How to gather

Use WebSearch and WebFetch in parallel. Pull from:

- The social profiles the user shared (Instagram, Facebook)
- Google Search results for the business name + town
- Google Maps (reviews, hours, photos, location context)
- Booking platforms (booking.com, airbnb, travelminit) if lodging
- Any owned website fragments, news mentions, regional tourism boards
- The business's own posts — especially the bio, pinned content, and recent activity

Be patient with names. Small-business names often have alternate spellings, diacritics, or are tagged on social rather than searchable. Try a few variants.

### What to collect

1. **Identity** — official name, tagline if any, brief self-description in their own words.
2. **Location** — full address, town/region, GPS if available, proximity context ("12 km from Sibiu", "in the Făgăraș mountains", "old town center").
3. **Contact** — phone numbers, email, social handles + URLs, WhatsApp, any booking links.
4. **What they offer** — rooms / services / menu / experiences. Be specific.
   - **Lodging:** room types, capacity per room, price per night in the business's local currency (note the currency explicitly). If a price isn't published, say "price not listed".
   - **Services:** named services with prices where available.
   - **Restaurants:** menu structure (categories), signature items, price range.
   - **Mixed:** list each offering type separately.
5. **Hours / availability** — opening hours, seasonal closures, check-in / check-out times if lodging.
6. **Amenities** — wifi, parking, pet-friendly, breakfast, sauna, fireplace, accessibility, kid-friendly, EV charging, etc.
7. **Reviews & reputation** — average rating, review count, recurring themes both positive and negative. Pull a few representative quotes (in their original language).
8. **Visual identity hints** — what kinds of photos do they post? Interior style? Mood? Recurring colors? Any logo visible?
9. **Audience / positioning** — who actually stays/eats/buys here? Locals, domestic travelers, foreign tourists, families, couples, business travelers?
10. **Notable details** — anything that gives this business character. The owner's story, the building's history, a recurring event, a local specialty they're known for.

### Vibe and palette

After research, propose:

**Vibe paragraph (2–4 sentences).** Grounded in the actual evidence you collected — their photos, their reviews, their location. Specific, not generic. Bad: "warm and welcoming with a modern touch". Good: "Rustic mountain hospitality with a quiet, grounded feel. The space leans into raw wood, woven textiles, and big windows facing the forest — the kind of place where guests come to slow down rather than party. Family-run, unfussy."

**3-color palette.** Each color gets a hex code, a descriptive name, and an explicit role:

- **Primary** — headers, primary buttons, dominant brand color
- **Accent** — highlights, secondary CTAs, hover states
- **Neutral / Background** — page background and large surfaces

Example: `Primary #2F4A3A (forest green)` / `Accent #C97B4E (terracotta)` / `Neutral #F5EFE6 (warm cream)`.

Pull colors from their actual photos when you can — sample dominant tones from the social feed rather than inventing them.

### Phase 1 output

Save to `<business-slug>/research.md` in the workspace. Use the sections above as headings. End with the vibe paragraph and palette.

When done, share a `computer://` link to `research.md`, give a one-paragraph summary, and ask the user if they want to proceed to Phase 2.

---

## Phase 2 — Plan

Goal: produce two files Claude Code reads to build the site.

### Files to produce

**1. `frontend_design_skill.md`** — a Claude Code project skill the build agent reads throughout the build. Contains the brand, the content, the section structure, and the hard layout rules. Fill in `references/frontend_design_skill_template.md` with the actual values from research.

**2. `TASK.md`** — the kickoff prompt for Claude Code. Tells it: read the skill, scrape photos from these social URLs into `assets/`, then build the sections in order. Fill in `references/task_template.md`.

Both files go in the per-business subfolder. Read the templates before filling them in — they're the source of truth for structure.

### Fixed section structure (default)

Use this order. Omit any section that doesn't apply (a one-room cabana skips the rooms display section; a barbershop skips "experiences"):

1. **Hero** — full-width image, business name, one-line value prop in English, single CTA (call / book / contact).
2. **About** — short English paragraph + one supporting image. Symmetrical two-column on desktop.
3. **Single display section** — rooms / services / menu / experiences (whichever applies). ALL items of that content type live here in ONE section. Fixed-size card grid on desktop, horizontal snap-scroll carousel on mobile.
4. **Gallery** — fixed-size photo tile grid. Same mobile carousel rule.
5. **Contact + map** — phone, address, hours, embedded map, optional contact form. Symmetrical info-left / map-right on desktop.

### Hard layout rules (non-negotiable)

These come straight from the user and must appear prominently in BOTH `frontend_design_skill.md` and `TASK.md`:

- **Symmetrical layouts.** Mirror across the vertical axis where possible. Avoid lopsided splits.
- **Fixed component sizes.** Cards, tiles, and feature blocks have explicit dimensions — they do NOT grow with their content. Long text is truncated with `line-clamp`; tall images are cropped with `object-cover`. This is what keeps rows aligned regardless of input length.
- **No filter UIs.** No "filter by type/price/amenity" sections. No tabs that switch between subsets of items.
- **One display section per content type.** All rooms together. All services together. All menu items together. Never split a content type across multiple filtered sections.
- **Mobile = horizontal snap-scroll carousel.** Any multi-item section becomes an Instagram-style horizontal carousel on mobile — snap scrolling, more compact than desktop, fixed card width.
- **English copy throughout.** Headings, body, CTAs, alt text, and meta tags — all in English. Proper nouns (business name, street name, dish names, regional terms) can keep their original spelling and diacritics; everything else is English.
- **Stack: Node.js + Tailwind.** Every frontend feature implemented with Node and Tailwind utility classes only. No other CSS frameworks.

Explain the *why* of these rules in the briefing files — symmetry and fixed sizes prevent the lopsided look that happens when cards stretch to fit different content, and the no-filter rule keeps the page calm and prevents the "fake-startup" interaction patterns that don't actually help a small business's customers.

### Photo handling

Put this in `TASK.md` explicitly: Claude Code should download photos from the listed social URLs into `assets/` BEFORE building.

Suggest a method (a small Node script using `playwright` or a similar library — IG and FB both render photo grids the browser can scroll). Save with descriptive filenames. If a profile is private or rate-limited, the build agent should surface the failure clearly rather than silently skipping.

Do NOT put photo paths into `frontend_design_skill.md` until they exist on disk — leave that for Claude Code to fill in once `assets/` is populated.

### Phase 2 output

After writing both files, share `computer://` links to each and a one-line summary of what's in them. Also point at the empty `assets/` folder so the user knows Claude Code will fill it.

---

## Templates

- `references/frontend_design_skill_template.md` — fill in the placeholders during Phase 2
- `references/task_template.md` — same, for the kickoff prompt

Read both templates before writing the final files — they encode the structure the user expects.

## Edge cases and judgment

- **Sparse social presence.** If the business has only 4 photos and three reviews, say so in the report. Don't invent vibe or amenities to fill space. The brief should be honest about what's missing — Claude Code can ask the human for more material.
- **Multiple business types in one** (e.g., a pension with a restaurant). Treat each as its own content type with its own single display section. Don't merge them into one filtered list.
- **One-of-one offerings** (a single cabin to rent, a single service). Skip the display-grid section entirely — fold the details into the About or Hero section.
- **Owner refuses to publish prices.** Note this in research. In `TASK.md`, instruct Claude Code to leave a clear "Contact us for pricing" placeholder rather than fabricating.
- **Local-language audience.** Default site copy is English. If the business clearly serves a local-language audience (reviews predominantly non-English, bi)