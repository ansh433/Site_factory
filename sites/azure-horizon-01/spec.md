=== HUMAN ACTIONS ===
1. In GitHub repo site_factory, create file sites/azure-horizon-01/spec.md and paste everything from =SPEC START= to =SPEC END=. Commit.
2. In queue.md add the line: | azure-horizon-01 | spec | codex | — commit.
3. Open Codex on the repo and say: run queue
=SPEC START=
SITE SPEC v3
name: azure-horizon-01
source: https://primero.com
intent
emotion: optimistic authority, institutional clarity, modern calm, grounded confidence, quiet ambition
personality: A composed executive strategist in a tailored coat standing on a sunlit ridge—no hype, crisp proof, understated warmth.
target customer: C-suite operators, VPs, and technical buyers (32–58) at mid-to-large organizations who want fast, measurable operational outcomes without losing control of their systems or security; they fear vaporware, lock-in, and unverified vendors.
promise: We bring proven operational execution directly into your existing environment with measurable, auditable results in weeks.
conversion goal: Book a discovery/sales conversation via the primary contact CTA button.
trust signals: Continuous client logo marquee in hero, live-animated product UI proofs inside realistic window frames, quantified before/after case study card, dark institutional proof monolith (backers, enterprise logos, team pedigree, expandable compliance/security controls), and third-party press cards.
avoid: Neon cyberpunk gradients, aggressive sales popups, cartoonish 3D blobs, dense Wall-of-Text copy, flashy bounce animations, or dark-mode-only brooding palettes.
fit (proposal — Opus decides)
tone: premium
verticals (top 3):
saas | 5 | Live animated UI mockups over calm editorial backdrops, KPI proof cards, and security/backing trust blocks map natively to B2B software platforms.
agency | 4 | The 3-step delivery stack (colored/dark/light cards), vertical directory list, and single deep ROI case study sell high-ticket consultative delivery cleanly.
accounting | 4 | Institutional restraint, crisp data typography, compliance accordion, and sunlit horizon imagery elevate financial/advisory credibility without feeling sterile.
reusable for: Swap the 4 macOS UI mockups for vertical-specific interactive artifacts (dashboards, calculators, deliverables, or client portals), replace pastoral hillside artwork with domain-appropriate calm architectural or sunlit landscape plates, adapt the 7-item industry list to core service lines, and swap dark-card backers for certifications/associations.
not for: restaurant, salon-spa, weddings-events, boutique-shop, gym
story (emotional flow top→bottom)
S1 → Instant calm authority and scale: open blue sky optimism paired with enterprise logo proof establishes credibility within 3 seconds.
S2 → Philosophical alignment: the scrolling landscape dissolves into a crisp manifesto, shifting the visitor from "another vendor" to "embedded partner."
S3 → Tangibility: four interactive product windows prove the system is real, live, and cohesive rather than abstract slides.
S4 → Process clarity: three stark contrast-stepped cards reduce perceived implementation risk into a simple, predictable 01→02→03 engagement.
S5 → Relevance check: scannable industry directory lets any vertical buyer confirm "they work in my sector."
S6 → Hard ROI proof: a grounded real-world location photo paired with an animated shift-to-savings card delivers concrete, verifiable economics.
S7 → Institutional de-risking: a heavy dark-navy monolith stacks capital backing, peer logos, team pedigree, and security controls to satisfy procurement and IT.
S8 → External validation: horizontal press cards reinforce momentum from independent publications.
S9 → Low-friction conversion: returning to the open azure sky and clouds brings emotional closure and a final, clear call to start a conversation.
tokens
colors:
bg: #F7F7F5 (primary page canvas with subtle warm paper grain)
surface: #FFFFFF (floating cards, primary CTA pill, UI window frames, press cards, case-study shell)
text: #0B111E (primary ink on light surfaces; #FFFFFF on azure/dark surfaces)
muted: #636973 (secondary body, eyebrows, metadata on light; #8E99AB on dark navy; rgba(255,255,255,0.82) on azure)
accent: #006EE6 (signature cerulean sky blue — hero sky, manifesto backdrop, step-01 card, footer canvas, chart stroke, active highlight text, badge text)
accent2: #070E1A (deep obsidian navy — step-02 card, credibility monolith card, primary CTA icon box fill)
border: #E5E7EB (1px card/button hairlines on light; rgba(255,255,255,0.14) internal dividers on dark; #EAF3FF soft sky pill tint)
fonts:
display: Inter (weights 400, 500, 600; letter-spacing -0.03em; sentence case)
body: Inter (weights 400, 500, 600; letter-spacing -0.005em; sentence case; uppercase +0.06em for footer legal links only)
type-scale(px):
h1: ~36px mobile / ~64px desktop (line-height 1.08, weight 400–500)
h2: ~28px mobile / ~44px desktop (line-height 1.16, weight 400–500)
h3: ~20px mobile / ~24px desktop (line-height 1.25, weight 500)
body: ~15px mobile / ~16px desktop (line-height 1.5, weight 400)
small: ~12px–13px (line-height 1.4, weight 400–500)
radius(px): ~12px (buttons, scenic frames, nested thumbnails), ~16px (inner UI windows, prompt cards), ~24px (large process cards, case-study card, dark credibility monolith, press cards), 9999px (small metric badges, submit circle)
spacing-unit(px): 8px (mobile horizontal gutter ~20px, section vertical padding ~64px mobile / ~112px desktop)
max-width(px): ~1200px (recorded on ~390px mobile viewport)
grid(columns/gap): 1 column / ~16px–20px gap on mobile; ~12 columns / ~24px gap on desktop
density: balanced
shadows:
card-subtle: 0 2px 12px rgba(7, 14, 26, 0.04)
window-float: 0 20px 48px rgba(7, 14, 26, 0.18)
borders: 1px solid #E5E7EB on light cards and outline buttons; 1px solid rgba(255,255,255,0.12) horizontal rules inside dark card and footer bottom bar
textures/gradients:
light-canvas-grain: subtle monochrome organic paper noise overlay (~3–4% opacity) tiled over #F7F7F5
dark-dot-matrix: fine 1px white dots at ~6% opacity on ~16px grid across #070E1A monolith and #006EE6 footer
sky-gradient: vertical linear-gradient(180deg, #0066DB 0%, #0A7BF0 65%, #2A93F7 100%) seamlessly blending into top edge of painterly hillside illustrations
image treatment: painterly textured brushstroke landscape plates (vivid cerulean sky + golden-green sunlit terraced hills + distant peaks); full-bleed horizon crop in S1; rounded 12px portrait/square backdrop frames behind floating crisp white UI windows in S3; crisp unstyled documentary color photo thumbnail (~16:10, 12px radius) in S6; monochrome pure-white SVG client/investor marks at ~0.85 opacity
sections (top→bottom)
S1 | Hero & Overlay Header | Establish instant calm authority, core value promise, primary CTA, and social proof | Sticky/overlay top bar (left emblem+wordmark, right Menu trigger / ~desktop nav links); centered vertical stack (H1, 3-line subhead, horizontal primary CTA + secondary anchor link); bottom third full-bleed rolling hills artwork with centered caption + infinite horizontal white logo marquee | [Brand Mark], [Menu], [3-line Hero Headline], [2–3 line Value Proposition], [Primary CTA Button ↗], [Secondary Anchor Link ↓], [Client Count Caption], [6+ Monochrome Partner Logos] | #006EE6 sky gradient blending into painterly green-gold hill plate | 00:00
S2 | Scenic Scroll Transition & Manifesto | Emotionally transition from hero landscape into an embedded-partner thesis | Full-bleed viewport-height pinned/scrubbed azure canvas; hillside artwork glides out below while centered 2-paragraph manifesto text reveals line-by-line above a transient pulsing halftone dot-matrix wave and bottom-center vertical hairline cue | [2-paragraph Manifesto with 600-weight emphasized key phrases and 400-weight supporting phrases] | #006EE6 solid azure transitioning from S1 hillside plate | 00:08
S3 | Platform Capabilities (4 Showcase Modules) | Make abstract capabilities tangible through four live-animated interface vignettes | Left-aligned intro H2 (3 lines) + 2-line lead copy; vertical stack (mobile) / ~2x2 grid or sticky split (desktop) of 4 cards; each card has a rounded scenic landscape backdrop hosting a floating white macOS window or prompt card with live looping UI animation, followed below by eyebrow, H3, 2-line body, and arrow link | [3-line Section Statement], [2-line Platform Lead]; 4× ([Scenic Plate + Animated UI Window], [Category Eyebrow], [Module Headline], [2-line Description], [Detail Link →]) | #F7F7F5 subtle grain canvas; #FFFFFF floating UI windows over azure/hill plates | 00:12
S4 | Delivery Process (3 Contrast Cards) | Reduce perceived deployment risk by framing engagement into 3 clear phases | Left-aligned 3-line H2; vertical stack (mobile) / ~3-column equal-height row (desktop) of 3 large 24px-radius cards stepping through color hierarchy: Card 01 vibrant azure, Card 02 deep obsidian navy, Card 03 pure white; each has top-left thin geometric line icon, top-right 01./02./03. index, generous middle whitespace, and bottom-aligned H3 + 3-line description | [3-line Process Headline]; 3× ([Wireframe Icon], [01./02./03.], [Phase Title], [2–3 line Phase Summary]) | #F7F7F5 canvas; cards #006EE6, #070E1A, #FFFFFF | 00:22
S5 | Industries Directory | Confirm broad operational relevance across verticals with crisp typographic scannability | Left-aligned small muted intro line over a tight vertical list of 7 large (~26px) dark ink links with inline ↗ arrow icons (mobile) / ~multi-column or hover-preview typographic list (desktop) | [1-line Industry Intro], 7× [Sector Name ↗] | #F7F7F5 subtle grain canvas | 00:24
S6 | Featured Case Study Card | Deliver undeniable real-world ROI with an animated operational-to-financial proof widget | Left-aligned small section label above one full-width white 24px-radius card; upper half holds a nested #F4F5F7 rounded stage with a top location photo+label header strip and an auto-cycling lower panel (State A: 3 time-slot operational rows with blue count pills → State B: large bold percentage reduction KPI + 2 sub-metrics); lower half holds bold outcome H3, 3-line methodology caption, and outlined arrow pill button | [Case Study Label], [Location Photo + Site/Day Metadata], [3 Time-Slot Rows + Pills / Large KPI Delta + 2 Sub-Metrics], [3-line Outcome Headline], [3-line Measurement Note], [View Case Study →] | #F7F7F5 canvas; #FFFFFF outer card; #F4F5F7 inner preview stage | 00:25
S7 | Institutional Credibility Monolith | Satisfy executive, financial, and IT security scrutiny inside one grounded dark showcase | Inset full-width 24px-radius dark obsidian-navy card with faint dot-grid texture; top header block (4-line milestone headline with high-contrast white focal figure + muted supporting words + white primary CTA button); followed by 4 hairline-divided blocks (mobile stack / ~2x2 desktop grid), each with crisp thin white icon, title, and proof content (investor wordmark grid, enterprise logo grid, pedigree copy, security copy + expandable chevron control) | [Milestone Headline], [Primary CTA ↗]; 4× ([Line Icon], [Proof Heading], [Logo Grid or 2–3 line Copy], [Optional Expandable Security Link ⌄]) | #070E1A with subtle white dot-grid texture over #F7F7F5 page canvas | 00:31
S8 | Press & News Carousel | Add third-party editorial validation without bloating vertical page height | Split header row (left H2, right inline link); horizontal scroll-snap track of tall #FFFFFF 20px-radius cards (~80% viewport width on mobile so next card peeks from right; ~3-col row on desktop); each card shows a centered publication emblem/wordmark in upper half, 3-line headline below, and bottom-right ↗ arrow | [Press Heading], [See All Link]; 3+× ([Publication Mark], [3-line Article Headline], [↗]) | #F7F7F5 canvas; #FFFFFF cards | 00:33
S9 | Closing Sky CTA & Footer | Bring full-circle visual optimism and provide clean navigation plus final conversion push | Rounded bottom edge of S8 clears into full-bleed #006EE6 azure canvas crowned by painterly white cloud puffs at top-left; left-aligned 2-line white H2 + white primary CTA button; 2-column (mobile) / ~4-column (desktop) white sitemap grid with muted column labels; hairline-divided bottom bar with monochrome emblem+wordmark, copyright year placeholder, subtle utility code, and uppercase legal links | [2-line Closing Prompt], [Primary CTA ↗], 4× ([Group Label], [3–7 Nav Links]), [Brand Mark + Copyright + Utility Code + Privacy/Terms] | #006EE6 with painterly top cloud border and subtle dot-grid texture | 00:35
motion language (global)
pace: medium
feel: smooth
default easing: cubic-bezier(0.22, 1, 0.36, 1) (editorial ease-out deceleration, zero overshoot)
default duration ms: 550ms
scroll behavior: smooth vertical scroll with a scroll-scrubbed scenic parallax/transition zone between S1 and S2; horizontal scroll-snap on S8 mobile carousel
motion (each animation)
M1 | loop | S1 client logo marquee track | translateX(0% → -50%) continuous linear strip | ~24000ms | linear | 0ms | infinite | Signals institutional breadth calmly without demanding vertical space | 00:00
M2 | scroll-progress | S1→S2 painterly hillside & clouds canvas | translateY(0% → -35%) + scene cross-pan/scrub across rolling hill frames as clouds drift horizontally | scrubbed 1:1 to scroll (~1.5 viewport heights) | linear (scroll-linked) | 0ms | once per scroll | Creates a cinematic spatial bridge from grounded landscape into the blue manifesto canvas | 00:08
M3 | scroll-in | S2 manifesto typography lines | opacity(0 → 1), filter(blur(8px) → blur(0px)), translateY(14px → 0px) | ~650ms | cubic-bezier(0.22, 1, 0.36, 1) | ~90ms per line stagger | once | Draws editorial focus to each clause of the core thesis | 00:10
M4 | scroll-in | S2 azure background halftone dot-matrix wave | radial dot-size/opacity wave (0 → 0.55 → 0) sweeping across uniform dot grid behind text | ~1100ms | cubic-bezier(0.4, 0, 0.2, 1) | ~200ms after text reveal | once (or on re-enter) | Adds subtle computational/data texture to the pure sky canvas before resolving to calm minimalism | 00:11
M5 | scroll-progress | Sticky header bar (smart reveal) | translateY(-100% → 0%) on upward scroll; hides on downward scroll; background color adapts to underlying section (#006EE6 over blue, #F7F7F5 over light/dark) | ~240ms | cubic-bezier(0.22, 1, 0.36, 1) | 0ms | every scroll direction flip | Keeps navigation and brand accessible without intruding on full-bleed visuals | 00:13
M6 | scroll-in / loop | S3 Card 2 Business Intelligence UI mockup | Phase 1: primary KPI counter ticks up (e.g. 15.2 → 16.2) over ~800ms; Phase 2: KPI figures smoothly scale down (~40px → ~18px) and translate up-left into a 3-column header strip via layout/FLIP transition (~550ms); Phase 3: SVG trend line strokes left-to-right (stroke-dashoffset 100% → 0%) with shaded area fill fading in (~700ms) | ~3200ms full sequence + ~1800ms hold | cubic-bezier(0.22, 1, 0.36, 1) | ~300ms between phases | infinite loop while in viewport | Visually demonstrates turning raw live numbers into forward projections without walls of text | 00:17
M7 | scroll-in / loop | S3 Card 3 Agent prompt typing card | Words append sequentially into white input card; newly arrived 1–2 words render in #006EE6 blue then cross-fade color to #0B111E ink (~350ms per word) | ~2400ms per prompt sentence | ease-out | ~140ms per word | infinite loop while in viewport | Shows natural-language workflow creation feeling responsive and alive | 00:19
M8 | loop | S6 Case Study nested preview widget | Cross-fade + slight vertical shift (opacity 1→0, translateY 0→-6px out; opacity 0→1, translateY 8px→0 in) between State A (3 shift rows) and State B (large KPI delta); State B sub-metrics stagger in 180ms after headline KPI | ~450ms transition, ~3500ms hold per state | cubic-bezier(0.22, 1, 0.36, 1) | ~180ms stagger for sub-metrics | infinite loop while in viewport | Connects granular daily operational scheduling directly to executive cost reduction | 00:27
M9 | scroll-in | S4 process cards & S7 dark monolith blocks | ~opacity(0 → 1), translateY(20px → 0px) (subtle entrance, minimal movement observed on fast scroll) | ~500ms | cubic-bezier(0.22, 1, 0.36, 1) | ~80ms card stagger | once | Maintains architectural steadiness while rewarding scroll progress | 00:22
M10 | click | S7 Security & trust expandable disclosure | Chevron rotates 0deg → 180deg; accordion height expands 0 → auto with opacity 0 → 1 | ~280ms | cubic-bezier(0.22, 1, 0.36, 1) | 0ms | toggle | Lets technical/IT buyers inspect compliance controls without cluttering executive scan | 00:33
interactions
I1 | Primary CTA button (white pill-rect + dark #070E1A square ↗ icon box) | default: bg #FFFFFF, text #0B111E, inner square #070E1A with white ↗ → hover: ~bg #F3F4F6, inner ↗ translates (+2px, -2px) or swaps via clip-path slide → active: scale(0.98) → focus: 2px solid #FFFFFF / #006EE6 offset 2px | pointer | crisp arrow nudge + subtle surface shift (~180ms) | Navigates to contact/demo form
I2 | Secondary hero anchor link ([How it works ↓]) | default: white text + ↓ arrow → hover: ~opacity 0.85, arrow translatesY(+3px) → active: opacity 0.7 → focus: 2px solid rgba(255,255,255,0.8) underline/ring | pointer | subtle downward arrow nudge (~180ms) | Smooth-scrolls down to S2/S3 platform section
I3 | Inline section links ([See more →], S5 industry rows ↗, S8 press cards ↗) | default: dark ink #0B111E + arrow → hover: ~text #006EE6 (or opacity 0.7), arrow nudges +3px along axis (→ right / ↗ up-right) → active: opacity 0.6 → focus: 2px solid #006EE6 ring | pointer | directional micro-translation on arrow icon (~180ms) | Navigates to detail/vertical/article page
I4 | Outlined secondary button (S6 [View case study →]) | default: transparent/white bg, 1px solid #D1D5DB border, dark text → hover: ~border-color #0B111E, bg #F7F7F5, arrow nudges +3px right → active: scale(0.98) → focus: 2px solid #006EE6 ring | pointer | border darkens + arrow glides right | Opens full case study page
I5 | S7 Compliance accordion trigger ([Compliance details ⌄]) | default: white medium text + downward chevron → hover: ~opacity 0.8 → active: opacity 0.7 → focus: 2px solid #FFFFFF ring | pointer | chevron flips 180deg and control list expands smoothly | Reveals security certifications/controls list inline
I6 | Mobile header Menu trigger | default: 15px medium text (white on blue / dark on light) → hover/tap: ~opacity 0.7 → focus: 2px contrast ring | pointer | opens full-screen or slide-down navigation drawer (?) | Exposes primary site navigation and CTA
microdetails
Smart-contrast sticky header: Appears only on upward scroll gestures (observed at 00:13 in azure #006EE6 with white ink, and at 00:34 in light #F7F7F5 with dark ink), staying completely hidden during downward reading to maximize vertical canvas immersion.
macOS window chrome framing: Product mockups in S3 sit inside authentic rounded-white desktop windows with muted red/yellow/green traffic-light dots (#FF5F56, #FFBD2E, #27C93F) and subtle centered micro-titles, floating over luminous painted landscapes to blend enterprise software precision with organic calm.
Embedded arrow-box button signature: Every primary CTA across Hero, Dark Monolith, and Footer repeats the exact same tactile component—a white rounded rectangle housing a flush dark #070E1A square badge with a crisp white ↗ arrow—creating instant conversion recognition.
Bottom-bar utility easter egg: Footer bottom legal strip includes a faint translucent 404 (or playful utility link) alongside standard copyright and uppercase legal links, hinting at engineering craft.
Paper grain + dot-grid contrast: Subtle warm paper noise softens light #F7F7F5 sections so white cards pop gently, while micro dot-grids give the #070E1A dark card and #006EE6 footer a subtle technical blueprint feel.
Scroll-progress vertical tick: A thin vertical white hairline appears center

## assets
<!-- Added by Opus: Gemini's output had no assets section. Palette follows the ORIGINAL token set "dawn-ridge" (not the reference's blue). -->
ASSETS NEEDED: 6
A1 | hero-hills.png | bg | S1, S2 | 2400x1400 | 12:7 | calm, optimistic | painterly rolling hills under a dawn sky, wide horizon, used full-bleed under hero text | Painterly digital landscape of soft rolling hills at dawn, gentle layered ridgelines receding into haze, sky graded from deep indigo #23305E at top to warm peach #F2B38B near the horizon, hills in sage #7E9F78 and muted olive with warm gold #E9B872 rim light, visible soft brush texture, lots of calm empty sky in the upper 55% for text, no people, no buildings, no text, no logos, no watermark
A2 | cloud-border.png | texture | S9 top edge | 2400x600 | 4:1 | soft, closing calm | painterly cloud puffs along the top edge, transparent background | Painterly soft white-cream #FBF6EE cloud puffs clustered along the top edge and fading downward, gentle brush texture, transparent PNG background, no text, no logos, no watermark
A3 | plate-1.png | bg | S3 C1 | 1200x900 | 4:3 | serene | scenic backdrop behind a floating UI window | Painterly close view of sage #7E9F78 grassy slope with warm gold #E9B872 morning light and peach #F2B38B sky band, soft brush texture, calm empty center for an overlaid card, no text, no logos, no watermark
A4 | plate-2.png | bg | S3 C2 | 1200x900 | 4:3 | expansive | scenic backdrop behind a floating UI window | Painterly distant ridgeline at dawn under deep indigo #23305E to peach #F2B38B sky, a few soft clouds, calm empty center for an overlaid card, no text, no logos, no watermark
A5 | plate-3.png | bg | S3 C3 + C4 | 1200x900 | 4:3 | quiet focus | scenic backdrop behind a floating prompt card | Painterly lone tree on a gentle sage #7E9F78 hill, warm gold #E9B872 light, wide peach-to-cream sky, calm empty center for an overlaid card, no text, no logos, no watermark
A6 | case-site.jpg | photo | S6 C1 header strip | 1200x500 | 12:5 | grounded, real | generic operational site exterior for the case-study card | Photorealistic exterior of a modern low-rise operations building with large windows at early morning, soft golden light, clean forecourt, neutral tones with warm gold #E9B872 highlights, no signage, no readable text, no logos, no people, no watermark
