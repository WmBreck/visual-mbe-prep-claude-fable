# Visual Learning System — Coded-Image Specification (v1)

_Visual memory is the platform's core differentiator. This spec makes "coded image" a repeatable craft instead of a per-image art decision. It draws on dual-coding research (the picture-superiority effect — the PDF in `docs/reference/` covers the underlying literature): images aid recall when they **encode the rule's mechanics**, not merely decorate it._

## What makes an image "coded"
Every image must satisfy the **flip test**: shown only the image, a student who learned the rule can reconstruct its operative mechanics — and shown only the rule, they can predict the image. Decoration fails the flip test; encoding passes.

Three required layers per image:
1. **Trigger object** — one concrete object that *is* the memory hook (the frozen camera = "measured at filing"; the one-candle cake = "one-year limit").
2. **Mechanic in space** — the rule's logic expressed as spatial relation or physical state (the scale welded tilted = "substantially outweighed, admission wins ties"; the gate = "removal blocked").
3. **Trap echo** (optional but preferred) — a background detail that encodes the #1 exam trap (the moving van = "parties moving later doesn't matter").

## House style (constant across all images)
- Warm parchment background `#f7f4ef`, muted editorial-cartoon inks — matches site design.
- ONE focal action. If a description needs the word "and" twice, it's two images.
- **No rendered text, ever.** Generators garble text; meaning must live in objects. (The validator warns on prompts requesting captions.)
- No real or recognizable people, no branded IP, no graphic content (even Crim Law scenes stay abstract: a chalk outline is out; an empty hat labeled by shape, not words, is in).
- Same character style across a subject so cards feel like one deck.

## Prompt template
```
Editorial cartoon, warm parchment background (#f7f4ef), muted inks:
[TRIGGER OBJECT] [doing the MECHANIC as a physical action/spatial relation];
[TRAP ECHO detail in background].
Single clear focal action, clean composition, no readable text anywhere,
no real people, editorial-cartoon clarity.
```

Worked examples live in `pipeline/samples/*.json` (`visual_hook` + `image_prompt` fields): CP-001 (freeze-frame photographer), CP-097 (one-candle cake at the courthouse gate), EV-002 (welded-tilted scale).

## Generation workflow (the image sub-pipeline)
1. `visual_hook` + `image_prompt` are drafted in Stage 1 of the content pipeline and **reviewed in Stage 4** (checklist point 5: drawable and on-message?). Prompts are content; they get the same review discipline as rule text.
2. Batch-generate via Ideogram (existing tool of choice), 2 candidates per rule.
3. Human glance pass: binary keep / regenerate, seconds per image, max 2 regen rounds. Persistent failures keep the emoji fallback and queue for the next batch — never block a subject launch on one stubborn image.
4. File to `content/Rule Images/{RULE-ID}.png` per the existing URL convention; the site picks it up automatically.
5. Record the final prompt in `rule_images.cartoon_prompt` so regeneration is reproducible.

## Detail infographics (`{ID}-detail.png`)
Deferred. The card image carries the recognition load; detail infographics are a Stage-1 (long-term) item once telemetry shows students lingering on rule detail pages. Don't produce 144 of something before knowing one is used.

## Quality rubric (for the glance pass)
| Check | Pass means |
|---|---|
| Flip test | Image → rule mechanics reconstructable |
| One glance | Focal action readable at card thumbnail size |
| No text | Zero letterforms anywhere |
| Style match | Belongs in the same deck as its subject siblings |
| Trap echo | Background detail rewards the second look (bonus, not required) |

## Why this is the differentiator (and what to measure)
Incumbents compete on question volume; nobody ships a coherent visual-mnemonic deck for the MBE. The pilot's telemetry should test the premise directly: compare self-grade improvement ("Study More" → "Know It" transitions) for rules whose images students viewed vs. rules studied before their image existed. CivPro provides a natural experiment: 8 rules have had images for weeks; 32 are about to get them.
