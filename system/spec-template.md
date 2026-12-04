===SPEC START===
# SITE SPEC v4
name: <slug, e.g. calm-studio-01>
source: <url|?>
## intent
emotion: <3–5 feelings the site creates>
personality: <if it were a person, 1 line>
target customer: <who, age/role, what they want, what they fear>
promise: <what the visitor should believe after 5 seconds>
conversion goal: <main action the site pushes>
trust signals: <how it earns trust>
avoid: <what would break this feeling>
## fit (proposal — Opus decides)
tone: <premium | friendly | bold>
verticals (top 3): <vertical> | score 1–5 | why
reusable for: <what must change for other verticals: imagery, copy, colors>
not for: <verticals where this would feel wrong>
## story (emotional flow top→bottom)
S1 → <what visitor feels/learns> … SN → <final push>
## tokens
colors: bg #, surface #, text #, muted #, accent #, accent2 #, border #  (+ role of each)
fonts: display <closest Google Font>, body <closest Google Font>, weights, letter-spacing, case
type-scale(px): h1/h2/h3/body/small
radius(px), spacing-unit(px), max-width(px), grid(columns/gap), density(airy/balanced/dense)
shadows, borders, textures/gradients, image treatment (crop, filters, masks)
## motion language (global)
pace: <slow/medium/snappy>, feel: <springy/smooth/mechanical/organic>, default easing, default duration ms, scroll behavior (smooth/snap/parallax/pinned)
## global interactions (site-wide)
G1 | element (nav, cursor, page transition, scroll progress, back-to-top…) | behavior | timing/easing
## sections (top→bottom) — ONE FULL BLOCK PER SECTION, NONE SKIPPED, NONE MERGED
### S1 <name> | mm:ss
type: <nav | hero | features | services | cards | gallery | FAQ | testimonials | pricing | stats | logos | team | timeline | process | form | CTA | footer | other:…>
purpose: <what this section does for the visitor and the business>
emphasis: <signature/glamour moment | supporting | utility> — <why>
background: <color/gradient/image/video; full-bleed or contained; overlays>
size: <height (vh or px), padding top/bottom px, content max-width>
composition (wireframe in words): <exact arrangement, e.g. "left 40%: eyebrow, h2, body, button; right 60%: 2x2 card grid, 24px gap">
components:
  C1 <component> ×<count> | <width x height px> | anatomy: <every part and where it sits, e.g. "top 50% image, radius 16, inset 8px; bottom-left: title h3 + 2-line text; bottom-right: index '01' display font 48px muted"> | border/shadow/radius | inner padding
  C2 …
states & behavior (per component):
  C1 | default → hover → active/open → focus | exact change per state (property from→to, duration ms, easing, delay) | e.g. accordion: "click header → panel height 0→auto 400ms ease-out; icon + rotates 45°; content fades in 200ms after 100ms; other items close (single-open)"
navigation (if a collection): <static grid | carousel (arrow style + position, dots/progress, drag/swipe, autoplay ms, loop, slides visible desktop/mobile, snap, transition type+ms) | tabs | filters | load more>
section motion: <entrance on scroll (what, from→to, ms, stagger), parallax, pinning, scroll-linked effects, loops>
mobile: <how it reflows, what is hidden, how navigation changes>
must preserve: <2–5 details that make this section recognizable and must be rebuilt exactly>
### S2 …
## microdetails
<cursor effects, loaders, sticky elements, counters, marquees, magnetic buttons, sounds, etc.>
## assets
ASSETS NEEDED: <n>
A1 | filename | type(photo/illustration/icon/bg/texture) | where(S#/C#) | size px | aspect | mood | description | image prompt
===SPEC END===
