# Inspiration Sources

Use these sources when a task needs visual direction, component ideas, layout inspiration, or anti-generic frontend taste.

## 21st.dev

URL: https://21st.dev

Use as a live component and template inspiration source. Its own metadata describes it as a registry of hand-crafted React components and templates for avoiding bland AI-average UI.

How to use it:

- Search for the closest component family: dashboard, sidebar, editor, command menu, pricing, table, kanban, timeline, upload flow, auth, settings, chart, or landing section.
- Borrow composition, density, states, motion ideas, and component anatomy.
- Adapt to the current repo's design tokens and component system.
- Do not paste third-party code blindly. Check licensing, dependencies, accessibility, and fit before using implementation details.
- Prefer component ideas that solve a workflow problem, not just visually loud snippets.

## Karsten's Taste board

Use [Taste](https://taste.karstenpalmer.com/) to see the screenshots Karsten saved. Drag the board to pan. Select a screenshot to zoom in. Use the arrow keys to move between screenshots.

To find a specific source, read [the snapshot list](https://taste.karstenpalmer.com/api/snapshots). Each item in `snapshots` includes the page title, source URL, capture time, and image paths. Resolve `images.q540` for a preview or `images.full` for detail against `https://taste.karstenpalmer.com`.

Pattern language to extract:

- Screenshot-forward surfaces: show real UI artifacts prominently.
- Dense but calm bento grids: mixed tile sizes, strong rhythm, enough gap to avoid clutter.
- Dark editorial base: near-black background, warm off-white text, low-opacity lines.
- Understated controls: pill nav, small icon actions, hover-revealed affordances.
- Restrained motion: short transitions, subtle transform/opacity, no noisy decoration.
- Full-viewport spatial feel: boards, canvases, draggable planes, or large panels can feel more premium than stacked cards.

Use it when:

- Building portfolios, design boards, inspiration tools, visual indexes, galleries, or product showcases.
- A UI needs to feel more curated, spatial, or editorial.
- The task asks for "Karsten taste" or "taste board" direction.

Avoid:

- Literal cloning for unrelated SaaS workflows.
- Dark bento layouts when the product context calls for dense operational clarity.
- Placeholder imagery where real product state or data should be shown.

## ThinkUI

Use [ThinkUI](https://thinkui.xyz/) to find real screens, flows, components, fonts, and icons when the product has no suitable precedent. Search for the same task and platform. Keep a link to the reference and identify the interaction or layout choice it informs. Use its MCP service when it is already available.

## Pretty DMG

Use [Pretty DMG](https://prettydmg.com/) for macOS disk image installer windows. Browse the gallery or filter `windows` in the [live index](https://prettydmg.com/dmgs.json) by `layout`, `style`, `tone` and `arrow`. Inspect the screenshot at `image.url` and cite the entry’s `page`.

Match the install action first. [Granola](https://prettydmg.com/dmg/granola) uses a short instruction and a curved arrow between two icons. [Helium](https://prettydmg.com/dmg/helium) stacks the icons and uses downward chevrons. Choose a direction that fits the window and use the app’s own artwork.

For drag-to-install, keep the app and Applications shortcut as real Finder items. Leave room for both labels. Open the finished DMG in Finder at its default size and check that the artwork points to the target, the labels remain legible and neither item requires scrolling.

## Taste Skill

Use [Leonxlnx's Taste Skill](https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md) when the direction of a marketing page is open. Match the layout, imagery, and density to the business. Show the actual product when it helps explain the offer. On the first screen, make the main claim and action easy to find. Keep content edges aligned across sections. Use expressive effects only when they suit the subject and preserve legibility.

## Source decisions

Prefer the product’s own references and previously selected examples. Use [Mobbin](https://mobbin.com/) for matching flows and sequences, ThinkUI for screen hierarchy, and 21st.dev for component anatomy. For filmed launches use [Lowkey](https://lowkey.so/) and Apple product films. Study the timing and product reveal. For demos study cursor motion in Screen Studio or Recordly. For teaching, examine the diagram and narration in 3Blue1Brown, Nickita or ByCloud. Only claim to have viewed what you actually inspected. Keep a brief note of the source, useful behavior, relevant frame or time, the difference in this product and how to test it. Observe licenses. Avoid importing a full template or copying a reference without understanding what it solves.
