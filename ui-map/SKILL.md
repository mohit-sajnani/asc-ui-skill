---
name: ui-map
description: Reads a frontend codebase and writes UI_MAP.md - ASCII drawings of the screen layout (landing pages, hero sections, images, text, cards, modals, mobile) plus detailed tables that link every box to its real component file, asset and style. Use this whenever the user wants to "map", "visualize", "sketch" or "understand" a UI from code, asks for an ASCII/wireframe/layout of their app, or asks you to change a UI element in a project that has no UI_MAP.md yet. Also use it to read and update an existing UI_MAP.md before editing UI code. Trigger even if the user does not say "ASCII" - any request like "which component is the top-right card?" or "show me how this page is laid out" counts.
---

# UI Map

Turn frontend code into a **UI_MAP.md**: ASCII drawings the human can read, and detailed tables that Claude can follow to the exact file, asset and style.

**The tables are the source of truth. The drawing is only a view of them.** If they disagree, the tables (and the code) win.

## When to use

- Making a map: user asks to map/visualize/sketch a UI, or you are about to edit a UI project and no `UI_MAP.md` exists.
- Using a map: a `UI_MAP.md` exists and the user says things like "move the button in the top card". Read the map first.

## Part A - Making the map

### 1. Find the app's shape
- Detect the framework from `package.json` / file types (React, Next, Vue, Svelte, Angular, plain HTML, Flutter, Android XML, etc.).
- Find entry points: `App.*`, `main.*`, `index.html`, route files, `pages/`, `app/`, router config.
- List the screens (routes or pages). One map section per screen.
- If there are more than ~5 screens, ask the user which to map first. Do not map everything blindly.

### 2. Build the component tree (read the code, do not guess)
For each screen, open the screen file and follow its imports downward.
- Keep only **meaningful** components: layout blocks, cards, tables, forms, nav, modals, charts. Skip tiny wrappers and plain `div`s.
- Note for each: name, file path, line number of its definition, and the parent.
- Note **conditional** parts (`{open && <Modal/>}`, tabs, `v-if`, route switches) and **repeated** parts (`.map()` lists).
- Note the CSS layout hint (flex row/column, grid, sidebar, sticky header) - it decides how you draw.

### 3. Collect the details for each element
For every meaningful element, find these in the code (do not guess):
- **Content:** the real first words of headings and button labels (from JSX, a content file, or i18n JSON).
- **Assets:** image `src`, `next/image`, CSS `background-image`, video sources, icon names. Note the file path and size if known.
- **Layout:** grid/flex classes, columns, gap, padding, sticky/fixed/absolute, z-index. Tailwind classes and CSS modules both count.
- **Style source:** where the look comes from (class names, CSS file, styled component).
- **Behaviour:** click handlers, carousels, accordions, tabs.
- **Animations:** search for the words listed in `references/ascii-conventions.md` section 8.11 (framer-motion, GSAP ScrollTrigger, AOS, keyframes, IntersectionObserver...). For each one note the trigger, effect, from/to values, duration, delay, easing, stagger order, whether it replays, and file:line. Never guess these numbers.
- **Responsive:** breakpoint classes (`md:`, `lg:`) or media queries that change the layout.

### 4. Pick the states to draw
Always draw the **default state**. Then add one drawing for each state that really changes the layout: modal/drawer open, tab or accordion open, empty or error state, mobile view. Do not draw every possible state - 3 to 5 per page is enough.

### 5. Draw it, two levels
Read `references/ascii-conventions.md` first. It has the symbol set (images, headings, body text, buttons, icons), the border styles (normal, floating, overlay), the ID and tag rules, ready examples (split hero, background hero, a section with 3 cards and text inside each card, zig-zag rows, pricing, FAQ, modal, mobile), and section 8 on animations: how to mark them with `~A` tags and which drawing to use for scroll timelines, pinned sections, parallax, carousels, hover states and count-ups.
1. One **overview** drawing of the whole page (one box per section).
2. One **detailed drawing** per section that has real structure.
Quote real headings and button labels in the drawing so the human can match it to the screen.
If the page has scroll effects, also draw the **scroll timeline** and any special drawings (pinned frames, parallax layers, carousel strip, hover before/after) from section 8.

### 6. Write the tables
Use `references/template.md`. Every ID in a drawing gets a table row with: type, content, file:line, asset or data source, style source, and notes. Every `~A` tag gets a row in the animations table (trigger, effect, from -> to, timing, order, file:line, library). Also fill in shared components, styles and assets.

### 7. Save as UI_MAP.md in the project root
Follow the template's section order. Fill in the header (framework, date, git commit, pages mapped and not mapped). Remove template sections that do not apply, but keep "Notes and unknowns".

### 8. Verify before you finish
Run the script that sits in this skill's own `scripts/` folder (needs Python 3, no extra packages). Use the real path of this skill, for example `~/.claude/skills/ui-map/` for a personal skill or `.claude/skills/ui-map/` inside a project:
```
python3 <skill-folder>/scripts/verify_map.py UI_MAP.md --root .
```
It checks that every file in the tables exists, line numbers are inside the file, every ID in a drawing has a table row, and every `~A` animation tag has a row in the animations table. Fix every PROBLEM. Look at each warning (an ID in a table but not drawn, or an asset path it could not find) and fix it or explain it in Notes.

The script cannot check that a drawing matches what the page really looks like. Do a last read-through yourself: do the quoted headings, the order of sections, and the columns match the code?

Then tell the user: what you mapped, what you skipped, and what you were unsure about.

## Part B - Using an existing map to edit

1. Read `UI_MAP.md` first, before opening any code.
2. Match the user's words to a box in the drawing (use the quoted headings and button labels), then take its ID.
3. If two boxes could match, ask the user which one ("the card at [4] or the one at [7]?"). Never guess.
4. Open only the file from the table row, go to the line, and make the change. If the change is about looks, check the row's "Style source"; if it is about an image or text, check "Asset or data source".
5. For animation changes ("make the cards appear one by one"), find the `~A` tag in the drawing, then use its row in the animations table for the file, line and library.
6. **Update the map in the same task** if your edit adds, removes, moves or renames a component, or changes the layout. Update the drawing, the table rows, and the header date, and add a line to the change log. Keep old IDs; add new IDs at the end of the section.
7. If a table path does not exist, the map is stale. Say so, then re-run Part A for that screen only.

## Rules
- Never put a component in a table that you did not open in the code.
- Never invent line numbers. If unsure, leave the line off.
- Keep the map small. A map that is too big to read is not useful.
- If the code is too dynamic to draw honestly (for example, layout built from a database), say so and describe it in words instead of drawing a false picture.
