# UI Map - <project name>

> **How to read this file.** Each section has a drawing and a table. The table is the source of truth: it tells you which file to open. The drawing only shows where things are. If the drawing and the code disagree, trust the code and fix this map.

## 0. Header
| | |
|---|---|
| Project | <name> |
| Framework / styling | <e.g. React + Vite + Tailwind> |
| Generated | <YYYY-MM-DD> |
| Git commit | <short hash, or n/a> |
| Pages mapped | <list of routes> |
| Pages NOT mapped | <list, and why> |
| Entry files | <e.g. src/main.jsx, src/App.jsx, src/routes.jsx> |

## 1. Page: <route, e.g. />   (file: <path:line>)

### 1.1 Overview (all sections, top to bottom)
```
<overview drawing>
```

### 1.2 Section index
| ID | Section | File | Height / spacing | Layout | Background |
|---|---|---|---|---|---|
| [1] | Navbar | src/components/Navbar.jsx:10 | h 64, sticky | flex row, space-between | white, blur |
| [2] | Hero | src/components/Hero.jsx:8 | min-h 100vh | grid 2 cols | gradient |

### 1.3 Section detail
Repeat this block for every section that has real structure.

#### [2] Hero
```
<detailed drawing>
```

| ID | Type | Content (first words / alt text) | File | Asset or data source | Style source | Behaviour / notes |
|---|---|---|---|---|---|---|
| [2] | section | - | src/components/Hero.jsx:8 | - | Hero.module.css, `.hero` | grid collapses at md |
| [2.1] | text group | - | src/components/Hero.jsx:14 | - | Tailwind in file | |
| [2.1b] | heading H1 | "Build faster, ship smarter." | src/components/Hero.jsx:18 | text in src/content/hero.json | `text-6xl font-bold` | fade-up on load |
| [2.1d] | button (primary) | "Get started" | src/components/Hero.jsx:30 | links to /signup | `<Button variant="primary">` | opens [12] on click |
| [4.3], [4.4] | card (repeated) | same structure as [4.2]; copy from `features[1]`, `features[2]` | src/components/Features.jsx:44 | src/data/features.js | same as [4.2] | order via ~A2#2, ~A2#3 |
| [2.2] | image | alt: "Dashboard preview" | src/components/Hero.jsx:40 | public/hero.png (480x400) | `rounded-2xl shadow-xl` | lazy, priority |

Repeated items: give the first item full rows. For the others, one row listing their IDs (`[4.3], [4.4]`) and saying what is the same and where their data comes from.

Type values: `section`, `text group`, `heading`, `paragraph`, `image`, `bg image`, `video`, `icon`, `button`, `link`, `input`, `card`, `list`, `modal`, `nav`, `form`, `other`.

### 1.4 States and overlays
For each state that changes the layout, add a drawing and a table in the same format.

| State | Trigger | Component | File | What changes |
|---|---|---|---|---|
| Modal open | click [2.1d] | [12] SignupModal | src/components/SignupModal.jsx:6 | dims page, locks scroll |

### 1.5 Responsive
| Breakpoint | Sections that change | What changes |
|---|---|---|
| < 640px | [1], [2], [4] | menu becomes ☰, hero stacks (text above image), cards 1 column |

## 2. Shared components
Components used in many places. List them once here so you do not repeat the same facts.
| Component | File | Used in (IDs) | Variants / props that matter |
|---|---|---|---|
| Button | src/components/ui/Button.jsx:5 | [1.3], [2.1d], [2.1e], [10.2] | variant: primary / outline |

## 3. Styles
| Item | Value | Where defined |
|---|---|---|
| Colours | primary #4F46E5, bg #0B0B0F | tailwind.config.js:12 |
| Fonts | Inter (body), Sora (headings) | src/index.css:3 |
| Spacing rhythm | sections use py 96 | - |
| Breakpoints | sm 640, md 768, lg 1024 | tailwind.config.js |

## 4. Assets
| Asset | Path | Size | Used in (IDs) | Notes |
|---|---|---|---|---|
| hero.png | public/hero.png | 480x400 | [2.2] | |

## 5. Animations and scroll effects
Skip this section only if the page has no animation at all.

### 5.1 Scroll timeline
```
<scroll timeline drawing: scroll % on the left, what happens, tags on the right>
```

### 5.2 Special drawings
Add only the ones you need: pinned frames, parallax layers, carousel strip, hover before/after, header states. See `references/ascii-conventions.md` section 8.

### 5.3 Animations table
Every `~A` tag in any drawing must have a row here.
| Tag | Target IDs | Trigger | Effect | From -> To | Duration / delay / easing | Order | Replays? | File | Library |
|---|---|---|---|---|---|---|---|---|---|
| ~A1 | [2.1b], [4.1] | on-load / in-view | fade up | opacity 0, y 24 -> opacity 1, y 0 | 0.6s / 0s / ease-out | - | no | src/components/Hero.jsx:18 | framer-motion |
| ~A2 | [4.2], [4.3], [4.4] | in-view (20%) | cards stagger in | opacity 0, y 40 -> 1, 0 | 0.5s / +0.1s each / ease | #1 [4.2], #2 [4.3], #3 [4.4] | no | src/components/Features.jsx:30 | framer-motion |
| ~A4 | [5] | pinned + scrub | 3 frames change with scroll | frame 1 -> 2 -> 3 | scroll-driven, wrapper 300vh | - | yes (reverses) | src/components/HowItWorks.jsx:12 | gsap ScrollTrigger |

Trigger words: `on-load`, `in-view`, `scrub`, `pinned`, `parallax`, `scroll-threshold`, `hover`, `click`, `focus`, `loop`, `auto`.

### 5.4 Other interactions (not animation)
| ID | Trigger | What happens | File |
|---|---|---|---|
| [2.1d] | click | opens [12] SignupModal | src/components/Hero.jsx:30 |

## 6. Notes and unknowns
- <things you could not tell from the code>
- <sections you skipped and why>
- <dynamic content and where it comes from>

## 7. Change log
| Date | Change | IDs affected |
|---|---|---|
