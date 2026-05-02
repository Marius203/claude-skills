# Hosting reference — how to render from different sources

The rendering step is the same in principle across hosts — Playwright, 2x density, scroll to trigger lazy loads — but access and authentication differ. Pick the right approach based on where the site lives.

## Claude Artifact URLs (`*.claudeusercontent.com`)

These are Claude's in-browser preview URLs, typically generated from a Claude Design project or an HTML artifact.

- **`web_fetch` is blocked** for this domain in some contexts — it may refuse with a permissions error. Don't rely on it.
- **Playwright works directly** on these URLs inside the sandbox. Pass the full URL including query params to `render_site.js`.
- The artifact may be a client-rendered React app — the DOM is not in the initial HTML. This is why `render_site.js` waits for `networkidle` AND scrolls through the page: both are required.
- Images typically come from Unsplash or a CDN, which Playwright can fetch.

Command:
```bash
node scripts/render_site.js "<full-artifact-url-with-query-params>" /tmp/render_out
```

## Vercel deployments

Vercel is the most common host for Next.js / React production sites. Two scenarios:

### A) Public Vercel deployment

If the deployment is publicly accessible (no auth required), it's just a live URL. Use Playwright directly:

```bash
node scripts/render_site.js "https://myproject.vercel.app" /tmp/render_out
```

This also applies to Vercel-hosted sites on custom domains (e.g., `takeoverlabs.com` proxied through Vercel).

### B) Protected Vercel deployment (deployment protection enabled)

Vercel offers "Deployment Protection" that puts preview deployments behind Vercel SSO or password auth. These will return a login screen to Playwright, which is useless for rendering.

**Use the Vercel MCP tool `get_access_to_vercel_url`** (it's a deferred tool — load it with `tool_search(query="vercel access")` first). It creates a temporary shareable link that bypasses the auth. Pass that bypass URL to Playwright instead.

Flow:
1. `tool_search(query="vercel access bypass")` — loads `Vercel:get_access_to_vercel_url`
2. Call `Vercel:get_access_to_vercel_url` with the protected URL
3. Take the returned bypass URL and pass it to `render_site.js`

If you're unsure whether a Vercel site is protected: try Playwright first. If the capture comes back looking like a login screen or Vercel authentication page (you'll see "Log in to Vercel" or "This deployment is protected"), use the bypass flow.

### Vercel deployments with Chromium quirks

Some Vercel-deployed Next.js sites use `next/image` or `next/font` in ways that behave differently in headless Chromium — typically fonts that swap late, or images that never trigger without a real viewport. Mitigations already baked into `render_site.js`:
- `waitUntil: "networkidle"` + 3.5s wait for late assets
- Explicit `document.fonts.ready` await
- Slow scroll pass (180ms steps) to trigger intersection-observer lazy loads

If a deployment still captures blank sections after all this, try: increase the post-scroll wait to 4-5 seconds, or scroll each `#id` section into view individually and wait 1.5s before the per-element screenshot (the script already does this, but you can tune the timeout).

## Localhost / uploaded HTML files

If the user hands you a local HTML file (as an upload) or a folder of static files:

```bash
# From the directory containing the HTML
cd /home/claude/user_upload_dir
python3 -m http.server 8765 &
sleep 1
node /path/to/scripts/render_site.js "http://localhost:8765/index.html" /tmp/render_out
kill %1  # stop the server
```

## Any other live URL

Same as the public Vercel case — point Playwright at it and go. The scroll + wait pattern handles most real-world sites without tuning. Sites that are genuinely hostile to headless browsers (Cloudflare challenges, hard bot detection) may block. In that case, ask the user for a screenshot or a static deployment they can share.

## A note on component boundaries

After rendering, inspect `dom_map.json`. Sites with semantic IDs (`#hero`, `#about`, `#models`) are ideal — `section_<id>.png` captures are clean. Sites without IDs fall back to `main > section:nth-child(N)` indexing, which is less robust but works for most modern React apps.

If the user's site is a single-page layout with no `<section>` landmarks, capture `fullpage.png` and let the user mark component boundaries visually — then use `crop_box` on the 2x full-page image instead of per-element captures.
