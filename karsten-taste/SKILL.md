---
name: karsten-taste
description: Design, build and review frontend UI, websites, mobile apps, macOS DMG installer windows, dashboards, graphics, 3D scenes, product videos and launch videos with Karsten’s taste. Use Riley Hennigh’s Better Microcopy and Batuhan Karasakal’s UX Writing for interface copy and Emil Kowalski’s skills for UI research, prototyping, interactions, animation, gestures and testing. Also use for visual direction, references, sound for picture, critique and revisions.
---

# Karsten Taste

## Check for updates first

At the start of each use, run `python3 scripts/update.py` from the folder that contains this file. The helper checks the `karsten-taste` folder on `main` in [kbdevs/karsten-skills](https://github.com/kbdevs/karsten-skills). It uses Git with existing credentials and updates only a recognized, unmodified installation.

If updated, reread this file and any guides already loaded before you start the task. Run the check only once per use, including after a reload. If the check cannot run, the repository is unavailable or the local copy has edits, keep using the installed files. Preserve local edits. Never reset the user's project or ask for credentials just to run this check.

## Establish the brief

- Find what the person came to use or see. Name the first action, the result and what must stay visible. For a film or graphic, decide what someone should understand at a glance.
- Follow the latest explicit correction for that part. Preserve the approved version elsewhere. Then follow the product’s real workflow, platform, design system and assets. Use personal defaults where the brief leaves room. A reference or specialist guide cannot override an explicit choice.
- Inspect the current screen, components, tokens, interactions and responsive behavior. Use a supplied brief and assets when the task is isolated. Keep other contributors’ preferences separate from Karsten’s.
- For a specific fix, reproduce the defect and correct its cause. When direction is open, compare different flows, compositions or camera paths. To test one variable, keep the other inputs fixed. Label the options, show each in context and enlarge the finalists. Preserve the selected version before revising it.

## Design and implementation

1. Give the main subject room. A converter can start with one drop target. A report can start with findings. A dashboard may need dense rows for comparison. Set the reading order with type, alignment, spacing and scale before adding decoration.
2. Give every visible element a job. Use the real product, artwork, output or data. Remove repeated labels, duplicate progress indicators, generic cards and subtitles under obvious controls. Keep the units, scope, uncertainty and recovery actions people need.
3. Show progress where the action started. Keep the whole control clickable. Reserve space for changing values. Preserve drafts, selection, focus, filters and scroll during refreshes. Ignore stale responses. If filtering leaves the viewport empty, bring the first match into view.
4. Make the active dialog own input. An explicit selection or caret takes priority over hover. Support touch, keyboard and assistive technology. Keep important information available without hover or color.
5. Let frequent actions respond immediately. Use motion to show a change in state or position. A gesture or camera move must preserve direction and continuity. Test interruption, reversal and reduced motion.
6. Review the result in its final medium, at full size and in detail. Try the next action, then repeat it quickly. Fix the cause of a failure, render again and compare with the approved version.

## Choose the relevant guides

- **All UI work, including mobile and frontend.** Read `references/emil.md` and apply the matching bundled skill before you design, implement or review. Use `emil-design-eng` for general UI craft. For a specific problem, start with the specialist. Read only the files needed for the current decision. Use the bundled versions even if older copies are installed separately.
- **Screens and components.** Read `references/content-austerity.md` and `references/craft-system.md`. Audit each visible element. Use `references/karsten-ui-defaults.md` for operational tools and `references/expo-ai-design-principles.md` for broad critique.
- **Interface copy.** When writing or reviewing UI strings, read `references/better-microcopy/SKILL.md` to decide which words the screen needs, then `references/ux-writing/SKILL.md` to word them. Use the same term for the same thing across screens. Name the action on the button. Explain what failed and how to recover. Give an empty state one useful next step. Check the wording against the actual behavior.
- **Mobile and input.** Add `references/native-and-input.md` for gestures, native apps, widgets and cross-platform behavior. Choose the Emil guide for the actual platform.
- **Dashboards and reports.** Read `references/data-graphics.md` for charts, interactive data and published figures. Follow the product’s chart guidance.
- **Marketing and art.** Read `references/brand-and-art.md` for public pages, editorial design, branding, photography and illustration.
- **3D and video.** Read `references/3d.md` for scenes and simulations and `references/film-and-sound.md` for demos, editing, music and sound. Use both for a rendered product film.
- **Open design questions.** Use `references/inspiration-sources.md` and `examples/decisions.md`. For macOS installer windows, start with Pretty DMG. Look at the relevant screen or shot. Record the behavior or visual choice worth adapting and how to test it. Skip reference research for routine corrections.

Optional separate skills include `better-ui` for component polish, `better-typography` for type and `better-colors` for palettes. If a tool is absent, use the guidance here. Report only what you inspected.

## Launch videos

When the task is a launch video, make ten unless Karsten names another number. Each one copies the format of a different film on [lowkey.so](https://lowkey.so), with the product’s own idea, pictures, words and sound. Learn the product, pick ten formats from the whole gallery, study each original frame by frame, storyboard, then build. Read `references/launch-videos.md` first. It has the full plan, what makes these films good and what missed before.

## Verify and deliver

For UI, use the requested browser or device. Test loading, empty, error, retry, overflow, hover, focus, keyboard, live updates and responsive layouts where applicable. Include the longest realistic content. Show a screenshot of the result and summarize material UI changes in a Before / After / Why table.

For motion or sound, play the complete export and provide playable proof when possible. State any limits on verification. Use `checks/review.md` for examples of passing results. Keep private evidence with its project.
