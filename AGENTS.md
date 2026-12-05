# SITE FACTORY — shared rules for every agent (Opus, Codex, Gemini)

This file is the single source of truth. Read it fully before any task. Never ask the human to re-explain the workflow.

## 1. Purpose (never changes)
Build a library of ORIGINAL website themes, re-skinned into demos for 20 business verticals x 3 tones, to sell to small business owners.
Reference sites are inspiration for style, motion and feeling only. Never copy their logos, brand names, copy text, or images.

## 1b. Architecture: three layers (never mix them)
1. **Primitives** (`sections/`): one reusable section each (FAQ, hero, card carousel…). They preserve structure, component anatomy, states, navigation and motion from the spec. They are styled ONLY through CSS variables (tokens) and hold no hard-coded colors, fonts or copy.
2. **Tokens** (`tokens/`): swappable skins (palette, fonts, radius, spacing, shadow, motion speed). They are ORIGINAL: never reuse a reference site's exact palette or font pairing.
3. **Compositions** (`themes/`, `demos/`): a theme = one token set + an ordered list of primitives (they may come from different references). A demo = a theme + vertical content and images.

What must survive from a reference: the primitives. What must change: colors, fonts and content.

## 2. Roles
| Agent | Role | Writes to |
|---|---|---|
| Human | Records reference sites, approves demos, does outreach, pastes Gemini output into the repo | `sites/<name>/spec.md`, `queue.md` |
| Gemini | Visual Director: watches a recording, writes the spec (emotion, audience, tokens, motion, interactions, fit PROPOSAL, asset list) | spec text only (human pastes it) |
| Codex | Art: generates the images listed in a spec | `sites/<name>/assets/` |
| Opus | Strategist + builder: extracts primitives, designs original token sets, composes themes, decides vertical fit, builds demos, keeps coverage, writes lessons | `sections/`, `tokens/`, `themes/`, `demos/`, `coverage.md`, `system/lessons.md`, `queue.md` |

Gemini only PROPOSES fit. Opus DECIDES fit and owns `coverage.md`.

## 3. Status flow (`queue.md`)
`spec` → `assets` → `built` → `live`

| Status | Set by | Next owner does |
|---|---|---|
| `spec` | Human (by committing spec.md) | Codex: generate assets. If spec says `ASSETS NEEDED: 0`, Codex sets `assets` directly. If the spec has no assets section, Codex sets `assets` and notes it; Opus adds art later. |
| `assets` | Codex | Opus: extract primitives → new token set → compose theme → demos |
| `built` | Opus | Human: review and approve |
| `live` | Human | Opus: update coverage, nothing else |

Any `sites/<name>/spec.md` with no row in `queue.md` counts as status `spec`: the first agent that sees it adds the row `| <name> | spec | codex |` (use the folder name).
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
sections/<type>/<id>/         primitive: index.html (standalone preview) + section.html (snippet) + meta.md
                              <type> = spec section type (faq, hero, cards…); <id> = <type>-<source name>-<nn>, e.g. faq-calm-studio-01-01
sections/index.md             catalog of all primitives: id | type | emphasis | tone fit | source | must-preserve summary
tokens/<token-set>.css        :root CSS variables only (e.g. tokens/sage-serif.css); catalogued in tokens/index.md
themes/<theme>/               composition: recipe.md (token set + ordered primitive ids) + built index.html
demos/<vertical>-<tone>/      theme + vertical content/images (e.g. dental-clinic-premium)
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
- Opus build:
  - Primitives: extract EVERY spec section `S#` into `sections/`, preserving type, composition, component anatomy, states, navigation and motion. Every `must preserve` item is mandatory. Use only token variables for color/font/radius/shadow/speed; content via placeholders.
  - Token contract (every primitive and token set uses these names): `--bg --surface --text --muted --accent --accent-2 --border --font-display --font-body --radius-sm --radius-md --radius-lg --space --shadow --ease --dur`. Token sets may add extra variables; list them in `tokens/index.md`. Primitives must give every extra variable a fallback or rely only on documented extras.
  - Build tool: `python3 tools/compose.py <themes/x | demos/x>` renders `recipe.md` → `index.html` (+ webp assets); `--previews` renders every primitive. Shared foundation: `sections/_base/`.
  - Tokens: each new reference gets at least one ORIGINAL token set that keeps the reference's emotion but not its exact colors or fonts.
  - Themes and demos: one self-contained `index.html` each (inline CSS/JS, Google Fonts allowed), mobile responsive, respects `prefers-reduced-motion`. A theme may mix primitives from different sources.
  - Every global interaction `G#` and component state must be implemented, or listed in `system/lessons.md` as skipped with a reason.

## 7. Rules for every agent
- Read `system/lessons.md` before working.
- Do the task without asking questions; if something is missing, make the most reasonable choice and note it in your final message.
- Human-facing output starts with what the human must do next, in numbered steps. No explanations of the work.
- Placeholder business names and copy must be invented and generic.
