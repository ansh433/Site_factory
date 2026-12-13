===SPEC START===
# SITE SPEC v5
name: architectural-surfaces-ceragres
source: https://ceragres.ca
## intent
emotion: refined architectural precision, timeless elegance, curated materiality, quiet confidence
personality: an elite architectural curator and surface craftsman who values proportion, tactile quality, and lasting substance
target customer: architects, interior designers, general contractors, and discerning residential homeowners looking for premium tile, stone, and architectural surfaces without retail noise
promise: world-class surface materials and bespoke fabrication engineered to elevate architectural spaces for decades
conversion goal: drive architectural project inquiries and showroom/consultation requests
trust signals: founded in 1990 legacy statement, prominent commercial portfolio showcases, structured professional trade program ("Programme Pro"), material specification details
avoid: busy e-commerce badge clutter, promotional discounts, loud primary colors, cartoonish iconography
## fit (proposal — builder decides)
tone: premium
verticals (top 3): interiors | 5 | perfect showcase for tile, natural stone, sanitary ware, and architectural fixtures
contractor | 4 | highlights commercial infrastructure, large-scale facades, and specialized technical installation
real-estate | 4 | ideal for high-end luxury developments and multi-unit architectural presentation
reusable for: high-end lighting studio, custom millwork atelier, luxury landscaping and stonework, bespoke kitchen design
not for: discount retail, fast-casual restaurants, informal community services
## story (emotional flow top→bottom)
S1 → immerse the visitor in scale and tactile craftsmanship with full-bleed architectural imagery and heroic typography
S2 → validate pedigree and execution capabilities through monumental residential and commercial completed projects
S3 → provide structured discovery into the six core material pillars and specialized architectural solutions
S4 → offer frictionless entry into direct consulting, technical inquiry, trade newsletters, and institutional contacts
## tokens (from MEASURED STYLES when given; "~" only for values not in it)
colors:
  bg: #FAFAFA (primary light background canvas)
  surface: #FFFFFF (card surfaces and input fields)
  text: #000000 (dominant high-contrast typography)
  muted: #212121 (secondary button background, dark accents)
  accent: rgba(0, 0, 0, 0.6) (metadata text, secondary editorial copy)
  accent2: #EDEDED (light dividers and subtle borders)
  border: rgba(0, 0, 0, 0.1) (fine structural dividers, grid rules, and component outlines)
fonts:
  display: "Ceragres_PP Neue Montreal Medium_V2", Helvetica, sans-serif (closest Google Font: Plus Jakarta Sans / Inter), weight 500, letter-spacing -7.66px (h1) / -1.04px (h2), uppercase
  mono: "PP Neue Mono", Arial, sans-serif (closest Google Font: Space Mono), weight 400, letter-spacing 0.18px, uppercase
  body: "PP Neue Book", Helvetica, sans-serif (closest Google Font: Inter), weight 400 / 700, letter-spacing 0.18px, sentence case
type-scale(px):
  h1: 191px (mobile: ~54px), weight 500, line-height 178px
  h2: 52px (mobile: ~32px), weight 500, line-height 51px
  h3: 32px (mobile: ~22px), weight 500, line-height 31px
  body: 18px (mobile: ~15px), weight 700 / 400, line-height 24px
  small: 12px (mobile: ~11px), weight 400, line-height 24px
radius(px):
  none (0px) on standard cards, buttons, and layout containers
  pills/circular: 50px / 100% on radio toggles and accessibility badge
spacing-unit(px): 16px (multiples: 16, 24, 32, 48, 64, 80, 120)
max-width(px): 1694px (outer container), 660px (content blocks)
grid(columns/gap): 12 columns desktop / 24px gap; 2 columns mobile / 16px gap
density: balanced
shadows: none (flat editorial aesthetic with crisp 1px borders)
borders: 1px solid rgba(0, 0, 0, 0.1), 1px solid rgb(0, 0, 0), 1px solid rgb(250, 250, 250)
textures/gradients: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)) dark overlays on hero photo
image treatment: sharp architectural rectangular crops, full-bleed backgrounds, zero border radius
## global elements (site-wide)
G1 | Top Navigation Header | Overlay transparent on hero with white typography and fine-line borders; shifts to solid #FFFFFF sticky bar on scroll; contains left stacked wordmark, centered primary links, and right utility icons (search, favorites, shopping bag). On mobile: stacked logo left, centered hamburger menu, utility icons right.
G2 | Cookie Consent Dialog | Floating centered modal dialog with white surface, black typography, outlined secondary action button, and solid primary action button.
G3 | Accessibility Widget Button | Persistent black circular icon pinned to the bottom-left viewport corner (radius 100%, 40x40px).
## sections (top→bottom)
### S1 Hero & Manifesto
type: hero
purpose: establish an imposing sense of material prestige and articulate the brand's architectural philosophy and longevity
emphasis: signature/glamour moment — towering scale typography overlaid directly on textured architectural space
background: full-bleed photographic image of a warm terracotta-tiled architectural bathroom with soaking tub, dark vignette overlay
size: height 100vh (min-height 750px), padding 120px 48px 64px 48px, max-width 1694px
composition (wireframe in words):
  - top: overlay header sits flush across the top edge
  - center upper: floating outlined capsule badge (collection teaser) centered above the main title
  - center: massive uppercase display headline ("CONCRÉTISER / VOS IDÉES") spanning 2 lines across the viewport
  - bottom-left (max-width 560px): 4-line editorial manifesto paragraph in white regular sans, followed by an outlined rectangular action button with embedded right arrow
components:
  C1 Collection Teaser Badge | ~260px × 64px | anatomy: 1px white outlined rectangular box, left square swatch thumbnail (36×36px terracotta surface), center mono label uppercase, right thin linear arrow (->) | border 1px solid #FFFFFF, radius 0px | padding 8px 16px | content: highlighted material collection label and thumbnail
  C2 Hero Headline | full width | anatomy: 2-line stacked display typography, uppercase, white text, tight letter tracking (-7.6px) | no border/radius | padding 0 | content: high-impact French architectural hook
  C3 Brand Manifesto Block | 560px × auto | anatomy: top editorial paragraph (18px text, white, high contrast), bottom 24px margin, outlined CTA button (text + right arrow in split cell) | button border 1px solid #FFFFFF, radius 0px | button padding 12px 20px | content: company origin date, architectural mission, and link to about page
states (per component):
  C1 | default: translucent dark background with white border | hover: background brightens slightly, arrow shifts 4px right
  C3 CTA Button | default: transparent with 1px white border | hover: invert to white background with black text
navigation: static hero
mobile:
  - headline scales down to ~54px with tighter line breaks
  - teaser badge shrinks horizontally and stacks above headline
  - manifesto text block aligns left below headline with compact font size (15px)
  - CTA button takes full width or compact inline width
must preserve:
  - giant screen-filling uppercase display typography
  - collection teaser badge with embedded color material swatch
  - bottom-left architectural statement block with outlined arrow button
### S2 Featured Projects Grid
type: gallery
purpose: demonstrate high-profile execution across residential, municipal, and commercial scale developments
emphasis: signature moment — clean, editorial architectural portfolio with detailed metadata rules
background: #FAFAFA
size: padding 80px 48px, max-width 1694px
composition (wireframe in words):
  - top bar: centered uppercase H2 section title ("NOS PROJETS"), with far-right inline text link + outlined arrow ("Voir tout ->")
  - main grid: 2 columns × 2 rows (4 large project cards), gap 40px horizontal, 48px vertical
components:
  C1 Project Card ×4 | ~780px × 580px | anatomy: top 85% full rectangular image (aspect 16:10, radius 0); middle 3-column metadata bar (mono font, small uppercase): left category, center completion year, right location; bottom row: uppercase H3 project name left-aligned, right-aligned outlined square button (44×44px) housing a thin right arrow | border: none on card, 1px solid #000000 on arrow button | inner padding: 0 on image, 12px top on metadata, 8px top on title | content: residential kitchen with glazed terracotta, Olympic aquatic facility, institutional yellow transport depot, luxury commercial mall interior
states (per component):
  C1 Card Image | default: sharp color | hover: subtle brightness shift, image scales 1.02x within container
  C1 Arrow Button | default: white background, black border | hover: black background, white arrow
navigation: static 2x2 grid on desktop; header link navigates to full projects index
mobile:
  - 1 column stacked layout (4 cards in vertical sequence)
  - "Voir tout" link moves from top header to bottom of section as a full-width outlined button ("Voir tous les projets ->")
  - metadata bar wraps cleanly with category left, year center, city right
must preserve:
  - 3-part mono metadata line (category, year, city) directly under each image
  - square outlined arrow button paired alongside the project title
  - stark contrast between clean white/off-white background and vibrant architectural photography
### S3 Material Categories / Services ("Notre Offre")
type: services
purpose: guide architects, designers, and consumers into the 6 fundamental material product lines
emphasis: supporting — systematic index of surface types and specialized capabilities
background: #FAFAFA
size: padding 60px 48px 100px 48px, max-width 1694px
composition (wireframe in words):
  - top: centered H2 section header ("NOTRE OFFRE") with generous vertical breathing room
  - grid: 3 columns × 2 rows (6 cards), 32px horizontal gap, 48px vertical gap
components:
  C1 Category Item ×6 | ~500px × 520px | anatomy: top square image (aspect 1:1, full width, 0px radius); bottom 16px margin, centered uppercase title in mono font (14px, tracking 0.18px) | border: none | inner padding: 0 | content:
    1. CARREAUX (checkerboard & grid ceramic tiles)
    2. COMPTOIRS (marble and quartz slabs on cabinetry)
    3. FINE PLOMBERIE (matte black minimalist basin and vanity)
    4. PRODUITS D'INSTALLATION (grout, tile leveling clips, mortar packaging)
    5. FAÇADE (commercial building exterior cladding panels)
    6. PISCINE (commercial aquatic pool basin tiling)
states (per component):
  C1 Category Item | default: image still, text black | hover: image slightly brightens, text underlines or darkens
navigation: static 3-column grid desktop; 2-column grid mobile
mobile:
  - reflows to a 2-column grid (3 rows)
  - square aspect ratio is strictly maintained
  - typography remains centered mono below each square
must preserve:
  - perfect 1:1 square image aspect ratio
  - uppercase mono typography centered directly beneath each tile
  - equal balance between residential finishes and commercial/technical installation materials
### S4 Quick Navigation Links Strip
type: nav
purpose: provide instant access to high-intent auxiliary pages (showrooms, stone workshop, trade program)
emphasis: utility — sleek horizontal dividing rule
background: #FAFAFA
size: height auto, padding 24px 48px, max-width 1694px
composition (wireframe in words):
  - enclosed between two full-width 1px solid rgba(0, 0, 0, 0.1) horizontal divider lines
  - horizontal single row of 5 uppercase mono links distributed evenly across the width
components:
  C1 Quick Link ×5 | auto width | anatomy: uppercase mono text (12px, tracking 0.2px) | border: none | padding 12px 16px | content: Showroom Locations, Stone Atelier, Pro Program, About Us, Careers
states (per component):
  C1 Quick Link | default: black text | hover: opacity 0.5 or subtle underline
navigation: static link list
mobile:
  - converts to centered vertically stacked list of links with 16px vertical gap
must preserve:
  - mono uppercase styling
  - boundary dividing lines separating the product catalog from the contact/footer block
### S5 Inquiries & Newsletter Double-Block
type: form
purpose: dual conversion hub capturing direct commercial project inquiries on the left and professional newsletter subscribers on the right
emphasis: supporting — high-utility interactive zone
background: #FAFAFA
size: padding 64px 48px 80px 48px, max-width 1694px
composition (wireframe in words):
  - 2-column split layout separated by a central vertical 1px solid rgba(0,0,0,0.1) border line
  - left column (50%):
    - H3 title ("POUR TOUTES QUESTIONS SUR NOS PRODUITS ET SERVICES")
    - outlined rectangular CTA button ("Contactez-nous ->")
    - social media icon row (Facebook, Instagram, Pinterest, LinkedIn) bottom-aligned
  - right column (50%):
    - H3 title ("RECEVOIR NOS NOUVELLES")
    - customer segment radio button toggles (Individual vs Professional)
    - text input field for email address (underline style)
    - consent checkbox with legal statement
    - full-width solid charcoal submit button ("M'abonner")
    - tiny reCAPTCHA legal note at bottom
components:
  C1 Inquiry CTA Box | 100% width of left column | anatomy: 2-line uppercase title (32px), 24px gap, rectangular outlined button (220px × 48px) with text and arrow, 48px gap, row of 4 monochrome social icons (20px each) | button border 1px solid #000000, radius 0px | content: inquiry prompt and social links
  C2 Newsletter Form Box | 100% width of right column | anatomy: uppercase title (32px), 24px gap, row of 2 radio options with custom circular toggles, 24px gap, full-width single-line email input with bottom 1px border, 16px gap, square checkbox with disclaimer text, 24px gap, solid dark gray button (#212121, radius 0, text white, 48px height), 12px gap, 10px muted legal note | input border: bottom only 1px solid rgba(0,0,0,0.45) | content: newsletter subscription workflow
states (per component):
  C1 CTA Button | default: transparent with black border | hover: black background with white text
  C2 Radio Toggle | unchecked: white center, 1px black ring | checked: black center dot
  C2 Email Input | default: 1px subtle gray underline | focus: 1px bold black underline, label lifts
  C2 Submit Button | default: solid #212121 background, white text | hover: solid #000000
navigation: inline interactive form
mobile:
  - collapses into single-column stacked layout (inquiry block stacks on top of newsletter form, or newsletter on top as per mobile capture)
  - vertical dividing border line disappears; replaced by a horizontal divider
  - inputs and buttons stretch to 100% container width
must preserve:
  - clean split-screen structure with fine divider
  - minimalist bottom-underline email input field
  - audience segment radio toggles ("Particulier" / "Professionnel.le")
### S6 Brand Footer & Legal Strip
type: footer
purpose: final brand mark anchor and legal compliance bar
emphasis: utility — authoritative signature closing
background: #FAFAFA
size: padding 40px 48px 32px 48px, max-width 1694px
composition (wireframe in words):
  - top: massive centered editorial serif brand logo ("CERAGRES") spanning ~400px width
  - middle: horizontal row of uppercase legal links (Confidentialité, Témoins, Conditions de vente)
  - bottom: 3-part baseline bar: left accessibility badge + copyright notice, right language switcher ("EN")
components:
  C1 Editorial Brand Mark | ~360px × 48px | anatomy: bold contrast high-fashion serif wordmark, centered | border: none | padding: 0
  C2 Legal Links Row | auto | anatomy: centered inline list of mono/sans legal links with 24px horizontal spacing | border: none | font 12px mono uppercase
  C3 Bottom Bar Metadata | 100% width | anatomy: left copyright notice with year, right language toggle code ("EN") | border-top: 1px solid rgba(0, 0, 0, 0.1) | padding-top: 16px
states (per component):
  C2 Legal Link | default: black text | hover: opacity 0.5
  C3 Language Toggle | default: black text | hover: underline
navigation: static footer
mobile:
  - logo remains prominently centered
  - legal links stack into 2 lines or wrap neatly
  - copyright and language toggle sit on the final baseline
must preserve:
  - prominent high-contrast serif brand logo
  - fine 1px top border line above copyright
  - clean French/English toggle trigger
## microdetails
- Monospace subheadings: Category titles, dates, locations, and quick links all utilize uppercase mono typography creating an architectural blueprint feel.
- Outlined arrow containers: Every call to action and project link incorporates a standalone or embedded square outline holding a clean, thin right arrow (`->`).
- Swatch preview pill: The hero teaser displays a real material sample swatch directly within the interactive link pill.
- Zero-radius philosophy: Every photo, button, and card adheres to sharp 90-degree corners, echoing cut tile and precision stone slabs.
- Accessible widget: A discrete high-contrast circular icon anchors the bottom-left corner of the viewport throughout the entire browsing session.
## assets
ASSETS NEEDED: 11
A1 | hero-cotto-bathroom.jpg | photo | S1/C1 | 1920x1080 | 16:9 | luxurious, warm, tactile | Warm terracotta square glazed tiles lining an architectural minimalist bathroom with a freestanding white bathtub, soft ambient top lighting, editorial interior design photography, high detail, text will overlay in white on center and lower left | Architectural minimalist bathroom with warm terracotta grid tiles on walls, white freestanding soaking tub, soft natural diffused light, high-end interior architecture, wide angle shot, no people, no text
A2 | project-residence-terracotta.jpg | photo | S2/C1 | 1200x800 | 3:2 | chic, modern residential | Modern kitchen with glazed deep red terracotta tiled island counter and cream cabinetry, model standing casually in chic attire, soft diffused natural daylight | High-end contemporary kitchen interior featuring an island counter covered in glazed deep red rectangular tiles, clean neutral cabinets, high fashion editorial interior composition, soft daylight, no text
A3 | project-aquatic-complex.jpg | photo | S2/C1 | 1200x800 | 3:2 | bright, monumental, commercial | Massive indoor Olympic-sized swimming pool facility with vibrant cyan blue water, yellow structural ceiling trusses, and pristine white perimeter tiling | Large-scale indoor competition swimming pool with bright blue lanes, clean architectural tile surround, yellow overhead steel beams, bright skylight illumination, commercial architecture, no people, no text
A4 | project-transport-centre.jpg | photo | S2/C1 | 1200x800 | 3:2 | industrial, architectural, bold | Exterior facade of a modern architectural facility with vibrant yellow paneling and expansive glass curtain walls under clear daylight | Contemporary industrial transport center building exterior with bold yellow architectural facade panels, large glass windows, concrete pavement, clear blue sky, sharp architectural perspective, no text
A5 | project-royalmount-mall.jpg | photo | S2/C1 | 1200x800 | 3:2 | grand, luxury retail | High-end luxury shopping concourse with an expansive glass skylight ceiling, indoor mature trees, polished terrazzo stone flooring, and luxury boutique storefronts | Interior of a luxury retail gallery atrium with a curved glass skylight roof, natural trees in integrated planters, smooth light stone pavers, elegant pedestrians walking, architectural grandeur, no text
A6 | category-carreaux-tile.jpg | photo | S3/C1 | 800x800 | 1:1 | geometric, tactile | Close-up top-down view of checkerboard and neutral tone matte ceramic floor tiles meeting a rich wooden door threshold | Detailed top-down shot of alternating cream and soft taupe square ceramic tiles meeting an architectural threshold, clean grout lines, soft ambient shadow, architectural material sample, no text
A7 | category-comptoirs-countertops.jpg | photo | S3/C1 | 800x800 | 1:1 | rich, artisanal | Close-up of a dramatic dark veined marble countertop in a powder room with dark vanity cabinetry and brass accents | Elegant dark marble stone countertop with dramatic white veining installed in a boutique powder room, subtle plant decoration, moody warm lighting, tactile stone texture, no text
A8 | category-plomberie-fixtures.jpg | photo | S3/C1 | 800x800 | 1:1 | minimalist, industrial | Minimalist matte black bathroom vanity console with oval basin and matte black tall faucet against an off-white wall | Minimalist modern bathroom vanity console in matte dark charcoal with a vessel sink and sleek architectural faucet, neutral studio background, crisp directional lighting, no text
A9 | category-installation-tools.jpg | photo | S3/C1 | 800x800 | 1:1 | technical, precise | Tile installation tools, plastic leveling spacers, and professional adhesive packaging laid out on a large format porcelain slab | Professional tile installation setup with plastic alignment clips and leveling spacers on a large format gray porcelain floor tile, branded construction adhesive packet nearby, industrial precision, no text
A10 | category-facade-cladding.jpg | photo | S3/C1 | 800x800 | 1:1 | structural, exterior | Low angle view of architectural building facade tiles with crisp panel joints under bright sunlight | Architectural exterior facade featuring precision modular yellow wall cladding panels, crisp shadow lines, bright daytime illumination, corner perspective, no text
A11 | category-piscine-pools.jpg | photo | S3/C1 | 800x800 | 1:1 | aquatic, technical | Detailed perspective of specialized anti-slip pool edge tiling leading into clear blue pool water with spectator seating in background | Professional swimming pool coping and drainage tile edge with pristine turquoise water, lane markers, indoor aquatic center bleachers in background, crisp focus, no text
===SPEC END===
