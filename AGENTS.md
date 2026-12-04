# SITE FACTORY — shared rules for every agent (Opus, Codex, Gemini)

This file is the single source of truth. Read it fully before any task. Never ask the human to re-explain the workflow.

## 1. Purpose (never changes)
Build a library of ORIGINAL website themes, re-skinned into demos for 20 business verticals x 3 tones, to sell to small business owners.
Reference sites are inspiration for style, motion and feeling only. Never copy their logos, brand names, copy text, or images.

## 2. Roles
| Agent | Role | Writes to |
|---|---|---|
| Human | Records reference sites, approves demos, does outreach, pastes Gemini output into the repo | `sites/<name>/spec.md`, `queue.md` |
| Gemini | Visual Director: watches a recording, writes the spec (emotion, audience, tokens, motion, interactions, fit PROPOSAL, asset list) | spec text only (human pastes it) |
| Codex | Art: generates the images listed in a spec | `sites/<name>/assets/` |
| Opus | Strategist + builder: decides final vertical fit, builds the theme and demos, keeps coverage, writes lessons | `themes/`, `demos/`, `coverage.md`, `system/lessons.md`, `queue.md` |

Gemini only PROPOSES fit. Opus DECIDES fit and owns `coverage.md`.

## 3. Status flow (`queue.md`)
`spec` → `assets` → `built` → `live`

| Status | Set by | Next owner does |
|---|---|---|
| `spec` | Human (after pasting spec.md) | Codex: generate assets. If spec says `ASSETS NEEDED: 0`, Codex sets `assets` directly. |
| `assets` | Codex | Opus: build theme + demos |
| `built` | Opus | Human: review and approve |
| `live` | Human | Opus: update coverage, nothing else |

Each agent: process every row whose status is assigned to it, then move the row forward. Never skip a status. Never edit rows that belong to another owner.

## 4. Fixed lists (use exact slugs)
Tones: `premium`, `friendly`, `bold`

Verticals:
`restaurant`, `salon-spa`, `dental-clinic`, `gym`, `real-estate`, `law`, `accounting`, `interiors`, `contractor`, `home-services`, `auto`, `photographer`, `weddings-events`, `hotel-travel`, `boutique-shop`, `coaching-education`, `saas`, `agency`, `nonprofit`, `medical-specialist`

Do not invent new verticals or tones. Opus may propose additions in `system/lessons.md`; the human approves.

## 5. Folder layout and naming
```
sites/<name>/spec.md          reference spec from Gemini (<name> = short slug, e.g. calm-studio-01)
sites/<name>/assets/          images from Codex (exact filenames from the spec)
themes/<theme>/               base theme built by Opus (<theme> = name slug)
demos/<vertical>-<tone>/      theme re-skinned for one vertical (e.g. dental-clinic-premium)
system/gem.md                 Gemini skill instructions (copy into Gemini skill "visual-director")
system/spec-template.md       spec format
system/lessons.md             what worked / what to avoid (all agents read; Opus writes)
queue.md                      work queue
coverage.md                   vertical x tone matrix (Opus owns)
```
Slugs: lowercase, digits, hyphens only.

## 6. Output contracts
- Spec: must follow `system/spec-template.md` exactly.
- Codex: images only, exact filenames and sizes from the spec's assets list. No text, logos, or watermarks inside images. Final message: list of files written.
- Opus build: one self-contained `index.html` per theme and per demo (inline CSS/JS, Google Fonts allowed), mobile responsive, respects `prefers-reduced-motion`.
  - Rebuild EVERY section `S#` in order, with the same type, composition, component anatomy, states, navigation and motion. Every `must preserve` item is mandatory.
  - Only content changes: copy, images, names and brand are original. Structure and behavior are preserved.
  - Every global interaction `G#` and component state must be implemented, or listed in `system/lessons.md` as skipped with a reason.
  - Demos keep the theme's sections and behaviors; only content, imagery and (if needed) colors change per vertical.

## 7. Rules for every agent
- Read `system/lessons.md` before working.
- Do the task without asking questions; if something is missing, make the most reasonable choice and note it in your final message.
- Human-facing output starts with what the human must do next, in numbered steps. No explanations of the work.
- Placeholder business names and copy must be invented and generic.
