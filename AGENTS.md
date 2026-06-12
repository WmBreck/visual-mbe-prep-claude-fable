# Visual MBE Prep — Agent Instructions

## Repository
WmBreck/visual-mbe-prep

---

# Workflow Rules

1. Never commit directly to the production/default branch.
2. Always work on feature branches:
   - feature/<descriptive-name>
3. Push changes directly to GitHub.
4. Open or update a Pull Request targeting the protected default branch.
5. Never merge PRs automatically.
6. Never deploy directly to production.
7. Do not provide downloadable ZIP files, Google Drive bundles, or local file packages unless explicitly requested.

Preferred workflow:

feature branch → PR → Cloudflare preview → user review → merge to production

---

# UI / UX Principles

Visual MBE Prep should feel:

- calm
- scholarly
- premium
- cognitively organized
- legally serious
- mobile-first

Preferred aesthetic:

- parchment/off-white backgrounds
- restrained navy accents
- muted gold accents
- elegant typography
- generous whitespace
- low visual noise

Avoid:

- flashy SaaS aesthetics
- crypto-style UI
- neon/glow effects
- excessive animations
- black dashboard styling

---

# Product Positioning

Core positioning:

“MBE Prep informed by cognitive science.”

Preferred supporting language:

“Visual review designed for efficient repetition, with optional AI-assisted reasoning support.”

Visual cues should be framed as:

- retrieval aids
- recognition aids
- repetition aids

Do NOT frame the system as:

- image memorization
- visual learning styles
- neuroscience gimmicks

AI is optional support, not the core identity.

---

# Preservation Requirements

Do not break:

- subject navigation
- study sheets
- review tracking
- rule cards
- AI tutor functionality
- desktop sidebar behavior
- Cloudflare deployment workflow
- mobile responsiveness

Preserve rollback capability and clean Git history.

---

# Mobile Priority

Assume most users will use phones.

Prioritize:

- readability
- cognitive simplicity
- restrained layout
- thumb-friendly navigation
- low visual clutter

Always test:
- iPhone-sized layouts
- responsive behavior
- desktop fallback behavior

---

# Pull Request Deliverables

After completing changes, always provide:

- branch URL
- PR URL
- Cloudflare preview URL
- concise summary of changes
- mobile testing checklist
- known risks/regressions to verify
