===SPEC START===
# SITE SPEC v3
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
verticals (from fixed list in AGENTS.md, top 3): <vertical> | score 1–5 | why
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
## sections (top→bottom)
S1 | name | purpose | layout | content (placeholder) | bg | mm:ss
## motion language (global)
pace: <slow/medium/snappy>, feel: <springy/smooth/mechanical/organic>, default easing, default duration ms, scroll behavior (smooth/snap/parallax/pinned)
## motion (each animation)
M1 | trigger(load/scroll-in/scroll-progress/hover/click/loop) | target | property from→to | duration ms | easing | delay/stagger ms | repeat | why | mm:ss
## interactions
I1 | element | default → hover → active → focus | cursor | feedback | result
## microdetails
<cursor effects, loaders, page transitions, sticky elements, counters, marquees, magnetic buttons, etc.>
## responsive (mobile)
R1 | section | change (layout, motion removed/simplified, menu behavior)
## assets
ASSETS NEEDED: <n>
A1 | filename | type(photo/illustration/icon/bg/texture) | where(S#) | size px | aspect | mood | description | image prompt
===SPEC END===
