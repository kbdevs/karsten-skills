## Native apps, widgets and direct manipulation

- Preserve the task across platforms. Use controls suited to the input device. In one example, the phone used a tactile aperture ring with edge fades, previews and haptics. The Mac used sliders on the left with the image on the right.
- Keep the selected item in view. Let a user hold a photo to compare, then release to resume. A preview crop must match the saved crop. A fast flick must never revert to an earlier value.
- Restore the exact thread on return from another app. Test the software keyboard, safe areas, backgrounding, larger text and repeated taps. Confirm that the correct provider or product icon appears in each state.
- Test generated widgets with varied real requests and photos. Compare them in the actual host, with live updates and actions. For paywalls, match the selected design across light and dark themes, real prices, localized text and loading. Compare source and implementation side by side.

## Interaction and motion

- Use [Emil Kowalski’s](https://animations.dev/) frequency test. Keyboard commands and repeated navigation should respond immediately. Let a press acknowledge input. A popover should start at its trigger. A drag should track the pointer, carry release velocity and settle without jumping.
- Keep the current craft guide’s short timing ranges as starting values for controls. Respect reduced motion. Test a reversal halfway through and watch for missed frames under load. Inspect at normal speed first, then slow down to find the cause.
- Distinguish continuous motion from a change of idea. A continuous camera move must preserve direction and speed. A new idea in an explainer often needs a clean cut. Avoid fading every transition. A music beat alone does not justify a shake.
