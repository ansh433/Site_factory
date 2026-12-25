# SITE FACTORY — shared rules for every agent (Codex, Opus)

This file is the single source of truth. Read it fully before any task. Never ask the human to re-explain the workflow.

## 1. Purpose (never changes)
Build a library of ORIGINAL website themes, re-skinned into demos for 20 business verticals x 3 tones, to sell to small business owners.
Rebuild a reference's phone design closely: layout, typography, colour balance, image style. Never copy its logo, brand name, mascots, copy text, images or code.

## 1b. Architecture: three layers (never mix them)
1. **Primitives** (`sections/`): one reusable section each (FAQ, hero, card carousel…). They preserve structure, component anatomy, states and navigation from the spec; motion is added by the builder (§8). They are styled ONLY through CSS variables (tokens) and hold no hard-coded colors, fonts or copy.
2. **Tokens** (`tokens/`): one skin per reference, taken from `design-phone.json` (§9): same type, neutrals, radius, spacing and shadow; the brand colour is the part that changes per business.
3. **Compositions** (`themes/`, `demos/`): a theme = one token set + an ordered list of primitives (they may come from different references). A demo = a theme + vertical content and images.

Order of importance: 1. typography, 2. colour, 3. assets, 4. layout and spacing, 5. motion. What must change every time: name, logo, brand colour, copy, images.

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
| Codex (builder) | Art + builder: generates spec images (`run queue`), then extracts primitives, builds token sets (§9), composes themes, decides vertical fit, builds demos, keeps coverage, writes lessons (`build queue`, §8) | `sites/<name>/assets/`, `web/`, `sections/`, `tokens/`, `themes/`, `demos/`, `coverage.md`, `system/lessons.md`, `queue.md` |
| Opus | Optional: `compose <vertical> <tone>` and instruction-file upkeep when the human asks | see `CLAUDE.md` |

The director only PROPOSES fit. The builder DECIDES fit and owns `coverage.md`.

## 3. Status flow (`queue.md`)
`spec` → `assets` → `built` → `live`

| Status | Set by | Next owner does |
|---|---|---|
| `spec` | Pipeline (or human) | Codex (`run queue`): create the site's token set (§9), then generate assets in that palette. If spec says `ASSETS NEEDED: 0`, Codex sets `assets` directly. If the spec has no assets section, Codex sets `assets` and notes it; the builder adds art later. |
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
sites/<name>/design-phone.json  measured colours (by visible area), fonts, every text style, buttons (design-desktop.json: same for desktop)
sites/<name>/assets-phone.json  every reference image and video: ref (R01…), section, box, crop, radius
sites/<name>/system-phone.json  measured spacing, cards, badges, fields, buttons, section rhythm (§11)
sites/<name>/motion.json      measured phone motion + how menu, accordions, tabs, carousels behave (a hint, §8 step 5)
sites/<name>/page.txt         slug of the built theme page, for the comparison (§13)
sites/<name>/assets/          images from Codex (exact filenames from the spec)
web/                          Next.js app (production): src/sections, src/tokens, src/content, public/img
sections/<type>/<id>/         primitive catalog entry: meta.md (+ frozen v0 section.html / index.html)
                              <type> = spec section type (faq, hero, cards…); <id> = <type>-<source name>-<nn>, e.g. faq-calm-studio-01-01
sections/index.md             catalog of all primitives: id | type | emphasis | tone fit | source | must-preserve summary
tokens/<token-set>.css        :root CSS variables only (e.g. tokens/sage-serif.css); catalogued in tokens/index.md
tokens/<token-set>.md         design system guide for people and agents (§11)
web/src/components/kit.tsx    building blocks for sections; looks come from web/src/app/kit.css + the token set
web/src/app/system/[set]/     page showing each token set's whole system (/system/<token-set>/)
tools/check_system.py         finds values that bypass the system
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
- Codex art (`run queue`): first create the site's token set (§9), then generate the images in the spec's assets list with exact filenames and sizes (§10). Spec image prompts carry no colors: append the new token set's palette (hexes + roles) and mood to every prompt so all images match the skin. No text, logos, or watermarks inside images. Final message: list of files written.
- Builder (`build queue`):
  - Primitives: extract EVERY spec section `S#` into `sections/`, preserving type, composition, component anatomy, states and navigation (motion: §8 step 5). Every `must preserve` item is mandatory. Use only token variables for color/font/radius/shadow/speed; content via placeholders.
  - Token contract (every primitive and token set uses these names): `--bg --surface --text --muted --accent --accent-2 --border --font-display --font-body --radius-sm --radius-md --radius-lg --space --shadow --ease --dur`. Token sets may add extra variables; list them in `tokens/index.md`. Primitives must give every extra variable a fallback or rely only on documented extras.
  - Build tool: `python3 tools/compose.py <themes/x | demos/x>` renders `recipe.md` → `index.html` (+ webp assets); `--previews` renders every primitive. Shared foundation: `sections/_base/`.
  - Tokens: each new reference gets one token set, built by §9.
  - Themes and demos: one route each in `web/` (static export), mobile responsive, respects reduced motion (`MotionConfig reducedMotion="user"` + no looping widgets). A theme may mix primitives from different sources.
  - Every global element `G#` and component state must be implemented, or listed in `system/lessons.md` as skipped with a reason.

## 7. Rules for every agent
- Read `system/lessons.md` before working.
- Do the task without asking questions; if something is missing, make the most reasonable choice and note it in your final message.
- Human-facing output starts with what the human must do next, in numbered steps. No explanations of the work.
- No browser runs inside the Codex sandbox: do not install or start one. The pipeline takes the screenshots and compares the page afterwards (§13).
- Placeholder business names and copy must be invented and generic. No invented scarcity (countdowns, "3 left"), reviews, awards, customer numbers or partner names; keep the layout and fill it with something true.

## 8. Build queue (Codex as builder)
On "build queue", for every `queue.md` row with status `assets`:
0. Work top to bottom in batches of about five sections. After each batch write the finished section ids and what is left to `sites/<name>/progress.md`. If that file exists, continue from it; never rebuild finished sections. Leave the row at `assets` until all sections are done, then delete the file.
1. Phone first: match `sites/<name>/layout-phone.json` at 390x844 (section heights, item boxes, gaps, font sizes). Build each spec section as a React primitive in `web/src/sections/<id>.tsx`, register it in `registry.ts`, add `sections/<type>/<id>/meta.md` + `content.json` and a row in `sections/index.md`.
2. Token set: use the one created in `run queue` (if missing, create it by §9). Every text must use one of the measured text styles: size, weight, line height, tracking, case.
3. Write `themes/<theme>/recipe.md`: every section entry carries `"ref"`, the block numbers in `layout-phone.json` it rebuilds (`"ref": "9"`, or `"3,4"` when it covers two), including header, top bar and footer. Write the theme's slug to `sites/<name>/page.txt`. Then demo recipes `demos/<vertical>-<tone>/recipe.md` for the verticals you decide fit.
4. Copy images as webp to `web/public/img/<site>/`, add the new recipes to the `content` script in `web/package.json`, run `python3 tools/export_next_content.py <dirs>`.
5. Motion comes last, after type, colour, assets and layout are right. Add it with the installed animation skills (Emil Kowalski's); less is better. Use `motion.json` only as a hint for what moves, what triggers it and roughly how fast. Menus, accordions, tabs and carousels must work as in `controls`. Use `motion/react`, honor reduced motion.
6. Run `python3 tools/check_system.py <section ids>` on every section you wrote and fix all problems. Then run `npm run build` in `web/` and fix every error until it passes.
7. Set the row to `built`, update `coverage.md`, append to `system/lessons.md`.
Final message: what the human should review, and which empty coverage cells to record next (with the kind of reference site to look for).

## 9. Token set from `design-phone.json`
- **Type:** use the reference's font when it is free: Google Fonts through `next/font/google`; Fontshare through its API stylesheet link (never download or commit Fontshare files: this repo is public). `loaded_from` is a clue, not proof: check that the family is listed there. Paid or unknown font: use the closest free match and note it in `tokens/index.md`. Copy sizes, weights, line heights, tracking and case from `text_styles`; with a substitute font keep the same line count, adjusting size by at most 4%.
- **Colour:** keep the measured neutrals and the share each colour has of the page. `colors.vivid` holds the brand colours: put the strongest in `--accent` and replace its hue with a new one of similar lightness and saturation. Other vivid colours that are tints of it become `color-mix()` of `var(--accent)`, so they follow a brand change. Ignore colours that only appear inside small product mockups.
- **Shape:** copy radius, border, shadow, spacing and button styles exactly.
- Text on every surface needs WCAG AA contrast (4.5:1, large text 3:1), also after a brand change.
- **Brand per business:** a recipe may set `"brand": "#RRGGBB"` (the client's own colour). The exporter passes it on and it replaces `--accent` and `--on-accent`. Never hard-code a colour in a section.

## 10. Assets from `assets-phone.json`
- Look at every asset sheet. Replace each reference asset (R01, R02…) with a NEW image of the same kind: same subject type, framing, camera angle, light, background and finish; same aspect ratio; at least 2x its box.
- Never copy, trace, edit or upload a reference crop as an image input: write a fresh prompt. No recognizable people, characters, products or places from the reference.
- **Characters:** give ours a different idea, not a variation: other subject, other material, other eyes, other accessories. Someone who knows the reference must not think of it.
- **Same subject in several images** (before/after, one clip in many styles): make the first image, then use OUR OWN image as the input for the others so person, pose and room stay identical. Build the differences in code where possible (type, shapes, crops, colour washes) instead of more images.
- Transparent background not supported by the image tool: generate on a flat, plain background and remove it with a script; check the edges.
- Skip every company's logo or symbol, including in "works with" lists and inline in text (business names are set in type), flags, payment marks and app icons. Draw icons as SVG in the measured size and stroke.
- Generate at most 20 images per site, largest and highest on the page first. Assets showing the same subject may share one image with a different crop. A video becomes a still image. `example_from_set_of: 27` means a wall of 27 similar items: make the 4 examples and repeat them.
- Keep one look across the whole set: write one style line (light, lens, grade, materials) and put it in every prompt.

## 11. Design system (one per token set)
Build it from `system-phone.json` + `design-phone.json` while creating the token set, before any section:
1. **Variables** in `web/src/tokens/<set>.css`. Fill the text styles `--t-<display|h2|h3|lead|body|small|label|button>-<size|weight|line|track|case|font>` (phone values first, desktop in a `min-width: 900px` query), spacing (`--section-y --gutter --gutter-wide --container --gap --heading-gap --heading-below --heading-align`) and the kit parts (`--btn-* --btn2-* --card-* --badge-* --field-* --dark-*`). `web/src/app/kit.css` lists them all. Use the most-used measured pattern as the standard one.
2. **Guide** in `tokens/<set>.md`, at most one page: the idea in one line; where the brand colour may appear and where not; which text style does which job; section rhythm (order of tones, vertical spacing); card, badge and icon rules; signature pieces (e.g. a button with an arrow box) with the component that draws each; three things that would break the look.
3. **Check** the variables against `text_styles`, `buttons` and `cards` once more before building sections.

Every section is composed from `kit.tsx` (`Section Heading Grid Card Button Badge Field`), the text styles `t-*`, token colours and the signature pieces. Tailwind is for layout only (grid, flex, gap, width, position). If a reference section needs something the kit lacks, add a variable to `kit.css` (with a fallback) or a named signature component; never a one-off value in the section. Text inside product mockups is the only exception: mark the file's mockup part as its own component in `web/src/components/mockups/`.

## 12. Add a section ("add section to <recipe>: <what>")
1. Read `tokens/<set>.md`, `/system/<set>/` and two neighbouring sections of the page. If the token set has no guide, write it first (§11) from its CSS and existing sections.
2. Reuse a fitting section from `sections/index.md` if there is one. Otherwise build `web/src/sections/<type>-<source>-<nn>.tsx` from the kit; content comes in through props.
3. Place it where the page's story needs it. Do not repeat the tone of both neighbours, use the brand colour no more than they do, and match their heading alignment and density.
4. Register it, add `meta.md`, `content.json`, the index row and the recipe entry, then export the content.
5. Run `tools/check_system.py <id>` and `npm run build`. The new section must look like the same designer made it.
Final message: the page to open and what was added.

## 13. Fix differences ("fix differences for <site>")
The pipeline measured the built page at 390px and drew side-by-side pictures (reference left, ours right).
1. Read the report, then look at every picture. Write down what differs before editing.
2. Fix in this order: text styles and font, colours and their share, image size, crop and position, section heights and gaps, details. Fix causes in the token set or kit first, single sections last.
3. Leave alone what is meant to differ: words, business name, brand colour, characters, people, scarcity content. Do not add filler to reach a height.
4. Run `tools/check_system.py` on the sections you touched and `npm run build` until both pass.
Final message: what was fixed and what still differs, with the reason.
