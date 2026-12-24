# SITE FACTORY — shared rules for every agent (Codex, Opus)

This file is the single source of truth. Read it fully before any task. Never ask the human to re-explain the workflow.

## 1. Purpose (never changes)
Build a library of ORIGINAL website themes, re-skinned into demos for 20 business verticals x 3 tones, to sell to small business owners.
Reference sites are inspiration for style, motion and feeling only. Never copy their logos, brand names, copy text, or images.

## 1b. Architecture: three layers (never mix them)
1. **Primitives** (`sections/`): one reusable section each (FAQ, hero, card carousel…). They preserve structure, component anatomy, states and navigation from the spec; motion is added by the builder (§8). They are styled ONLY through CSS variables (tokens) and hold no hard-coded colors, fonts or copy.
2. **Tokens** (`tokens/`): swappable skins (palette, fonts, radius, spacing, shadow, motion speed). They are ORIGINAL: never reuse a reference site's exact palette or font pairing.
3. **Compositions** (`themes/`, `demos/`): a theme = one token set + an ordered list of primitives (they may come from different references). A demo = a theme + vertical content and images.

What must survive from a reference, 1:1 on phone: structure, spacing, sizes, motion, gestures. What must change: brand, colors, fonts, copy and images.

## 1c. Stack (decided by the human, 2026-12-05)
- **Production stack: Next.js (App Router) + Tailwind CSS v4 + Motion** in `web/`. This is the source of truth for primitives from now on.
- Primitives = React components `web/src/sections/<primitive-id>.tsx`, registered in `web/src/sections/registry.ts`, styled only with token utilities (`bg-accent`, `text-muted`, `rounded-tk-lg`, `font-head`, `shadow-lift`…), animated with `motion/react`.
- Tokens = `web/src/tokens/<set>.css` scoped by `[data-tokens="<set>"]`, mapped in `web/src/app/globals.css`.
- Compositions = `web/src/content/<slug>.json` (each is a route `/<slug>/`). `themes/*/recipe.md` and `demos/*/recipe.md` remain the editable source; regenerate JSON with `python3 tools/export_next_content.py <dirs>`.
- `sections/*/section.html` + `tools/compose.py` are the frozen v0 HTML prototypes behind the first published demo links. Do not add new HTML primitives.

## 2. Roles
| Agent | Role | Writes to |
|---|---|---|
| Human | Adds reference URLs to `urls.txt`, runs `python3 tools/pipeline/factory.py`, approves demos, does outreach | `urls.txt` |
| Pipeline (`tools/pipeline/`) | Records each URL (phone first: swipes, taps, layout, motion; then desktop), runs Codex, saves the spec + measurements + queue row, commits and pushes to main | `sites/<name>/spec.md`, `motion.json`, `layout-phone.json`, `queue.md` |
| Codex (director) | Visual Director: reads the screenshots and measurements, follows `system/gem.md`, writes the spec (emotion, audience, tokens, structure, states, fit PROPOSAL, asset list; no motion) | spec text only (the pipeline saves it) |
| Codex (builder) | Art + builder: generates spec images (`run queue`), then extracts primitives, designs original token sets, composes themes, decides vertical fit, builds demos, keeps coverage, writes lessons (`build queue`, §8) | `sites/<name>/assets/`, `web/`, `sections/`, `tokens/`, `themes/`, `demos/`, `coverage.md`, `system/lessons.md`, `queue.md` |
| Opus | Optional: `compose <vertical> <tone>` and instruction-file upkeep when the human asks | see `CLAUDE.md` |

The director only PROPOSES fit. The builder DECIDES fit and owns `coverage.md`.

## 3. Status flow (`queue.md`)
`spec` → `assets` → `built` → `live`

| Status | Set by | Next owner does |
|---|---|---|
| `spec` | Pipeline (or human) | Codex (`run queue`): create the site's original token set (§8 step 2), then generate assets in that palette. If spec says `ASSETS NEEDED: 0`, Codex sets `assets` directly. If the spec has no assets section, Codex sets `assets` and notes it; the builder adds art later. |
| `assets` | Codex (art) | Codex (builder, §8): extract primitives → new token set → compose theme → demos |
| `built` | Codex (builder) | Human: review and approve |
| `live` | Human | Codex: update coverage, nothing else |

Any `sites/<name>/spec.md` with no row in `queue.md` counts as status `spec`: the first agent that sees it adds the row `| <name> | spec | codex |` (use the folder name).
Each agent: process every row whose status is assigned to it, then move the row forward. Never skip a status. Never edit rows that belong to another owner.

## 4. Fixed lists (use exact slugs)
Tones: `premium`, `friendly`, `bold`

Verticals:
`restaurant`, `salon-spa`, `dental-clinic`, `gym`, `real-estate`, `law`, `accounting`, `interiors`, `contractor`, `home-services`, `auto`, `photographer`, `weddings-events`, `hotel-travel`, `boutique-shop`, `coaching-education`, `saas`, `agency`, `nonprofit`, `medical-specialist`

Do not invent new verticals or tones. The builder may propose additions in `system/lessons.md`; the human approves.

## 5. Folder layout and naming
```
sites/<name>/spec.md          reference spec from Codex (<name> = short slug, e.g. calm-studio-01)
sites/<name>/layout-phone.json  measured phone layout: every section, every item's box (px)
sites/<name>/motion.json      measured phone motion + how menu, accordions, tabs, carousels behave
sites/<name>/assets/          images from Codex (exact filenames from the spec)
web/                          Next.js app (production): src/sections, src/tokens, src/content, public/img
sections/<type>/<id>/         primitive catalog entry: meta.md (+ frozen v0 section.html / index.html)
                              <type> = spec section type (faq, hero, cards…); <id> = <type>-<source name>-<nn>, e.g. faq-calm-studio-01-01
sections/index.md             catalog of all primitives: id | type | emphasis | tone fit | source | must-preserve summary
tokens/<token-set>.css        :root CSS variables only (e.g. tokens/sage-serif.css); catalogued in tokens/index.md
themes/<theme>/               composition: recipe.md (token set + ordered primitive ids) + built index.html
demos/<vertical>-<tone>/      theme + vertical content/images (e.g. dental-clinic-premium)
system/gem.md                 Visual Director instructions
system/spec-template.md       spec format
system/lessons.md             what worked / what to avoid (all agents read; builder writes)
queue.md                      work queue
coverage.md                   vertical x tone matrix (builder owns)
urls.txt                      reference URLs for the pipeline (`URL | note`)
tools/pipeline/               record → Codex spec → Codex build → push (`factory.py`)
```
Slugs: lowercase, digits, hyphens only.

## 6. Output contracts
- Spec: must follow `system/spec-template.md` exactly.
- Codex art (`run queue`): first create the site's original token set (§8 step 2), then generate the images in the spec's assets list with exact filenames and sizes. Spec image prompts carry no colors: append the new token set's palette (hexes + roles) and mood to every prompt so all images match the skin. No text, logos, or watermarks inside images. Final message: list of files written.
- Builder (`build queue`):
  - Primitives: extract EVERY spec section `S#` into `sections/`, preserving type, composition, component anatomy, states and navigation (motion: §8 step 5). Every `must preserve` item is mandatory. Use only token variables for color/font/radius/shadow/speed; content via placeholders.
  - Token contract (every primitive and token set uses these names): `--bg --surface --text --muted --accent --accent-2 --border --font-display --font-body --radius-sm --radius-md --radius-lg --space --shadow --ease --dur`. Token sets may add extra variables; list them in `tokens/index.md`. Primitives must give every extra variable a fallback or rely only on documented extras.
  - Build tool: `python3 tools/compose.py <themes/x | demos/x>` renders `recipe.md` → `index.html` (+ webp assets); `--previews` renders every primitive. Shared foundation: `sections/_base/`.
  - Tokens: each new reference gets at least one ORIGINAL token set that keeps the reference's emotion but not its exact colors or fonts.
  - Themes and demos: one route each in `web/` (static export), mobile responsive, respects reduced motion (`MotionConfig reducedMotion="user"` + no looping widgets). A theme may mix primitives from different sources.
  - Every global element `G#` and component state must be implemented, or listed in `system/lessons.md` as skipped with a reason.

## 7. Rules for every agent
- Read `system/lessons.md` before working.
- Do the task without asking questions; if something is missing, make the most reasonable choice and note it in your final message.
- Human-facing output starts with what the human must do next, in numbered steps. No explanations of the work.
- Placeholder business names and copy must be invented and generic.

## 8. Build queue (Codex as builder)
On "build queue", for every `queue.md` row with status `assets`:
1. Phone first: match `sites/<name>/layout-phone.json` at 390x844 (section heights, item boxes, gaps, font sizes). Build each spec section as a React primitive in `web/src/sections/<id>.tsx`, register it in `registry.ts`, add `sections/<type>/<id>/meta.md` + `content.json` and a row in `sections/index.md`.
2. Token set: use the one created in `run queue` (if missing, create an original set in `web/src/tokens/` and list it in `tokens/index.md`).
3. Write `themes/<theme>/recipe.md`, then demo recipes `demos/<vertical>-<tone>/recipe.md` for the verticals you decide fit.
4. Copy images as webp to `web/public/img/<site>/`, add the new recipes to the `content` script in `web/package.json`, run `python3 tools/export_next_content.py <dirs>`.
5. Motion: `sites/<name>/motion.json` is ground truth. Reproduce every movement in it; do not add, drop or restyle any.
   - `movements` is grouped by trigger: `load`, `scroll`, then one group per press or swipe (`menu-open`, `accordion-1`, `carousel-1`…). Match elements by `page_y` + `size` against `layout-phone.json`.
   - Copy `changes`, `duration_ms`, `delay_ms`, `easing`, `stagger_ms` (between `siblings`) and `starts_when_top_at` exactly. `~` marks a fitted value: use it, rounded to the nearest sensible number.
   - `behaviour`: `scroll-linked` = tie to scroll position from `from_scroll_y` to `to_scroll_y` (`useScroll`), never a timed animation; siblings start `stagger_scroll_px` apart; `loops` = keep running at `speed_per_second` (or `duration_ms`).
   - `controls.carousels`: match type, snap, slides visible, gap and how far one swipe moves.
   - Use `motion/react`, honor reduced motion. Only when a site has no `motion.json`: add motion with the installed motion skills (Emil Kowalski's); less is better.
6. Run `npm run build` in `web/` and fix every error until it passes.
7. Set the row to `built`, update `coverage.md`, append to `system/lessons.md`.
Final message: what the human should review, and which empty coverage cells to record next (with the kind of reference site to look for).
