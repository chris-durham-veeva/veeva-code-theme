# Veeva Code — VS Code Theme

Dark and light VS Code themes built from the Veeva Brand Guidelines palette,
leaning on Veeva Orange and tuned for readability. Every syntax color clears
5:1 contrast against its background (WCAG AA is 4.5:1). Internal use; the
Veeva name and palette belong to Veeva Systems.

## Variants

| | Dark | Light |
|---|---|---|
| Editor background | `#0f1726` (Midnight Indigo, darkened) | `#fdf4e8` (Veeva Orange, tinted) |
| Text | `#e6e8eb` · 14.6:1 | `#1b2f54` Midnight Indigo · 12.2:1 |
| Keywords | `#f7981d` Veeva Orange · 8.1:1 | `#a3480c` Veeva Orange, deepened · 5.5:1 |
| Strings | `#fdb913` Sunshine Yellow · 10.4:1 | `#7d5600` Sunshine Yellow, deepened · 6.0:1 |
| Numbers / constants | `#9eefed` Seafoam Green · 13.7:1 | `#8b3f8f` plum (off-brand) · 6.0:1 |
| Functions | `#93cae5` Oasis Blue · 10.1:1 | `#156690` Twilight Blue, deepened · 5.8:1 |
| Types | `#54dddd` Caribbean Aqua · 10.9:1 | `#006d70` Teal Green, deepened · 5.6:1 |
| Comments (italic) | `#9da6b4` Slate Gray · 7.3:1 | `#53627d` Dawn Gray · 5.7:1 |
| Your Claude Code messages | `#54dddd` on `#0c2428` · 9.8:1 | `#005a5c` on `#d8f3f2` · 6.9:1 |
| Status bar | Veeva Orange, indigo text | Veeva Orange, indigo text |

Light mode uses orange for surfaces, not text: Veeva Orange on the cream
background is 2.0:1, so keywords use a deepened orange instead. The two
deliberate off-brand colors are the error red (both variants) and plum for
numbers in light mode, where every warm brand hue sat too close to keywords.

## Claude Code user messages

The Claude Code extension draws your sent messages and its prompt box from
VS Code's `input.background` / `input.foreground` colors, so both variants set
those to teal. Two consequences:

- Every input in VS Code (search, settings, find) is teal too.
- This relies on how the extension builds its UI, not on a theme API. An
  extension update can change it without notice; if your messages stop
  rendering teal, that's the cause.

`chat.requestBackground` is also set, which covers VS Code's built-in chat.

## Install

```sh
npx @vscode/vsce package --allow-missing-repository --skip-license
code --install-extension veeva-code-theme-1.1.0.vsix
```

Then **Cmd+K Cmd+T** → **Veeva Code Dark** or **Veeva Code Light**. To switch
automatically with macOS appearance:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Veeva Code Dark",
"workbench.preferredLightColorTheme": "Veeva Code Light"
```

## Editing colors

Edit the palettes in `build.py`, then regenerate. The script rewrites both
theme files and prints a contrast audit, marking anything under 4.5:1.

```sh
python3 build.py
```

For live editing, symlink the repo into the extensions folder and reload the
window after each build:

```sh
ln -s "$PWD" ~/.vscode/extensions/cmdurham.veeva-code-theme-dev
```

`mockups/` holds the HTML previews the palette was approved from.

## Font

Themes can't set fonts. Veeva's primary typeface is Roboto, so the matching
monospace is Roboto Mono, at Regular weight (the brand restricts Light to sparing
use, and it's harder to read in code):

```sh
brew install --cask font-roboto-mono
```

```json
"editor.fontFamily": "'Roboto Mono', Menlo, monospace",
"editor.fontWeight": "400",
"terminal.integrated.fontFamily": "'Roboto Mono'"
```
