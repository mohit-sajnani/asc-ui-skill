# ASCII conventions for landing pages and complex UIs

Contents: 1 Workflow for big pages - 2 Symbols - 3 Borders and layers - 4 IDs and tags - 5 Layout examples (nested cards, zig-zag, pricing, FAQ) - 6 States and mobile - 7 What to draw and what to skip - 8 Animations and scroll effects

## 1. Workflow for big pages
A landing page has 8 to 15 sections. One giant drawing becomes unreadable, so always draw in two levels:

1. **Page overview** - one box per section, top to bottom, with the section ID, name, a few words about its layout, and its height or padding.
2. **One detailed drawing per section** - only the sections that have real structure (hero, features, pricing...). A plain footer or a simple logo strip can stay as one line in the overview plus a legend row.

```
┌─ PAGE: /  (landing)  ·  full width, scrolls vertically ──────────────────┐
│ ┌─ [1] Navbar ─────────────────────────────────────────────────────────┐ │
│ │ logo · 4 links · [■ Sign up]                sticky · h 64            │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [2] Hero ───────────────────────────────────────────────────────────┐ │
│ │ text left, image right                      min-h 100vh              │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [3] LogoStrip ──────────────────────────────────────────────────────┐ │
│ │ 6 customer logos                            h 120                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [4] Features ───────────────────────────────────────────────────────┐ │
│ │ 3 cards in a row                            py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [5] HowItWorks ─────────────────────────────────────────────────────┐ │
│ │ zig-zag rows (image/text, text/image)       py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [6] Stats ──────────────────────────────────────────────────────────┐ │
│ │ 4 big numbers                               py 64                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [7] Testimonials ───────────────────────────────────────────────────┐ │
│ │ carousel, 3 visible                         py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [8] Pricing ────────────────────────────────────────────────────────┐ │
│ │ 3 plan cards, middle one highlighted        py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [9] FAQ ────────────────────────────────────────────────────────────┐ │
│ │ accordion, 6 items                          py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [10] CtaBanner ─────────────────────────────────────────────────────┐ │
│ │ headline + button on dark band              py 80                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [11] Footer ────────────────────────────────────────────────────────┐ │
│ │ 4 link columns + socials                    py 64                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

Width: up to 76 characters per drawing (100 at most). Use the same width for every drawing in the file.

## 2. Symbols (element vocabulary)
Use these exactly, so every map looks the same.

| Element | Draw as | Notes |
|---|---|---|
| Heading (H1/H2/H3) | the real first words in quotes: `"Build faster,"` | Quote the real copy from the code so the human can match it on screen. Add `H1`, `H2` if useful. |
| Body text / paragraph | `░░░░░░░░░░░░` (one row per line, last row shorter) | Do not quote body text. Write `(sub)` or `(2 lines)` if needed. |
| Small label / eyebrow / badge | `‹NEW› v2.0 is live →` | |
| Image | image box with `╲ ╱` corners and the file name in the middle | Always give file name or source, and size if known. |
| Background image | fill with `▒` and write the source in the box title | Text drawn on top of the fill sits over the image. |
| Video | image box with `▶ demo.mp4` in the middle | |
| Icon | `(◈)` | Write the icon name if known: `(◈ rocket)` |
| Avatar / logo mark | `(☺)` / `⟨logo⟩` | |
| Primary button | `[■ Get started]` | Filled button. |
| Secondary button | `[□ Watch demo ▶]` | Outline or ghost button. |
| Text link | `Learn more →` | |
| Input field | `[ email@...        ]` | Placeholder text inside. |
| Checkbox / toggle | `[x] Remember me` / `(●○) Monthly` | |
| Rating | `★★★★★` | |
| List item with tick | `✓ feature` | |
| Divider line | `────────` | |
| Dimmed area (behind modal) | `░░░░` | Only inside a "modal open" drawing. |
| Open / closed accordion | `▼` / `▶` | |
| Menu icon | `☰` | |

Button labels in `[ ]` are plain text, not IDs. An ID is always only digits and dots, like `[2.1]`.

## 3. Borders and layers
The border style tells the reader how an element is placed.

| Border | Meaning |
|---|---|
| `┌─┐ │ └─┘` | normal element in the page flow |
| `┌╌┐ ╎ └╌┘` | floating element: `position: absolute`, a badge on an image, a tooltip |
| `╔═╗ ║ ╚═╝` | overlay on top of the whole page: modal, drawer, toast, cookie banner |
| `▒` fill | background image or colour area (write the source in the title) |

Put layout facts in the box title after the name, separated by `·`:
`[2] Hero · min-h 100vh · grid 2 cols (55/45) · gap 48`
Useful facts: `sticky`, `fixed`, `z-50`, `grid 3`, `flex row`, `gap 24`, `py 96`, `h 64`, `max-w 1200`, `bg dark`, `anim: fade-up`.

## 4. IDs and tags
- Sections get whole numbers: `[1]`, `[2]`, `[3]`.
- Parts inside a section use dots: `[2.1]`, `[2.2]`. Parts of parts add a letter: `[2.1a]`, `[2.1b]`.
- Number top to bottom, left to right.
- Give an ID to every image, every heading or text block, every button or link, and every component that is its own file.
- When you update a map, keep old IDs. Add new IDs at the end of that section (`[2.7]`). Never renumber.
- Every ID in a drawing must have a row in a table, and every table ID must be drawn somewhere.
- **Repeated items** (cards, list rows, plan cards): tag the children only in the FIRST item (`[4.2a]` icon, `[4.2b]` title, `[4.2c]` text, `[4.2d]` link). In the other items write the real text but tag only the item itself (`[4.3]`, `[4.4]`). In the table, give the first item full rows, then one row `[4.3], [4.4]` saying "same structure as [4.2], data from `features[1]`, `features[2]`".
- **Nesting depth:** draw at most 3 levels in one drawing (section, card, content inside the card). If a card has its own sub-structure (a pricing card with a feature list and a toggle), draw that card again in its own zoom drawing.
- **Animation tags** are separate from IDs: `~A1`, `~A2`. See section 8.

## 5. Layout examples

### Split hero (text left, image right)
```
┌─ [2] Hero · min-h 100vh · grid 2 cols (55/45) · gap 48 ──────────────────┐
│ ┌─ [2.1] HeroText ───────────────────┐ ┌─ [2.2] HeroImage ─────────────┐ │
│ │ ‹NEW› v2.0 is live →      [2.1a]   │ │┌─────────────────────────────┐│ │
│ │                                    │ ││╲                           ╱││ │
│ │ "Build faster,"           [2.1b] H1│ ││ ╲                         ╱ ││ │
│ │ "ship smarter."                    │ ││  ╲                       ╱  ││ │
│ │                                    │ ││   ╲                     ╱   ││ │
│ │ ░░░░░░░░░░░░░░░░░░░░░░    [2.1c]   │ ││    ╲                   ╱    ││ │
│ │ ░░░░░░░░░░░░░░            (sub)    │ ││    [2.2] hero.png 480x400   ││ │
│ │                                    │ ││   ╱                     ╲   ││ │
│ │ [■ Get started] [□ Demo ▶]         │ ││  ╱                       ╲  ││ │
│ │    [2.1d]         [2.1e]           │ ││ ╱                         ╲ ││ │
│ │                                    │ ││╱                           ╲││ │
│ │ ★★★★★ "4.9 from 2,000"    [2.1f]   │ │└─────────────────────────────┘│ │
│ └────────────────────────────────────┘ └───────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

### Hero with background image and centered text
```
┌─ [3] Hero · BG: public/hero-beach.jpg · dark overlay 40% ────────────────┐
│▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒  │
│▒                                                                      ▒  │
│▒              [3.1] "Your trip, planned in minutes" (H1)              ▒  │
│▒                [3.2] "Pick a place. We do the rest."                 ▒  │
│▒                                                                      ▒  │
│▒            [3.3] [■ Plan my trip]   [3.4] [□ See places]             ▒  │
│▒                                                                      ▒  │
│▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒  │
└──────────────────────────────────────────────────────────────────────────┘
```

### Section with a heading, 3 cards, and content inside each card
This is the most common pattern: section, then header, then cards, then text and icons inside each card, then a button below. Write the real copy in quotes. Tag the children of the first card only (see the repeated items rule). Put the animation tag in the title of the element that animates (`~A1` on the header, `~A2#1`, `~A2#2`, `~A2#3` on the cards: the `#n` is the order in the stagger).

```
┌─ [4] Features · bg gray-50 · py 96 · max-w 1200 ─────────────────────────┐
│ ┌─ [4.1] SectionHeader ~A1 ────────────────────────────────────────────┐ │
│ │ ‹FEATURES›                                [4.1a]                     │ │
│ │ "Everything your team needs"  (H2)        [4.1b]                     │ │
│ │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░           [4.1c]                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [4.2] Card ~A2#1 ──┐ ┌─ [4.3] Card ~A2#2 ──┐ ┌─ [4.4] Card ~A2#3 ──┐  │
│ │ (◈ bolt) [4.2a]     │ │ (◈ sync)            │ │ (◈ lock)            │  │
│ │ "Fast setup" [4.2b] │ │ "Team sync"         │ │ "Secure"            │  │
│ │ ░░░░░░░░░ [4.2c]    │ │ ░░░░░░░░░           │ │ ░░░░░░░░░           │  │
│ │ ░░░░░░░░░░          │ │ ░░░░░░░░░░          │ │ ░░░░░░░░░░          │  │
│ │                     │ │                     │ │                     │  │
│ │ Learn more → [4.2d] │ │ Learn more →        │ │ Learn more →        │  │
│ └─────────────────────┘ └─────────────────────┘ └─────────────────────┘  │
│ ┌─ [4.5] SectionCta ───────────────────────────────────────────────────┐ │
│ │ [□ See all features →]   [4.5a]                                      │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

Card variants - keep the same drawing style, only change what is inside:
| Card type | Inside the box |
|---|---|
| Feature card | `(◈ icon)`, `"Title"`, `░░░` text, `Learn more →` |
| Image card (blog, product) | image box on top, then `‹TAG›`, `"Title"`, `░░░`, `date · author` |
| Team card | avatar `(☺)`, `"Name"`, `"Role"`, social icons `(◈)(◈)` |
| Pricing card | `★ POPULAR`, `"Plan"`, `"$19"/mo`, `✓` lines, `[■ Choose]` |
| Testimonial card | `"Quote"`, `░░░`, avatar `(☺) Name, Role` |
| Stat card | big number `0 → 10k+`, `label` |

### Zig-zag rows (image/text, then text/image)
```
┌─ [5] HowItWorks · rows alternate image/text then text/image ─────────────┐
│ ┌──────────────────────────┐  ┌─ [5.2] StepText ───────────────────────┐ │
│ │╲                        ╱│  │ "Step 1: Connect" (H3)                 │ │
│ │ ╲                      ╱ │  │ ░░░░░░░░░░░░░░░░░░░░░                  │ │
│ │     [5.1] step1.png      │  │ ░░░░░░░░░░░░░░                         │ │
│ │ ╱                      ╲ │  │ Read more →                            │ │
│ │╱                        ╲│  └────────────────────────────────────────┘ │
│ └──────────────────────────┘                                             │
│                                                                          │
│ ┌─ [5.4] StepText ───────────────────────┐  ┌──────────────────────────┐ │
│ │ "Step 2: Automate" (H3)                │  │╲                        ╱│ │
│ │ ░░░░░░░░░░░░░░░░░░░░░                  │  │ ╲                      ╱ │ │
│ │ ░░░░░░░░░░░░░░                         │  │     [5.3] step2.png      │ │
│ │ Read more →                            │  │ ╱                      ╲ │ │
│ └────────────────────────────────────────┘  │╱                        ╲│ │
│                                             └──────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

### Pricing cards (one highlighted)
```
┌─ [8] Pricing · grid 3 · middle card scaled 1.05 ─────────────────────────┐
│ ┌─ [8.1] PlanCard ───┐  ┌─ [8.2] PlanCard ───┐  ┌─ [8.3] PlanCard ───┐   │
│ │                    │  │ ★ POPULAR          │  │                    │   │
│ │ "Free"             │  │ "Pro"              │  │ "Team"             │   │
│ │ "$0"/mo            │  │ "$19"/mo           │  │ "$49"/mo           │   │
│ │ ✓ feature          │  │ ✓ feature          │  │ ✓ feature          │   │
│ │ ✓ feature          │  │ ✓ feature          │  │ ✓ feature          │   │
│ │ ✓ feature          │  │ ✓ feature          │  │ ✓ feature          │   │
│ │ [□ Choose]         │  │ [■ Choose]         │  │ [□ Choose]         │   │
│ └────────────────────┘  └────────────────────┘  └────────────────────┘   │
└──────────────────────────────────────────────────────────────────────────┘
```

### Accordion (FAQ)
```
┌─ [9] FAQ · accordion (one open at a time) ───────────────────────────────┐
│ [9.1] ▼ "What is included?"        ← open                                │
│       ░░░░░░░░░░░░░░░░░░░░░░░░░░                                         │
│       ░░░░░░░░░░░░░░                                                     │
│ [9.2] ▶ "Can I cancel anytime?"                                          │
│ [9.3] ▶ "Do you offer refunds?"                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

### Floating element on an image
```
┌─ [2.2] HeroImage ─────────────┐
│┌─────────────────────────────┐│
││╲                           ╱││
││ ╲                         ╱ ││
││  ╲                       ╱  ││
││   ╲                     ╱   ││
││    ┌╌ [2.3] FloatBadge ┐    ││
││   ╱╎ "10k+ users" abs ╎ ╲   ││
││  ╱ └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘  ╲  ││
││ ╱                         ╲ ││
││╱                           ╲││
│└─────────────────────────────┘│
└───────────────────────────────┘
```

## 6. States and mobile
Draw the default state first. Add a separate drawing only when the layout changes: modal open, drawer open, tab 2, empty list, error, mobile.

### Overlay (modal, drawer, toast)
```
┌─ State: signup modal open (page dimmed behind) ──────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░╔═ [12] SignupModal (z-50) ════════════╗  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░║ "Create your account"                ║  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░║ [ email@...          ]               ║  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░║ [ password           ]               ║  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░║ [■ Sign up]  [□ Cancel]              ║  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░╚══════════════════════════════════════╝  ░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└──────────────────────────────────────────────────────────────────────────┘
```

### Mobile
Draw mobile only for sections that change (stacking columns, hamburger menu, 2-column grids). Keep the same IDs as desktop.

```
┌─ State: mobile < 640px ──────────┐
│ [1] Navbar                 ☰     │
│ ┌─ [2.1] HeroText ───────────┐   │
│ │ "Build faster,"            │   │
│ │ ░░░░░░░░░░                 │   │
│ │ [■ Get started]            │   │
│ └────────────────────────────┘   │
│ ┌─ [2.2] HeroImage ────────┐     │
│ │┌────────────────────────┐│     │
│ ││╲                      ╱││     │
│ ││ ╲                    ╱ ││     │
│ ││     [2.2] hero.png     ││     │
│ ││ ╱                    ╲ ││     │
│ ││╱                      ╲││     │
│ │└────────────────────────┘│     │
│ └──────────────────────────┘     │
│ [3] LogoStrip  (2 × 3 grid)      │
└──────────────────────────────────┘
```

### Tabs, carousels, sliders
Draw the active one fully. List the others in one line under the drawing (for carousels with a visible window, use the strip drawing in 8.7):
`other tabs: [6.2] SjfPanel, [6.3] RrPanel (same slot, conditional: tab === 'sjf')`

## 7. What to draw and what to skip
- Draw what the visitor sees. Skip wrapper `div`s, providers, and layout helpers with no visual effect.
- Quote real headings and button labels. This is how the human matches the map to the screen.
- Do not draw colours, fonts or exact pixel sizes. Put them in the template's Styles section instead.
- If a section is generated from data (a list from an API or CMS), draw one sample item and write where the data comes from.
- If you cannot tell what something looks like from the code (for example, content loaded at runtime), draw a plain box with `(dynamic: <source>)` and say so in Notes. Never invent a design.

## 8. Animations and scroll effects
ASCII cannot show motion. So do not try to draw movement. Do two things instead:
1. **Mark** every element that animates with a tag like `~A2`.
2. **Describe** each tag in the Animations table (what triggers it, what changes, how long), and for the complex ones add a small drawing that shows the key states.

### 8.1 The tag
- `~A<number>` goes in the box title or next to the element: `[4.1] SectionHeader ~A1`.
- Stagger order: `~A2#1`, `~A2#2`, `~A2#3` - same animation, in this order.
- One tag can cover many elements (all three cards share `~A2`). The table's "Target IDs" column lists them.
- Hover, click and focus effects get a tag too. They also get a before and after drawing when the change is big.

### 8.2 Trigger words (use only these, so every map reads the same)
| Trigger | Meaning | Look for in code |
|---|---|---|
| `on-load` | plays when the page loads | `initial`/`animate` (framer-motion), `animation:` in CSS, `gsap.from` |
| `in-view` | plays once when scrolled into view | `whileInView`, `data-aos`, IntersectionObserver, ScrollTrigger without `scrub` |
| `scrub` | tied to scroll position (moves as you scroll, reverses when you scroll back) | ScrollTrigger `scrub`, `useScroll`, `animation-timeline: scroll()` or `view()` |
| `pinned` | section sticks on screen while scroll drives frames | `pin: true`, `position: sticky` inside a tall wrapper |
| `parallax` | layers move at different speeds | `useTransform`, `data-speed`, `translateY` on scroll |
| `scroll-threshold` | class or style changes after scrolling past a point | `scrollY > n`, `onScroll`, `useMotionValueEvent` |
| `hover` / `click` / `focus` | user interaction | `whileHover`, `:hover`, `onClick` |
| `loop` | repeats forever | `repeat: Infinity`, `animation-iteration-count: infinite`, marquee |
| `auto` | timer-based | `setInterval`, `autoplay` |

### 8.3 Which drawing for which effect
| Effect | Draw | Example below |
|---|---|---|
| Simple reveal (fade up, slide in, scale) | tag only + table row | `~A1` in the cards drawing |
| Stagger | tags with `#n` | `~A2#1`, `~A2#2`, `~A2#3` |
| Many effects down the page | **scroll timeline** | 8.4 |
| Pinned or scrubbed section | **frames side by side** | 8.5 |
| Parallax | **layer list** with speeds | 8.6 |
| Carousel, slider, horizontal scroll | **strip with a visible window** | 8.7 |
| Hover or click change | **before and after** | 8.8 |
| Count-up numbers, typing text, progress bars | tag + `0 → target` inside the box | 8.9 |
| Header that changes after scrolling | **two states, one above the other** | 8.10 |

### 8.4 Scroll timeline (one per page that has scroll effects)
Reads top to bottom like the page. Left column is how far you have scrolled (percent of the page height, or the section name). Right column is the tag.

```
┌─ SCROLL TIMELINE · page /  (scroll position as % of page height) ────────┐
│ scroll   what is on screen / what happens                     tag        │
│ ──────   ───────────────────────────────────────────────────  ─────────  │
│  0%  ─┬─ [2] Hero visible. Text fades up (on load)             ~A1       │
│       │   [1] Navbar is transparent, h 96                                │
│  8%  ─┼─ scrollY > 80: [1] Navbar shrinks to h 64, white       ~A9       │
│       │                                                                  │
│ 18%  ─┼─ [4] enters view (threshold 20%)                       ~A1 ~A2   │
│       │   header fades up, then cards stagger in (0.1s apart)            │
│       │                                                                  │
│ 35%  ─┼─ [5] pinned for 300vh, 3 frames scrub with scroll      ~A4       │
│       │   (see pinned drawing)                                           │
│       │                                                                  │
│ 62%  ─┼─ [6] enters view: numbers count up 0 → target          ~A5#1-4   │
│       │                                                                  │
│ 100% ─┴─ [11] Footer. Scroll-progress bar in [1] reaches 100%  ~A10      │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.5 Pinned and scrubbed sections
Draw one frame per key state, left to right. Write the scroll range in each frame title. Say in the box title how tall the scroll wrapper is.

```
┌─ [5] HowItWorks · PINNED (sticky top-0, wrapper h 300vh) · scrub ~A4 ────┐
│ ┌─ Frame 1 · 0-33% ───┐ ┌─ Frame 2 · 33-66% ──┐ ┌─ Frame 3 · 66-100% ─┐  │
│ │ [5.1] "1: Connect"  │ │ [5.1] "2: Automate" │ │ [5.1] "3: Ship"     │  │
│ │                     │ │                     │ │                     │  │
│ │ ┌───────────────┐   │ │ ┌───────────────┐   │ │ ┌───────────────┐   │  │
│ │ │  [5.2] img 1  │   │ │ │  [5.2] img 2  │   │ │ │  [5.2] img 3  │   │  │
│ │ └───────────────┘   │ │ └───────────────┘   │ │ └───────────────┘   │  │
│ │ dots: ● ○ ○         │ │ dots: ○ ● ○         │ │ dots: ○ ○ ●         │  │
│ └─────────────────────┘ └─────────────────────┘ └─────────────────────┘  │
│                                                                          │
│ same box stays on screen; only text and image change as you scroll  ▼    │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.6 Parallax
Draw one small box per layer, back to front, with its speed (`⇅ 0.2x`) and `z-` order. Dashed borders because the layers float.

```
┌─ [3] Hero · PARALLAX · layers move at different speeds ~A6 ──────────────┐
│ Layers, back to front (speed 1.0x = moves with the page):                │
│ ┌╌ [3.1] sky.png ╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐  ┌╌ [3.2] mountains.png ╌╌╌╌╌╌╌╌╌╌┐   │
│ ╎ ⇅ 0.2x   z-0   slowest         ╎  ╎ ⇅ 0.5x   z-10                  ╎   │
│ └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘   │
│ ┌╌ [3.3] trees.png ╌╌╌╌╌╌╌╌╌╌╌╌╌╌┐  ┌╌ [3.4] "Explore the unknown" ╌╌┐   │
│ ╎ ⇅ 0.8x   z-20                  ╎  ╎ ⇅ 1.0x   z-30   H1             ╎   │
│ └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘  └╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌┘   │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.7 Carousels and horizontal scroll
Draw all items. Dashed borders mean off-screen. Draw a `⟦ ⟧` bracket over the visible ones. Add arrows, dots, snap, and autoplay in the title.

```
┌─ [7] Testimonials · CAROUSEL · scroll-x · snap · autoplay 5s ~A7 ────────┐
│ ◀  previous                                           next  ▶            │
│               ⟦─────────── visible: 3 cards ──────────⟧                  │
│ ┌╌ [7.1] ╌╌╌┐ ┌─ [7.2] ───┐ ┌─ [7.3] ───┐ ┌─ [7.4] ───┐ ┌╌ [7.5] ╌╌╌┐    │
│ ╎ "Great!"  ╎ │ "Great!"  │ │ "Great!"  │ │ "Great!"  │ ╎ "Great!"  ╎    │
│ ╎ ░░░░░░░░░ ╎ │ ░░░░░░░░░ │ │ ░░░░░░░░░ │ │ ░░░░░░░░░ │ ╎ ░░░░░░░░░ ╎    │
│ ╎ (☺) Priya ╎ │ (☺) Priya │ │ (☺) Priya │ │ (☺) Priya │ ╎ (☺) Priya ╎    │
│ └╌╌╌╌╌╌╌╌╌╌╌┘ └───────────┘ └───────────┘ └───────────┘ └╌╌╌╌╌╌╌╌╌╌╌┘    │
│ dashed = off-screen items · dots: ○ ● ○ ○ ○                              │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.8 Hover and click states
Draw default on the left, changed state on the right, and write the changes in the title.

```
┌─ HOVER STATE · card lifts up 8px, shadow grows, border turns blue ───────┐
│ ┌─ [4.2] Card · default ─┐       ┌─ [4.2] Card · HOVER ~A8 ─┐            │
│ │ (◈ bolt)               │       │ (◈ bolt)  icon scale 1.1 │            │
│ │ "Fast setup"           │       │ "Fast setup"             │            │
│ │ ░░░░░░░░░░░░░░         │ ─hov► │ ░░░░░░░░░░░░░░           │            │
│ │ Learn more →           │       │ Learn more → ▸           │            │
│ └────────────────────────┘       └──────────────────────────┘            │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.9 Count-up, typing, progress
Show `start → end` inside the box and put the trigger in the title.

```
┌─ [6] Stats · 4 columns · COUNT-UP when 50% in view, 2s ease-out ─────────┐
│ ┌─ [6.1] ~A5#1 ┐  ┌─ [6.2] ~A5#2 ┐  ┌─ [6.3] ~A5#3 ┐  ┌─ [6.4] ~A5#4 ┐   │
│ │ 0 → 10k+     │  │ 0 → 99.9%    │  │ 0 → 120      │  │ 0 → 4.9★     │   │
│ │ users        │  │ uptime       │  │ countries    │  │ rating       │   │
│ └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘   │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.10 Header that changes while scrolling
```
┌─ [1] Navbar · STICKY, changes with scroll ───────────────────────────────┐
│ ┌─ [1] Navbar · scrollY = 0 ───────────────────────────────────────────┐ │
│ │ logo   Home  Pricing  Docs        [■ Sign up]                        │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│    h 96 · transparent · white text                                       │
│                             ▼ scroll down 80px                           │
│ ┌─ [1] Navbar · scrollY > 80  ~A9 ─────────────────────────────────────┐ │
│ │ logo   Home  Pricing  Docs        [■ Sign up]                        │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│    h 64 · white · shadow · progress bar ▰▰▰▱▱▱ ~A10                      │
└──────────────────────────────────────────────────────────────────────────┘
```

### 8.11 How to find animations in code
Search the project for these words, then open each hit and read the real values (duration, delay, easing, start/end):
`framer-motion`, `whileInView`, `variants`, `staggerChildren`, `useScroll`, `useTransform`, `gsap`, `ScrollTrigger`, `scrub`, `pin`, `AOS`, `data-aos`, `lenis`, `locomotive`, `IntersectionObserver`, `@keyframes`, `animation-timeline`, `transition`, `swiper`, `embla`, `lottie`, `typed`, `countup`, `react-spring`.
Never guess a number. If a value is computed at runtime, write `(dynamic)` and say where it comes from.
