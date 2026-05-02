# Claude Skills

A collection of custom [Claude Skills](https://docs.claude.com) — modular instruction sets that teach Claude to handle specific tasks with my own playbooks, opinions, and workflows.

Each folder is a self-contained skill with a `SKILL.md` (and sometimes supporting scripts and references). Drop the folder into your Claude environment and the matching trigger phrases will activate it automatically.

## What's a skill?

A skill is a folder containing a `SKILL.md` file with YAML frontmatter (`name` + `description`) and a body of instructions. The `description` tells Claude when to load the skill; the body tells Claude what to do once it's loaded. Skills can also include scripts, reference documents, or other assets the instructions point to.

## The skills

### `closer-web-sales-ro`
Closing playbook for selling websites to Romanian SMBs that currently live only on Facebook or Instagram. Three-bucket rule (questions, restatements, short stories), belief-breaking discovery, objection handling, and Romanian-language phrasing.

### `cold-outreach`
End-to-end cold outreach system — emails, calls, DMs, voicemails. Covers list building, personalization at scale, sequence design, follow-up cadences, and response-rate optimization. Channel-agnostic.

### `design-emil`
UI polish and animation decisions in the spirit of Emil Kowalski's design engineering philosophy. For the small details that make software feel right.

### `romanticized-carousel`
Pipeline that turns a live website (or a Claude Artifact / Vercel preview) into a 6-slide editorial Instagram carousel. Warm paper backgrounds, terracotta accents, EB Garamond captions in Romanian, TakeoverLabs branding. Includes Playwright-based rendering scripts and Pillow compositing.

### `shadow-operator`
Workflow for partnering with micro-creators (10K–100K followers) to monetize their audiences through digital products, courses, and communities — on a revenue-split basis, behind the scenes.

### `thesis-research`
Academic research assistant for a bachelor's thesis on real-time gym exercise form feedback (computer vision + ML). Strict citation policy — never fabricates sources.

## How to use these

1. Clone or download this repo.
2. Drop any skill folder into your Claude skills directory (the location depends on the Claude product you're using).
3. Trigger the skill by using the phrases described in its frontmatter, or by mentioning the topic naturally — Claude will load it automatically.

## Structure

```
.
├── closer-web-sales-ro/
│   └── SKILL.md
├── cold-outreach/
│   └── SKILL.md
├── design-emil/
│   └── SKILL.md
├── romanticized-carousel/
│   ├── SKILL.md
│   ├── references/
│   │   ├── captions.md
│   │   ├── hosting.md
│   │   └── visual-system.md
│   └── scripts/
│       ├── compose_principles.py
│       ├── compose_slide.py
│       ├── download_fonts.sh
│       └── render_site.js
├── shadow-operator/
│   └── SKILL.md
└── thesis-research/
    └── SKILL.md
```

## License

MIT — see [LICENSE](LICENSE).
