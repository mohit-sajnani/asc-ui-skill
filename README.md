# ui-map

A skill for Claude that reads your frontend code and writes **`UI_MAP.md`**: an ASCII drawing of each page, plus tables that link every box in the drawing to the real file, line, image and style behind it.

**Why?** When you say "make the button in the top-right card bigger", Claude has to guess which component you mean. With a map, you and Claude point at the same box (`[4.2d]`), and Claude opens the right file on the first try. You can also check the layout without reading code.

> **Status: v0.1, experimental.** It is built for landing pages and marketing sites first. It has been tested on the small example in `examples/` and has not been tried on many real projects yet. Please open an issue if a map comes out wrong.

## What a map looks like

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

and for every `[ID]` there is a table row:

| ID | Type | Content | File | Asset or data source | Style source | Notes |
|---|---|---|---|---|---|---|
| [4.2b] | heading H3 | "Fast setup" | src/components/Features.jsx:31 | src/data/features.js (`title`) | - | |
| [4.2d] | link | "Learn more →" | src/components/Features.jsx:33 | - | - | |

Full example: [`examples/sample-landing/UI_MAP.md`](examples/sample-landing/UI_MAP.md).

## What it can draw
- Landing-page sections: navbar, split hero, hero with background image, logo strip, card grids, zig-zag rows, stats, testimonials, pricing, FAQ, CTA banner, footer
- Real text in quotes, images with file names, buttons, icons, ratings, badges
- Three border styles: normal, floating (dashed), overlay such as modals (double)
- States: modal open, hover, mobile, tabs
- **Animations and scroll effects**, using `~A` tags and a table: reveal and stagger, scroll timeline, pinned sections, parallax, carousels, hover, count-up, header that changes on scroll

Read the full drawing rules in [`ui-map/references/ascii-conventions.md`](ui-map/references/ascii-conventions.md).

## Install

### Claude Code
Personal skill (all your projects):
```bash
git clone https://github.com/mohit-sajnani/asc-ui-skill.git
cp -r ui-map-skill/ui-map ~/.claude/skills/
```
Project skill (one project only, you can commit it with the project):
```bash
mkdir -p .claude/skills
cp -r ui-map-skill/ui-map .claude/skills/
```
Then start Claude Code in your project. Check that the skill shows up in the skill list (as far as I know the folder names above are right for current Claude Code; if your version differs, check the Claude Code docs for the skills folder).

### Claude.ai
Zip the `ui-map` folder (or use the `.skill` file from Releases) and upload it in Settings, then Skills.

## How to use
Ask in plain words:
- "Make a UI map of this project."
- "Map the landing page (`/`), including the scroll animations."
- "Using UI_MAP.md, make the Pro pricing card bigger."
- "Using UI_MAP.md, make the three feature cards appear one by one."

After Claude edits the UI, it should update the map in the same task.

## Check a map
```bash
python3 ui-map/scripts/verify_map.py UI_MAP.md --root .
```
It needs Python 3 and nothing else. It checks that:
- every file and line in the tables exists
- every ID drawn in a picture has a table row
- every `~A` animation tag has a row in the animations table
- asset paths exist (warning only)

It **cannot** check that the drawing looks like the real page. That part needs a human look.

## What it cannot do
Please read this before you trust a map.

| Limit | What happens | What to do instead |
|---|---|---|
| **Colours, fonts, shadows, gradients, exact pixel sizes** | ASCII shows structure and rough proportions only. | These are written in the tables as class names and file names. Look at the real page for the look. |
| **3D** (Three.js, React Three Fiber, WebGL, Spline) | A 3D scene cannot be drawn. You only get one box for the canvas plus a description. Depth, models and camera moves are lost. | Describe the scene in the Notes section: objects, camera, lights, controls. |
| **Real motion** | Animations are described (trigger, effect, timing) and shown as key states, not played. | Check the animation in the browser. |
| **Moving a component from one section to another** | The map shows Claude where things are, but it does not do the move. The edit is Claude changing imports, JSX, props, context and CSS. Styles that depend on the old parent, animation order, and IDs can break. The skill has no special rules for moves yet. | Ask Claude to move it, then check the page. Ask Claude to update the map afterwards. |
| **Reordering, duplicating or deleting sections** | Same as above. | Same as above. |
| **Content that only exists when the page runs** | API or CMS data, logged-in views, A/B tests and feature flags cannot be seen from the code. They are drawn as one sample item and marked `(dynamic)`. | Map each state you care about as its own page or state. |
| **Layout decided by JavaScript** | Masonry grids, virtual lists, canvas charts and drag-and-drop boards cannot be drawn honestly. | Described in words in the Notes section. |
| **Third-party widgets** | Chat bubbles, embedded maps, payment forms and iframes are black boxes. | Drawn as one box with the vendor name. |
| **Staying up to date** | If you edit code by hand, the map does not change. A stale map can mislead Claude. | Ask Claude to refresh the map for the changed pages. Check the "Generated" date and commit in the header. |
| **Being right** | Claude reads the code and draws what it understands. It can misread something. The verify script only checks that files, lines, IDs and animation tags exist. It cannot check that the drawing matches the real page. | Look at the map next to the real page once. Report mistakes as issues. |
| **Big apps** | Dozens of pages in one map is too much to read. | Map one page at a time. |
| **Non-web UIs** | Flutter, Android XML, SwiftUI and desktop apps are not covered by the conventions yet. | Not supported in v0.1. |

If a map is not clearly better than just reading the component tree, you do not need this skill. It pays off on pages with many sections, images, cards, and scroll effects.

## Repo layout
```
ui-map/                   <- the skill (copy this folder)
  SKILL.md                <- instructions for Claude
  references/
    ascii-conventions.md  <- how to draw (symbols, borders, IDs, animations)
    template.md           <- the UI_MAP.md template
  scripts/verify_map.py   <- checker
examples/sample-landing/  <- a tiny React project + its UI_MAP.md
```

## Ideas for later
- Screenshot check with a headless browser, to compare the drawing with the real page
- "Which sections changed since the map was made" script using `git diff`
- Edit recipes: move, reorder, duplicate or delete a section and update the map
- Symbols for app UIs (data tables, charts, forms, sidebars)
- A simple 3D scene table (objects, camera, controls)
- Split big maps into one file per page

## Contributing
Issues and pull requests are welcome. If a map is wrong, please include the project type (React, Next, Vue...), what the map said, and what the code really does.

## License
MIT. See [LICENSE](LICENSE).
