# Changelog

## 1.7.0

Dark:
- Activity bar is Midnight Indigo (`#1b2f54`), matching the light variant,
  with white active icons and Slate Gray inactive icons (5.4:1).

## 1.6.0

Dark:
- Claude Code user messages pop against slate: fill lifted from `#2a1c0c` to
  `#4a2f10` (now lighter than the editor instead of level with it), text
  lightened to `#ffb454` (7.0:1), border full-strength Veeva Orange.

## 1.5.0

Dark:
- Base moves from navy to slate: editor `#1c2230` (Dawn Gray, darkened),
  sidebars one step lighter at `#222939` instead of darker.
- Popups, hovers, dividers, and current line retuned to the slate base.
- Secondary text lifted to `#a0a2a6`, error red to `#ff6b6b`, and selection
  opacity lowered so orange keywords stay readable inside it.

## 1.4.0

Light:
- Surfaces swapped: the editor (and Claude Code chat) is the deep orange
  `#f5c07a`; the explorer and terminal panel are the light tint `#fdf4e8`.
- Dividers back to Veeva Orange (`#f7981d`).
- Every syntax color deepened to hold 5:1 on the deep editor, including on the
  current-line highlight and inside selections. Cursor is Midnight Indigo;
  find matches are cream boxes; current line is a lighter band.

Dark:
- Claude Code user messages are Veeva Orange on amber (`#f7981d` on
  `#2a1c0c`, 7.5:1) instead of teal.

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
