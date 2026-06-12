# Visual MBE Prep — Deployment Guide
_Version 1.0 — May 2026_
_Architecture: Vanilla JS static app on Cloudflare Pages_

---

## Current Architecture Note — May 30, 2026

This file contains historical Visual MBE Prep deployment notes. The current
public repository serves two product surfaces from the same Cloudflare Pages
project:

- `corelegalrules.com/` → root `index.html`
- `visualmbeprep.com/` → internal Worker rewrite to `visual-mbe-prep/`

`_worker.js` currently preserves POST `/api/ai-tutor` and the hostname-aware
Visual MBE Prep root rewrite. It does not currently inject Supabase variables
into HTML. Use `PROJECT_CONTROL.md` as the current architecture source of truth
before changing deployment behavior.

---

## Current Architecture

```
Browser
  └── Cloudflare Pages (serves static files)
        └── _worker.js (Cloudflare Worker)
              ├── Injects SUPABASE_URL + SUPABASE_ANON_KEY into index.html at request time
              ├── Proxies POST /api/ai-tutor → Anthropic API (keeps key server-side)
              └── Serves index.html, app.js, style.css as static assets

index.html  — app shell, mounts DOM roots
app.js      — all client logic, reads Supabase via REST, renders UI
style.css   — full design system
_worker.js  — Cloudflare Pages Worker (env injection + AI proxy)
```

**No build step. No npm. No framework.** Cloudflare serves the files directly.
The Worker intercepts HTML requests and injects environment variables before delivery.

---

## Required Environment Variables

Set these in Cloudflare Pages → Project → Settings → Environment Variables.

| Variable | Value | Visibility |
|---|---|---|
| `SUPABASE_URL` | `https://lerykbtutzwnrjongwvz.supabase.co` | Public (injected into HTML) |
| `SUPABASE_ANON_KEY` | Your Supabase anon/public key | Public (injected into HTML) |
| `ANTHROPIC_API_KEY` | Your Anthropic API key | **Secret — never expose to client** |

**Where to find these values:**
- `SUPABASE_URL` and `SUPABASE_ANON_KEY`: Supabase dashboard → Project Settings → API
- `ANTHROPIC_API_KEY`: console.anthropic.com → API Keys

Set all three for both **Production** and **Preview** environments.

---

## Cloudflare Pages Deployment Settings

In Cloudflare Pages → Create Project → Connect to Git:

| Setting | Value |
|---|---|
| Repository | `WmBreck/visual-mbe-prep` |
| Production branch | `main` |
| **Build command** | _(leave blank — no build step)_ |
| **Build output directory** | _(leave blank — or set to `/`)_ |
| Root directory | _(leave blank)_ |

**Important:** Because this is a vanilla JS static app with a `_worker.js` file,
Cloudflare automatically detects and activates the Worker. No build command is needed.

If Cloudflare requires a build command, enter: `echo ok`
If Cloudflare requires an output directory, enter: `/`

---

## How the Worker Injects Environment Variables

`_worker.js` intercepts every HTML request and replaces this comment in `index.html`:

```html
<!-- Env vars injected by Cloudflare Pages at build time via _worker.js or pages functions -->
```

With this script tag:

```html
<script>
window.__ENV = {
  SUPABASE_URL: "https://lerykbtutzwnrjongwvz.supabase.co",
  SUPABASE_ANON_KEY: "your-anon-key",
};
</script>
```

`app.js` reads `window.__ENV` on startup. The Anthropic key never reaches the browser —
it stays in the Worker and is used only for the `/api/ai-tutor` proxy endpoint.

---

## Local Testing (No Build Required)

The app reads from live Supabase, so local testing requires a running HTTP server
(browsers block ES module imports from `file://` URLs).

**Option 1 — Python (fastest, no install):**
```bash
cd /path/to/visual-mbe-prep
python3 -m http.server 8080
# Open http://localhost:8080
```

**Option 2 — Node http-server:**
```bash
npx http-server . -p 8080
# Open http://localhost:8080
```

**For local env vars:** Edit the fallback block in `index.html` temporarily:
```html
<script>
  if (!window.__ENV) {
    window.__ENV = {
      SUPABASE_URL:      'https://lerykbtutzwnrjongwvz.supabase.co',
      SUPABASE_ANON_KEY: 'your-anon-key-here',  // paste for local dev only
    };
  }
</script>
```

Do not commit this change with real keys. The Worker handles this in production.

---

## Deployment Steps (First Time)

1. **Set env vars** in Cloudflare Pages dashboard (see table above)
2. **Connect repo** in Cloudflare Pages → Create Project → `WmBreck/visual-mbe-prep`
3. **Trigger deploy** — Cloudflare deploys automatically on every push to `main`
4. **Verify** at `visualmbeprep.com`:
   - Sidebar shows 7 subjects
   - Clicking a subject expands clusters
   - Clicking a cluster renders rule cards
   - Clicking a card opens drill-down panel
   - AI tutor input appears at bottom of drill-down

---

## Ongoing Deployment (After First Setup)

Every push to `main` triggers automatic redeployment. No manual steps needed.

To push a file update from a Claude session:
```bash
# Claude reads GITHUB_TOKEN from Supabase project_secrets table
# and pushes via GitHub API — no local git required
```

---

## Supabase Connection Details

| Item | Value |
|---|---|
| Project ID | `lerykbtutzwnrjongwvz` |
| Region | East US (Ohio) |
| REST endpoint | `https://lerykbtutzwnrjongwvz.supabase.co/rest/v1/` |
| Auth method | Anon key in `apikey` + `Authorization` headers |
| SDK used | None — direct REST fetch calls in app.js |

The app uses explicit `SELECT` column lists in every query.
Adding new columns to Supabase tables will never break the app.

---

## Known Deployment Dependencies

| Dependency | Status | Notes |
|---|---|---|
| Supabase project | ✅ Live | 144 rules across 7 subjects |
| rule_images.cartoon_url | ⚠️ Partial | 8 CivPro images live; 136 pending Ideogram |
| ANTHROPIC_API_KEY | ⚠️ Required for AI tutor | App degrades gracefully if missing (503 shown in chat) |
| Custom domain | ⚠️ Configure in Cloudflare | visualmbeprep.com → point to Pages project |

---

## Future React/Vite Migration Plan

The current vanilla JS app is the stable baseline. React migration happens
**only after** the live app is validated with real students.

**When to migrate:**
- App is live and stable at visualmbeprep.com
- At least one subject fully reviewed and published
- Revenue or student validation achieved

**Migration approach (when ready):**
1. Create `react-migration` branch in GitHub
2. Initialize Vite in repo root: `npm create vite@latest . -- --template react`
3. Port components one at a time:
   - `Header.jsx` — nav bar
   - `Sidebar.jsx` — subject/cluster navigation
   - `RuleGrid.jsx` + `RuleCard.jsx` — card matrix
   - `DrillPanel.jsx` + `RuleDetail.jsx` — drill-down
   - `AITutor.jsx` — AI chat panel
4. Wire Supabase via `src/lib/supabase.js` using `@supabase/supabase-js`
5. Replace `_worker.js` env injection with Vite `.env` files + Cloudflare Pages env vars
6. Update Cloudflare build command to `npm run build`, output to `dist/`
7. Merge to main only after full parity with current app is confirmed

**Future components to scaffold during migration:**
- `RuleVideo.jsx` — YouTube embed placeholder
- `AIReasoningCoach.jsx` — reasoning error analysis
- `SubscriptionGate.jsx` — paywall tier control
- `SpacedRepetitionPanel.jsx` — review scheduling
- `Dashboard.jsx` — student progress overview
- `ScoreReportIntake.jsx` — NCBE score upload → personalized path

**Future services to create:**
- `src/services/supabase.js` — Supabase client + query helpers
- `src/services/ai.js` — AI tutor + reasoning coach calls
- `src/hooks/useProgress.js` — progress tracking (localStorage → Supabase)
- `src/context/AuthContext.jsx` — user auth state
- `src/context/TierContext.jsx` — subscription tier state

---

## File Inventory (as of May 2026)

| File | Purpose | Touch in deployment? |
|---|---|---|
| `index.html` | App shell | No |
| `app.js` | All client logic | No |
| `style.css` | Design system | No |
| `_worker.js` | Cloudflare Worker | No |
| `PROJECT_CONTROL.md` | Project governance | No |
| `DEPLOYMENT.md` | This file | Update as needed |
| `Project_Map.md` | Earlier project map | Reconcile with PROJECT_CONTROL.md |
| `visual-mbe-demo.html` | Original static demo | Keep for reference |
| `mbe_100_core_rules.rtf` | Original source database | Keep, do not delete |
| `content/` | Rule images folder | Keep |
| `data/` | Source data files | Keep |
| `python_scripts/` | Utility scripts | Keep |

---
_End of DEPLOYMENT.md_
