# Content Austerity

Run this audit before adding decoration and again after implementation. For the reasoning behind it, see Jakub Krehel’s [Less is more, more or less](https://jakub.kr/writing/less-is-more).

## The Job Test

Require every visible element to perform at least one job:

1. Orient the user.
2. Enable an action.
3. Communicate meaningful system state.
4. Prevent or explain an error.
5. Expose content the user came to inspect.

Remove an element when its job cannot be named. “It looks empty without it,” “dashboards usually have one,” and “it adds polish” are not jobs.

## Removal Rules

- Remove copy that repeats information already communicated by position, selection, component type, or surrounding context.
- Remove eyebrow labels above headings.
- Remove section headings when the contained controls or content already identify the section.
- Remove helper sentences around self-explanatory forms and single-action screens.
- Remove decorative status dots when a clear status label already exists.
- Remove “Live,” “Latest output,” “Auto-updating,” “Last capture,” or equivalent chrome when the changing content already demonstrates that behavior and the timestamp is not decision-relevant.
- Remove generic labels such as “Run control,” “Private enrollment,” “Advanced,” or “General” when they merely describe the container instead of helping the user act.
- Remove icons beside brand or product names unless the mark is meaningful and requested.
- Remove dividers that do not separate distinct groups; use spacing first.
- Remove badges that repeat a nearby count, state, or category.
- Remove subtitles that restate button labels, field labels, headings, or obvious workflow state.
- Remove empty cards, placeholder graphics, ornamental gradients, and texture that compete with the product state.

## Consolidation Rules

- Communicate one state once, in the location where the user makes a decision.
- Combine related metadata into a predictable row instead of scattering chips around a card.
- Prefer one canonical interaction surface over duplicated controls in multiple tabs or sections.
- Prefer one clear primary action over several equivalent buttons.
- Keep the full value accessible when truncating important content.

## Icons

Use an icon only when it materially improves recognition, scanning, direction, or action comprehension. Remove it when the text is already unambiguous. Consider an icon-only control only when the symbol is universal and it retains an accessible name and adequate hit area.

## Empty Space

Allow a surface to be visually quiet. Do not fill negative space with copy or controls. Use spacing to establish hierarchy and grouping before introducing boxes, borders, or labels.

## Exceptions

Do not remove:

- accessible names, descriptions, or error association required by assistive technology;
- destructive-action warnings that prevent loss;
- security, privacy, permission, or billing information needed for informed consent;
- state needed to understand whether work is saved, queued, blocked, failed, or complete;
- recovery guidance when the next action is not obvious.

Keep required accessibility text visually hidden when it does not need to be visible.

## Final Pass

Read every visible string aloud. Delete it if the interface remains equally understandable and safe without it. Then inspect every icon, badge, divider, shadow, and container using the same standard.
