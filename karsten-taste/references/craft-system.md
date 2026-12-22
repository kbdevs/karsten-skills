# Craft System

Use these checks alongside the [bundled Emil guide for the task](emil.md). The product’s requirements and Karsten’s explicit corrections take priority.

## Typography

- Match the project's styling system; do not introduce a second styling method for a type fix.
- Use a small semantic type scale and few weights. Avoid one-off font sizes.
- Preserve heading order. Keep headings near `1.1` line-height and body copy near `1.5–1.6`.
- Use slightly negative tracking for large headings and modest positive tracking for small uppercase categorical labels.
- Use `text-wrap: balance` for short headings and `text-wrap: pretty` for descriptions.
- Cap long-form measure around 60–75 characters.
- Use `font-variant-numeric: tabular-nums` for counts, runtimes, prices, timers, and changing values.
- Keep full important content reachable when truncating.
- Write copy in natural case and style presentation with CSS.
- Keep ordinary UI copy at 14px or larger when practical, captions at 13px, and rarely go below 12px.
- Keep inputs at 16px or larger on mobile to avoid iOS zoom.
- Apply font smoothing once at the root and disable fake font synthesis when managing web fonts.

## Color

- For new or intentionally revised color systems, define tokens in OKLCH.
- Build neutral hierarchy primarily with lightness. Keep operational chrome near grayscale.
- Reserve chromatic color for semantic information: severity, destructive actions, success, warning, and meaningful state.
- Verify foreground/background contrast with APCA or WCAG. Target at least WCAG AA and stronger contrast for body text when possible.
- Fix contrast by adjusting OKLCH lightness before changing hue or chroma.
- Check gamut before shipping high-chroma colors and provide an sRGB-safe result.
- Respect an established project token system; do not perform an unrelated palette migration during a small fix.

## Surfaces and Controls

- Make nested radii concentric: outer radius equals inner radius plus the padding between them.
- Align asymmetric icons optically rather than trusting geometric centering.
- Prefer subtle shadow rings for component depth and retain borders for layout dividers and accessible form outlines.
- Use pure white at low alpha for dark image outlines and pure black at low alpha for light image outlines.
- Maintain at least 40×40px desktop hit areas and 44×44px touch hit areas without overlap.
- Keep repeated components on shared spacing, size, radius, and alignment axes.
- Use content-sized badges with tabular numbers; do not assume a two-digit count.
- Constrain cards and overlays to their container. Test long titles, URLs, IDs, and large datasets for overflow.

## Generic UI Cleanup

Use the [Uizze AI UI Slop guide](https://uizze.com/ai-ui-slop) to review one affected screen before changing it. Count specific issues in the rendered screen. Look for decorative gradients or blur, competing accent colors, mixed neutral tones, inconsistent radii, emoji in controls, multiple labels for the same action, and missing states.

Fix the shared token, component, or label when it causes the issue. Use the product's accent and icon set. Exercise loading, empty, error, and retry states where applicable. Review the same screen after the changes.

## Motion and Interaction

Use [Emil Design Engineering](emil/skills/emil-design-eng/SKILL.md) for general interaction design. For a motion review, use [Review Animations](emil/skills/review-animations/SKILL.md) and its [standards](emil/skills/review-animations/STANDARDS.md). Before animating, identify what the motion communicates and how often users will see it. Check that rapid repeat actions can interrupt a transition and reach the correct state.

- Do not animate keyboard-initiated or extremely frequent actions.
- Keep ordinary UI motion under 300ms; use 100–160ms for press feedback and roughly 150–250ms for popovers and selects.
- Use strong ease-out for entry/exit, ease-in-out for on-screen movement, ease for color hover, and linear only for constant motion.
- Never use `ease-in` for UI entry.
- Prefer interruptible CSS transitions over keyframes for rapidly changing state.
- Specify transition properties; never use `transition: all`.
- Animate transform and opacity when possible. Use `will-change` only after observing stutter and only for compositable properties.
- Never enter from `scale(0)`. Start near `scale(0.95)` with opacity when scale is appropriate.
- Use `scale(0.96)` for press feedback when the control is not too frequent or motion-sensitive.
- Make popovers originate from their trigger and keep centered modals centered.
- Skip decorative animation on initial page load.
- Gate hover motion behind `(hover: hover) and (pointer: fine)`.
- Respect `prefers-reduced-motion`; preserve useful opacity or color feedback while removing unnecessary movement.

## Live and Asynchronous State

- Acknowledge actions immediately with optimistic local state when safe, then reconcile with the server.
- Preserve scroll position when live content updates. Follow the bottom only while the user is already near it.
- When the user scrolls away from the bottom, expose a small return control without moving their viewport.
- Preserve focus, selection, unfinished input, open dialogs, and expanded state across refreshes.
- Avoid layout shift in counters, loaders, images, and asynchronously appearing controls.

## Web Verification

Use the relevant [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/references/command.md) for the changed interface. Consult the full guidelines for a requested audit.

- Use native links for navigation and buttons for actions. Give icon-only controls accessible names and preserve visible keyboard focus.
- Give each field a label. Test keyboard submission and move focus to the first invalid field when submission fails.
- Reserve space for images. Load below-the-fold images lazily and prioritize the main image when it affects the first render.
- Put shareable state such as filters, tabs, and pagination in the URL when users need to reopen or share that view. Check browser Back and Forward.

## Review Format

Report UI changes in a Markdown table with `Before`, `After`, and `Why` columns. Include every material change and cite the component or property when it is not obvious.
