# UI Map - sample-landing

> **How to read this file.** Each section has a drawing and a table. The table is the source of truth: it tells you which file to open. The drawing only shows where things are. If the drawing and the code disagree, trust the code and fix this map.

## 0. Header
| | |
|---|---|
| Project | sample-landing (example project for the ui-map skill) |
| Framework / styling | React + Tailwind + framer-motion |
| Generated | 2026-12-02 |
| Git commit | n/a |
| Pages mapped | / |
| Pages NOT mapped | none |
| Entry files | src/App.jsx |

## 1. Page: /   (file: src/App.jsx:1)

### 1.1 Overview
```
┌─ PAGE: /  (landing) ─────────────────────────────────────────────────────┐
│ ┌─ [1] Navbar ─────────────────────────────────────────────────────────┐ │
│ │ logo · 3 links · [■ Sign up]                sticky · h 64            │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [2] Hero ───────────────────────────────────────────────────────────┐ │
│ │ text left, image right                      min-h 100vh              │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [3] LogoStrip ──────────────────────────────────────────────────────┐ │
│ │ 6 customer logos                            h 120                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
│ ┌─ [4] Features ───────────────────────────────────────────────────────┐ │
│ │ heading + 3 cards + button                  py 96                    │ │
│ └──────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Hero (detail)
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

### 1.3 Features (detail)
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

### 1.4 Element table
| ID | Type | Content | File | Asset or data source | Style source | Notes |
|---|---|---|---|---|---|---|
| [1] | section (nav) | logo, 3 links, button | src/components/Navbar.jsx:3 | /logo.svg | `sticky top-0 z-40 h-16 bg-white/80 backdrop-blur` | stays on screen while scrolling |
| [2] | section | - | src/components/Hero.jsx:3 | - | `min-h-screen grid grid-cols-[55fr_45fr] gap-12` | no animation |
| [2.1] | text group | - | src/components/Hero.jsx:4 | - | `.hero-text` (global css) |  |
| [2.1a] | badge | "NEW v2.0 is live →" | src/components/Hero.jsx:5 | text in file | `.badge` |  |
| [2.1b] | heading H1 | "Build faster, ship smarter." | src/components/Hero.jsx:6 | text in file | `text-6xl font-bold` |  |
| [2.1c] | paragraph | "One workspace for planning..." | src/components/Hero.jsx:7 | text in file | `text-lg text-gray-600` | 2 lines |
| [2.1d] | button (primary) | "Get started" | src/components/Hero.jsx:11 | links to /signup | `.btn-primary` |  |
| [2.1e] | button (outline) | "Watch demo ▶" | src/components/Hero.jsx:12 | links to #demo | `.btn-outline` |  |
| [2.1f] | rating | "4.9 from 2,000 teams" | src/components/Hero.jsx:14 | text in file | `.rating` |  |
| [2.2] | image | alt: "Dashboard preview" | src/components/Hero.jsx:16 | public/hero.png | `rounded-2xl shadow-xl` |  |
| [3] | section (logos) | 6 logos | src/components/LogoStrip.jsx:5 | public/logos/*.svg (from `logos` array) | `h-30 flex justify-around grayscale` | simple strip, not drawn in detail |
| [4] | section | - | src/components/Features.jsx:7 | - | `bg-gray-50 py-24 max-w-[1200px]` |  |
| [4.1] | header group | - | src/components/Features.jsx:9 | - | - | animates with ~A1 |
| [4.1a] | eyebrow | "FEATURES" | src/components/Features.jsx:13 | text in file | `.eyebrow` |  |
| [4.1b] | heading H2 | "Everything your team needs" | src/components/Features.jsx:14 | text in file | `text-4xl` |  |
| [4.1c] | paragraph | "Plan, build and ship..." | src/components/Features.jsx:15 | text in file | - |  |
| [4.2] | card | "Fast setup" | src/components/Features.jsx:25 | src/data/features.js (`features[0]`) | `.card` | animates with ~A2#1 |
| [4.2a] | icon | bolt | src/components/Features.jsx:30 | `Icon` component (src/components/Icon.jsx:1) | `.icon` |  |
| [4.2b] | heading H3 | "Fast setup" | src/components/Features.jsx:31 | src/data/features.js (`title`) | - |  |
| [4.2c] | paragraph | "Connect your tools in minutes..." | src/components/Features.jsx:32 | src/data/features.js (`text`) | - |  |
| [4.2d] | link | "Learn more →" | src/components/Features.jsx:33 | - | - |  |
| [4.3], [4.4] | card (repeated) | "Team sync", "Secure" | src/components/Features.jsx:25 | src/data/features.js (`features[1]`, `features[2]`) | same as [4.2] | same structure as [4.2]; animate as ~A2#2, ~A2#3 |
| [4.5] | button group | - | src/components/Features.jsx:3 | - | - |  |
| [4.5a] | button (outline) | "See all features →" | src/components/Features.jsx:3 | links to /features | `.btn-outline` |  |

## 2. Animations and scroll effects

### 2.1 Scroll timeline
```
┌─ SCROLL TIMELINE · page / ───────────────────────────────────────────────┐
│ scroll   what is on screen / what happens                     tag        │
│ ──────   ───────────────────────────────────────────────────  ─────      │
│  0%  ─┬─ [1] Navbar sticky, [2] Hero visible (no animation)              │
│       │                                                                  │
│ 40%  ─┼─ [4] enters view (20% visible)                         ~A1 ~A2   │
│       │   header fades up, then 3 cards stagger in (0.1s)                │
│       │                                                                  │
│ 100% ─┴─ end of page                                                     │
└──────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Animations table
| Tag | Target IDs | Trigger | Effect | From -> To | Duration / delay / easing | Order | Replays? | File | Library |
|---|---|---|---|---|---|---|---|---|---|
| ~A1 | [4.1] | in-view | fade up | opacity 0, y 24 -> opacity 1, y 0 | 0.6s / 0s / easeOut | - | no | src/components/Features.jsx:10 | framer-motion |
| ~A2 | [4.2], [4.3], [4.4] | in-view (20% visible) | cards stagger in | opacity 0, y 40 -> opacity 1, y 0 | (default) / +0.1s each | #1 [4.2], #2 [4.3], #3 [4.4] | no | src/components/Features.jsx:22 | framer-motion |

## 3. Shared components
| Component | File | Used in (IDs) | Variants / props that matter |
|---|---|---|---|
| Icon | src/components/Icon.jsx:1 | [4.2a] and the same icon in [4.3], [4.4] | `name`: bolt / sync / lock |

## 4. Assets
| Asset | Path | Size | Used in (IDs) | Notes |
|---|---|---|---|---|
| hero.png | public/hero.png | 1x1 placeholder | [2.2] | real image would be larger |

## 5. Notes and unknowns
- Navbar and LogoStrip are listed in the table but not drawn in detail (simple).
- Colours and fonts come from Tailwind defaults and global CSS, which this example does not include.
- Mobile layout was not mapped.

## 6. Change log
| Date | Change | IDs affected |
|---|---|---|
| 2026-12-02 | first version | all |
