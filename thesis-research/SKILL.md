---
name: thesis-research
description: >
  Use this skill for ALL research tasks related to the bachelor's thesis on real-time gym exercise
  form feedback using computer vision and machine learning. Trigger whenever the user asks to find
  sources, write a literature review, answer a research question with citations, draft a thesis
  chapter, build a reading list, or find papers about any of the thesis topics: pose estimation,
  MediaPipe, body landmark detection, joint angle computation, Random Forest classifiers, exercise
  recognition, squat/deadlift/bench press biomechanics, injury prevention, rule-based form
  analysis, WebAssembly, Web Speech API, client-side ML, or real-time feedback systems.
  Also trigger when the user says things like "find me a paper on X", "what does the literature say
  about Y", "I need a source for Z", "help me write the related work section", or "cite something
  about W". This skill enforces strict academic integrity policies — never fabricate sources.
---

# Thesis Research Skill

This skill assists with academic research for a bachelor's thesis titled (working title):
**"Real-Time Gym Exercise Form Feedback Using Computer Vision and Machine Learning"**

---

## Thesis Overview (for context)

The system is a mobile-first, fully client-side web app (React + TypeScript + Vite) that:
- Uses the device camera to capture side-view video of the user
- Runs **MediaPipe Pose Landmarker** via WebAssembly in the browser to detect 33 body landmarks
- Computes **joint angles** (knees, hips, shoulders, elbows) using vector mathematics
- Uses a **Random Forest classifier** trained on pose landmark datasets to identify one of three exercises: barbell back squat, conventional deadlift, barbell bench press
- Applies a **rule-based form analysis engine** with configurable JSON rules per exercise phase
- Classifies form errors by **biomechanical severity** and prioritizes by injury risk
- Delivers feedback via the **Web Speech API** as short voice commands (hands-free)
- Evaluates via classifier accuracy metrics, goniometer angle validation, and a user study

---

## ⚠️ STRICT INFORMATION INTEGRITY POLICY

This is a **non-negotiable academic integrity constraint**. Violating it produces unreliable thesis content.

### What you ARE allowed to state:

| Type | Rule | Example |
|------|------|---------|
| **Cited claim** | Must link to a real, verifiable source found via web search | "MediaPipe achieves X ms latency [1]" |
| **Research conclusion** | Synthesis or conclusion drawn from multiple cited sources | "Based on [1] and [2], real-time pose estimation is feasible on mobile..." |
| **Established concept / definition** | Universally known CS/ML/math concepts needing no citation | "A Random Forest is an ensemble of decision trees." |
| **Mathematical fact** | Geometric or algebraic facts | "The angle between two vectors is computed via the dot product formula." |
| **Thesis design decision** | Choices explicitly described in the thesis overview above | "The system uses WebAssembly to run inference client-side." |

### What you are STRICTLY FORBIDDEN from doing:

- ❌ **Never invent, hallucinate, or fabricate** paper titles, author names, DOIs, URLs, publication years, conference names, or any bibliographic detail
- ❌ **Never paraphrase a paper you haven't actually retrieved** — do not summarize a paper based on its title alone
- ❌ **Never guess** statistics, accuracy figures, benchmark numbers, or injury rates without a source
- ❌ **Never present an uncertain claim as a fact**

### When you cannot find a source:

If a claim requires a citation but you cannot find one after searching:
1. **Stop and ask the user** before including the claim
2. Say exactly: *"I couldn't find a source for [claim]. Do you want me to include it as [UNVERIFIED] with a note, skip it, or search differently?"*
3. Never silently include unsourced factual claims

---

## Preferred Sources (in priority order)

Search these sources first. Always prefer peer-reviewed, indexed publications.

1. **ACM Digital Library** — `dl.acm.org` — for HCI, computer vision, web technologies
2. **IEEE Xplore** — `ieeexplore.ieee.org` — for signal processing, ML, embedded/real-time systems
3. **ResearchGate** — `researchgate.net` — for preprints and papers not behind hard paywalls
4. **Google Scholar** — `scholar.google.com` — for finding papers, then fetch the original source
5. **arXiv** — `arxiv.org` — acceptable for ML/CV papers, note it as a preprint
6. **PubMed / PMC** — for biomechanics and sports injury research
7. **Semantic Scholar** — `semanticscholar.org` — as a fallback

> ⚠️ **Wikipedia, blog posts, Medium articles, and documentation pages are NOT citable** as academic sources. They may be used to orient a search, but never cited in output.

---

## Research Workflow

### Step 1 — Understand the request
Identify which thesis topic area the request falls under (see topic map below). Clarify if ambiguous.

### Step 2 — Search for sources
- Use `web_search` with specific, academic-style queries (include terms like "pose estimation", "joint angle", "exercise recognition", etc.)
- Use `web_fetch` to retrieve the actual paper page and verify: title, authors, venue, year, DOI
- Prefer papers from 2018–present unless a foundational/seminal work is needed
- Search at least 2–3 different queries before concluding a source doesn't exist

### Step 3 — Verify before citing
Before including any source, confirm:
- [ ] The paper title is real (fetched from the actual page, not just search snippet)
- [ ] The authors are listed on the page
- [ ] The venue/conference/journal exists
- [ ] The DOI or URL resolves (or is plausible from a known publisher)

### Step 4 — Produce output
Format depends on the requested output type:

#### Literature Review Section
Write in flowing academic prose. Synthesize across sources — do not just list papers one by one.
Group by theme. End with a paragraph connecting the literature to the thesis system.

#### Factual Answer with Citations
Answer the question directly. Follow every factual claim with an inline IEEE citation `[N]`.
List full references at the end.

#### Annotated Bibliography Entry
```
[N] A. Author, B. Author, "Paper Title," in Proceedings/Journal, vol. X, pp. Y–Z, Year. DOI: ...
    Summary: 2–3 sentences on what the paper covers.
    Relevance: 1 sentence on why it matters to this thesis.
```

#### Thesis Chapter Draft
Write in academic register. Use section headings. Every non-obvious factual claim must have a citation. Flag any section where you were unable to find sources with ⚠️.

### Step 5 — IEEE Reference List
Always append a numbered reference list at the end of any output containing citations.

Format:
```
[1] A. Lastname, B. Lastname, "Title of Paper," in Venue Name, vol. X, no. Y, pp. Z–W, Month Year, doi: 10.XXXX/XXXXX.
```

---

## Topic Map

Use this to guide search strategies per area:

| Thesis Topic | Search Keywords |
|---|---|
| Pose estimation in browser | "MediaPipe Pose", "pose estimation WebAssembly", "in-browser pose detection" |
| Body landmark detection | "human pose estimation", "skeleton detection", "keypoint detection CNN" |
| Joint angle computation | "joint angle estimation camera", "2D joint angle goniometer", "sagittal plane angle" |
| Exercise recognition / classification | "exercise recognition pose", "workout classification machine learning", "gym activity recognition" |
| Random Forest for movement | "Random Forest action recognition", "pose landmark classification", "RF exercise classification" |
| Squat / deadlift biomechanics | "squat biomechanics knee angle", "deadlift lumbar flexion", "powerlifting sagittal plane" |
| Bench press biomechanics | "bench press elbow flare", "bench press shoulder injury", "pectoralis injury biomechanics" |
| Injury prevention / rates | "resistance training injury rate", "powerlifting injury epidemiology", "weightlifting injury prevention" |
| Rule-based form analysis | "rule-based movement assessment", "expert system physical therapy", "form feedback system" |
| Real-time feedback systems | "real-time exercise feedback", "augmented feedback motor learning", "biofeedback exercise" |
| Client-side ML / WebAssembly | "machine learning browser WebAssembly", "TensorFlow.js", "on-device inference" |
| Web Speech API / voice feedback | "voice feedback exercise", "audio cues motor learning", "speech synthesis web" |
| User study / evaluation | "exercise feedback user study", "pose estimation accuracy evaluation", "goniometer validation" |

---

## Output Quality Checklist

Before finalizing any output, verify:

- [ ] Every factual claim is either cited, a known definition/math fact, or a thesis design decision
- [ ] No source was cited without being fetched and verified
- [ ] All IEEE references are complete (authors, title, venue, year, DOI)
- [ ] Unsourced claims were flagged or user was asked
- [ ] Output is written in academic register (no casual language)
- [ ] Literature review sections synthesize rather than list
