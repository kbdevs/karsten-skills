# Emil Kowalski’s UI library

Choose the row that matches the current task. Read the linked skill and use its method. Open companion files when the method calls for them. Resolve relative links from the file you are reading. A slash command in a guide refers to the corresponding row here.

Follow the user’s brief, the product’s conventions and Karsten’s defaults in that order. Use the examples as starting points. Keep the scope, tools and output format of the current task. A local fix does not require a site audit. Use test data for experiments. Keep review work read-only unless the user also requests changes. Save new project rules only when the user asks to keep them.

## Plan and build

| When you need to | Read | Apply it to |
|---|---|---|
| Polish a screen or component | [emil-design-eng](emil/skills/emil-design-eng/SKILL.md) | Check hierarchy, alignment, surfaces, press feedback and interaction frequency. |
| Research a specific UI decision | [ui-research](emil/skills/ui-research/SKILL.md) | Use the actual controls in comparable products. Distinguish measured behavior from estimates. |
| Compare working variants | [prototype](emil/skills/prototype/SKILL.md) | Use the [picker](emil/skills/prototype/PICKER.md) to switch between versions with the same content. Preserve the chosen version. |
| Select a component or library | [pick-ui-library](emil/skills/pick-ui-library/SKILL.md) | Check existing dependencies and primitives before adding one. |
| Build or fix Sonner toasts | [ask-sonner](emil/skills/ask-sonner/SKILL.md) | Check the [API](emil/skills/ask-sonner/API.md) for loading, updates, dismissal and accessible actions. |
| Recommend an Emil workflow | [ask-emil](emil/skills/ask-emil/SKILL.md) | Explain which guide to use first and why. |
| Retain design corrections | [learn-taste](emil/skills/learn-taste/SKILL.md) | Separate explicit decisions from inferences and keep project choices local. |

## Interaction and platform

| When you need to | Read | Apply it to |
|---|---|---|
| Build a web transition | [animate](emil/skills/animate/SKILL.md) | Decide if movement helps. Use the [web recipes](emil/skills/animate/RECIPES.md) for entry, exit and reversal. |
| Coordinate several moving parts | [choreograph](emil/skills/choreograph/SKILL.md) | Choose what leads, overlaps or stays still. Check the [sequence recipes](emil/skills/choreograph/RECIPES.md). |
| Implement drag, swipe or snap | [gestures](emil/skills/gestures/SKILL.md) | Track the finger, carry release velocity and let the user take control again. |
| Explain or name an effect | [animation-vocabulary](emil/skills/animation-vocabulary/SKILL.md) | Identify the motion in a description or reference clip. |
| Design Apple-style interactions | [apple-design](emil/skills/apple-design/SKILL.md) | Preserve spatial continuity, momentum and the connection to the source control. |
| Improve a website on a phone | [mobile-native](emil/skills/mobile-native/SKILL.md) | Test viewport changes, safe areas, focus zoom, tap response and hover. |
| Animate React Native or Expo | [animate-expo](emil/skills/animate-expo/SKILL.md) | Use the [native recipes](emil/skills/animate-expo/RECIPES.md) for gestures, haptics and transitions on the UI thread. |
| Implement native Apple UI in Swift | [write-swift](emil/skills/write-swift/SKILL.md) | Check state ownership, isolation, cancellation and concurrency against the project’s Swift version. |

## Test and refine

| When you need to | Read | Apply it to |
|---|---|---|
| Stress a data-driven view | [break-ui](emil/skills/break-ui/SKILL.md) | Use the [data catalog](emil/skills/break-ui/CATALOG.md) to test empty, long, missing, multilingual and extreme values. |
| Fix content that moves during load or input | [fix-layout-shift](emil/skills/fix-layout-shift/SKILL.md) | Trace the first change in geometry using the [cause catalog](emil/skills/fix-layout-shift/CATALOG.md). Retest under the same delay. |
| Fix a mid-transition jump or ignored input | [interrupt-ui](emil/skills/interrupt-ui/SKILL.md) | Reverse the action halfway through. Check visual continuity and final state. |
| Fix dropped frames | [animation-performance](emil/skills/animation-performance/SKILL.md) | Profile the slow path. Compare frame times after the fix. |
| Review specific motion | [review-animations](emil/skills/review-animations/SKILL.md) | Read the [standards](emil/skills/review-animations/STANDARDS.md) before judging timing, origin, interruption or accessibility. |
| Audit motion across a product | [improve-animations](emil/skills/improve-animations/SKILL.md) | Use the [audit](emil/skills/improve-animations/AUDIT.md) to rank findings and the [plan template](emil/skills/improve-animations/PLAN-TEMPLATE.md) for requested plans. |
| Find where motion can help | [find-animation-opportunities](emil/skills/find-animation-opportunities/SKILL.md) | Identify a state change that users miss and explain how motion would clarify it. |
| Reduce unnecessary motion | [remove-animations](emil/skills/remove-animations/SKILL.md) | Check repeated actions and keyboard paths first. Preserve useful feedback. |

Use the [UI cheat sheet](emil/ui-cheatsheet.md) and [performance cheat sheet](emil/performance-cheatsheet.md) for quick checks. For a dashboard, start with component craft and test changing values with `break-ui`. Add `fix-layout-shift` if the controls move. For a swipeable Expo sheet, start with `animate-expo` and test a reversal with `interrupt-ui`. Skip UI guides for unrelated film, audio and 3D work.

The complete library comes from [Emil Kowalski’s skills at 82d613b](https://github.com/emilkowalski/skills/tree/82d613b20ae1ef6e8c1951232d8f8edabf784f95) under the [MIT license](emil/LICENSE). It updates with Karsten Taste. No separate installation is required.
