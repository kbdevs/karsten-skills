# Karsten UI Defaults

Use these defaults for working tools and operational dashboards. A consumer product with a brand system follows its own palette and theme.

## Visual Language

- Default to dark mode for Karsten operational tools.
- Use a warm near-black base, warm off-white primary text, restrained gray hierarchy, and low-opacity neutral separators.
- Keep the interface grayscale except for semantic severity, destructive, success, warning, and meaningful status colors.
- Use a hover state that stands out against the current fill. Darkening a lighter control may work better than lightening it.
- Use a restrained accessible focus treatment integrated with the surface; avoid a harsh white flash or oversized ring.
- Prefer flat, quiet operational surfaces over glassmorphism, loud gradients, glow, and ornamental texture.
- Use real product output, reports, transcript lines, cards, rows, boards, and screenshots as the visual interest.

## Text and Chrome

- Show only text needed to understand state, choose, act, prevent error, or recover.
- Do not add eyebrow copy, decorative microcopy, status dots, redundant subtitles, or explanatory headings around obvious controls.
- Keep labels short and natural. Avoid uppercase except for small categorical labels such as severity.
- Keep navigation, headers, and toolbars visually quiet so content dominates.
- Use product or company names as text when a decorative icon adds no value.

## Components

- Use shadcn or Radix for behavior and accessibility, then remove generic styling and adapt the component to the product system.
- Keep repeated buttons consistent in height, font size, padding, radius, hover direction, and icon sizing.
- Place a primary send or submit action below a large textarea as a wide button when side-by-side placement produces awkward height or balance.
- Keep count badges content-sized so large values do not clip.
- Use predictable metadata rows in operational cards: label on one side, value on the other, equal vertical rhythm.
- Keep destructive actions clear but visually subordinate until needed.
- Do not let cards, modals, or long content escape their container or column.
- Prefer auto-sizing from content and layout constraints over arbitrary fixed dimensions.

## Data and Workflow

- Make newly created work appear immediately after success; do not wait for the next polling interval.
- Show the true total for a queue, initially load a reasonable page, and progressively load more as the user scrolls.
- Add fuzzy search to every large operational queue rather than only the busiest column.
- Never present a hard display limit as though it were the complete dataset.
- Keep background synchronization automatic and quiet. Show last-updated information only when it helps users judge freshness.
- Use one human-review surface for approve/discard decisions and optimize repeated triage for keyboard use when appropriate.

## Live Output

- Show useful output directly without wrapper labels such as “Latest output” or “Auto-updating” when the content is self-explanatory.
- Preserve the user's scroll position during updates.
- Follow new output only while the user is already near the bottom.
- When scrolled up, show a small return-to-bottom control placed near the content edge without covering important text.
- Keep command input and special keys in the live interaction surface; do not duplicate them in a general settings tab.

## Density and Spacing

- Prefer compact density with clear rhythm over oversized cards and excessive padding.
- Use equal spacing between repeated rows, dividers, headings, controls, and card edges.
- Fix optical alignment when icons, text baselines, or action buttons appear vertically off-center.
- Allow blank space to remain blank when it improves hierarchy.

## Verification

- Test the longest realistic content and counts, not only demo-length values.
- Test loading, empty, error, overflow, hover, focus, press, keyboard, live-update, and progressive-loading states.
- Verify in the browser the user requested. Do not silently substitute a different browser surface.
