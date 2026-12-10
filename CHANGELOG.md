# Changelog

## 1.3.0

Light variant only.

- Section dividers move from Veeva Orange to Sunset Red (`#db6015`). At 1px,
  Veeva Orange disappeared against the deeper sidebar.

## 1.2.0

Light variant only.

- Title bar is Veeva Orange (`#f7981d`) with Midnight Indigo text (6.0:1),
  matching the status bar.
- Sidebar deepens to `#f5c07a`. Sidebar title, git decoration, warning, and
  filter-match colors deepened again to hold 5:1 or better on it.

## 1.1.0

Light variant only; dark renders as before.

- Activity bar is Midnight Indigo (`#1b2f54`) with white active icons and
  Slate Gray inactive icons (5.4:1).
- Explorer sidebar steps up to a richer orange (`#f8dcb4`); tab strip and
  title bar keep the previous tint; terminal panel matches the editor.
- Veeva Orange (`#f7981d`) dividers between every section: activity bar,
  sidebar and its sections, editor groups, tab strip, panel, title bar.
- List selection and hover use indigo tints, which stay visible on orange.
- Git decoration and sidebar title colors deepened to hold 5:1 on the
  richer sidebar.

## 1.0.0

- Initial release: Veeva Code Dark and Veeva Code Light.
- Workbench, TextMate, and semantic token colors generated from one palette
  definition in `build.py`, with a WCAG contrast audit on every build.
- Claude Code user messages render teal in both variants via the `input.*`
  colors; agent replies stay in the base text color.
