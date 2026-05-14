# TASK — Build the <Business Name> website

You are building a marketing website for **<Business Name>**, a <business type> located in <town/region>. The complete brand and content brief is in `frontend_design_skill.md` — **read it end-to-end before doing anything else**. The rules in that file are non-negotiable.

Site copy is in English. Proper nouns (the business name, dish names, street names, regional terms) keep their original spelling and diacritics; everything else on the page is English.

## Stack
- **Node.js** for any build or server logic
- **Tailwind CSS** for all styling — no other CSS frameworks
- Static site preferred (Astro, Eleventy, or Next.js static export)

## Step 0 — Read the brief
Open `frontend_design_skill.md` and read it fully. The brand identity, full content (rooms / services / menu / hours / contact), color palette, section structure, and hard layout rules all live there.

## Step 1 — Download the photos

The business's photos live on social media. Pull them into `assets/` before you start building UI.

Sources:
- Instagram: <IG URL>
- Facebook: <FB URL>
- <Other URLs from research>

Suggested approach: a small Node script using `playwright` (or a similar headless browser) to scroll the photo grid and save each image. Use descriptive filenames. If a profile is private or rate-limited, surface the failure clearly — do not silently skip.

Save photos to `assets/` at the project root. Reference them by relative path in the site. Do not hot-link from social media.

## Step 2 — Build the sections, in this order

Build exactly these sections. Omit any that don't apply to this business (the brief tells you which apply):

1. **Hero** — full-width image, business name, one-line value prop in English, single CTA (call / book / contact).
2. **About** — short English paragraph + one supporting image. Symmetrical two-column on desktop.
3. **Single display section** — rooms / services / menu / experiences (whichever applies to this business). ALL items of that content type in ONE section. Fixed-size card grid on desktop; horizontal snap-scroll carousel on mobile.
4. **Gallery** — fixed-size photo tile grid. Same mobile carousel behaviour.
5. **Contact + map** — phone, address, hours, embedded Google Map, optional contact form. Symmetrical info-left / map-right on desktop.

## Hard rules (do not deviate)

These are repeated from the brief because they're the most-violated rules in practice:

- **All copy in English** — headings, body, CTAs, alt text, meta tags. Proper nouns (business name, dish names, regional terms) keep their original spelling; everything else is English.
- **Symmetrical layouts.** Mirror across the vertical axis where possible. Avoid lopsided splits.
- **Fixed component sizes.** Cards and tiles have explicit dimensions; they do NOT grow with their content. Use `line-clamp-2` (or similar) for long text. Use `object-cover` so images crop instead of stretching containers.
- **No filter UIs.** No "filter by type / price / amenity" sections. No tabs that switch between subsets.
- **One display section per content type.** All rooms together. All services together. Never split across multiple filtered sections.
- **Mobile carousels.** Multi-item sections become Instagram-style horizontal snap-scroll on mobile (`snap-x snap-mandatory overflow-x-auto`), more compact than desktop, fixed card width.

The *why*: symmetry + fixed sizes keep rows aligned regardless of input, which is what makes a small-business site feel intentional instead of stretched. The no-filter rule keeps the page calm — visitors to a pension or barbershop don't need faceted search, they need to see what's offered and how to get in touch.

## Definition of done

- Every section in Step 2 is implemented and styled with Tailwind.
- All copy is in English and matches the vibe in the brief.
- Layout is symmetrical and components have fixed sizes that don't grow with content.
- Mobile view uses horizontal snap-scroll carousels for any multi-item section.
- All photos are local in `assets/`, not hot-linked.
- The site builds cleanly via Node.
- `<title>`, `<meta description>` (in English), `<html lang="en">`, and `og:image` are set; basic `LocalBusiness` schema is included.

## What to ask th