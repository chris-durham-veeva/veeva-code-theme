# Veeva Code — VS Code Theme

Dark and light VS Code themes built from the Veeva Brand Guidelines palette,
leaning on Veeva Orange and tuned for readability. Every syntax color clears
5:1 contrast against its background (WCAG AA is 4.5:1). Not an official Veeva
product; the Veeva name and palette belong to Veeva Systems.

## Variants

| | Dark | Light |
|---|---|---|
| Editor / Claude Code chat | `#1c2230` slate (Dawn Gray, darkened) | `#f5c07a` Veeva Orange, deep tint |
| Explorer sidebar | `#222939` slate, one step lighter | `#fdf4e8` Veeva Orange, light tint |
| Activity bar | `#1b2f54` Midnight Indigo | `#1b2f54` Midnight Indigo |
| Title / status bar | status bar Veeva Orange | both Veeva Orange, indigo text |
| Section dividers | `#343d52` slate | `#f7981d` Veeva Orange |
| Text | `#e6e8eb` · 13.0:1 | `#1b2f54` Midnight Indigo · 8.0:1 |
| Keywords | `#f7981d` Veeva Orange · 7.2:1 | `#783509` Veeva Orange, deepened · 5.5:1 |
| Strings | `#fdb913` Sunshine Yellow · 9.2:1 | `#634400` Sunshine Yellow, deepened · 5.4:1 |
| Numbers / constants | `#9eefed` Seafoam Green · 12.1:1 | `#6e3271` plum (off-brand) · 5.4:1 |
| Functions | `#93cae5` Oasis Blue · 8.9:1 | `#104e6f` Twilight Blue, deepened · 5.4:1 |
| Types | `#54dddd` Caribbean Aqua · 9.7:1 | `#005254` Teal Green, deepened · 5.4:1 |
| Comments (italic) | `#9da6b4` Slate Gray · 6.5:1 | `#3f4a5e` Dawn Gray, deepened · 5.4:1 |
| Your Claude Code messages | `#ffb454` on `#4a2f10` · 7.0:1 | `#005a5c` on `#d8f3f2` · 6.9:1 |

Light mode puts orange in the surfaces, not the text: Veeva Orange on the
deep editor tint is about 1.3:1, so keywords use a deepened burnt orange and
every syntax color is darkened to hold 5:1, including on the current line and
inside selections. Deliberate off-brand colors: error red in both variants and
plum for numbers in light mode, where every warm brand hue sat too close to
keywords. Dark-mode dividers are low-contrast slate; panels separate mainly by
surface color.

## Claude Code user messages

The Claude Code extension draws your sent messages and its prompt box from
VS Code's `input.background` / `input.foreground` colors, so each variant sets
those to its "you" color: orange on amber in dark, teal in light. Two consequences:

- Every input in VS Code (search, settings, find) takes the same colors.
- This relies on how the extension builds its UI, not on a theme API. An
  extension update can change it without notice; if your messages stop
  rendering in those colors, that's the cause.

`chat.requestBackground` is also set, which covers VS Code's built-in chat.

## Install

The `.vsix` is a build artifact and isn't committed. Get it from the
[Releases page](https://github.com/chris-durham-veeva/veeva-code-theme/releases),
or with the GitHub CLI:

```sh
gh release download 1.7.0 -R chris-durham-veeva/veeva-code-theme -p '*.vsix'
code --install-extension veeva-code-theme-1.7.0.vsix
```

### Building from source

```sh
python3 build.py
npx @vscode/vsce package
code --install-extension veeva-code-theme-1.7.0.vsix
```

Installing a newer `.vsix` replaces the old version in place; reload the
window afterward.

Then **Cmd+K Cmd+T** → **Veeva Code Dark** or **Veeva Code Light**. To switch
automatically with macOS appearance:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Veeva Code Dark",
"workbench.preferredLightColorTheme": "Veeva Code Light"
```

## Editing colors

Edit the palettes in `build.py`, then regenerate. The script rewrites both
theme files and prints a contrast audit, marking text under 4.5:1 and divider lines under 3:1.

```sh
python3 build.py
```

For live editing, symlink the repo into the extensions folder and reload the
window after each build:

```sh
ln -s "$PWD" ~/.vscode/extensions/cmdurham.veeva-code-theme-dev
```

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

## License

[MIT](LICENSE). The Veeva name and brand palette belong to Veeva Systems.
