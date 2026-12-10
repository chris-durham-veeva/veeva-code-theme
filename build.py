#!/usr/bin/env python3
"""Generate both Veeva Code theme JSON files from one palette definition and
print a WCAG contrast audit. Edit the palettes here, never the JSON by hand.

    python3 build.py
"""
import json
from pathlib import Path

# ---------------------------------------------------------------- palettes
# Brand hexes come from the Veeva Brand Guidelines. "derived" means a brand
# hue deepened or tinted for contrast; "off-brand" is called out explicitly.
DARK = {
    "name": "Veeva Code Dark", "type": "dark", "file": "veeva-code-dark-color-theme.json",
    "bg": "#1c2230",  # Dawn Gray, darkened (slate)
    "side": "#222939",  # slate, one step lighter than the editor
    "widget": "#262e3f",  # popups and hovers
    "hover": "#2c3548",  # list hover / inactive selection
    "activity": "#1b2f54",    # Midnight Indigo activity bar, matching light
    "activityFg": "#ffffff",
    "activityInactive": "#9da6b4",  # Slate Gray, 5.4:1 on indigo
    "activityBadgeFg": "#1b2f54",
    "border": "#343d52",  # dividers
    "fg": "#e6e8eb",
    "muted": "#a0a2a6",  # Veeva Medium Gray, lifted for slate
    "accent": "#f7981d",      # Veeva Orange
    "accentFg": "#0f1726",
    "cursor": "#f7981d",
    "keyword": "#f7981d",     # Veeva Orange
    "string": "#fdb913",      # Sunshine Yellow
    "number": "#9eefed",      # Seafoam Green
    "function": "#93cae5",    # Oasis Blue
    "type": "#54dddd",        # Caribbean Aqua
    "comment": "#9da6b4",     # Slate Gray
    "punct": "#bbbbbc",       # Veeva Light Gray
    "tag": "#f07a3a",         # Sunset Red, lifted
    "attr": "#93cae5",        # Oasis Blue
    "decorator": "#6cb6e4",   # Sky Blue, lifted
    "escape": "#f07a3a",
    "lineNo": "#898a8d",  # Veeva Medium Gray, 4.6:1
    "lineNoActive": "#f7981d",
    "lineHL": "#2a3245",  # current line
    "selection": "#1a76a35c",  # Twilight Blue, translucent; keywords hold 4.9:1 inside
    "selectionHL": "#1a76a340",
    "find": "#fdb91359",
    "findHL": "#fdb91326",
    "error": "#ff6b6b",  # off-brand red, lifted for slate
    "warning": "#fdb913",
    "info": "#6cb6e4",
    "added": "#00b6b9",       # Teal Green
    "modified": "#449fd7",    # Sky Blue
    "untracked": "#9eefed",
    "userBg": "#4a2f10",  # Claude Code user messages: lifted warm fill, 1.3:1 above slate
    "userFg": "#ffb454",  # Veeva Orange, lightened; distinct from keyword orange
    "userBorderAlpha": "",    # full-opacity input borders
    "userBorder": "#f7981d",  # Veeva Orange, full strength
    "userPlaceholder": "#d49a50",  # muted orange
    "brackets": ["#f7981d", "#93cae5", "#54dddd"],
    "ansi": {"black": "#1b2f54", "red": "#f2555a", "green": "#54dddd", "yellow": "#fdb913",
             "blue": "#449fd7", "magenta": "#c58fd1", "cyan": "#00b6b9", "white": "#bbbbbc",
             "brightBlack": "#636669", "brightRed": "#f07a3a", "brightGreen": "#9eefed",
             "brightYellow": "#f7981d", "brightBlue": "#93cae5", "brightMagenta": "#e0b3ea",
             "brightCyan": "#9eefed", "brightWhite": "#ffffff"},
}

LIGHT = {
    "name": "Veeva Code Light", "type": "light", "file": "veeva-code-light-color-theme.json",
    "bg": "#f5c07a",  # Veeva Orange, deep tint: editor and Claude Code chat
    "side": "#fdf4e8",  # Veeva Orange, light tint: explorer
    "chrome": "#f9e7d0",      # tab strip
    "title": "#f7981d",       # Veeva Orange title bar
    "titleFg": "#1b2f54",     # 6.0:1 on Veeva Orange
    "titleInactiveFg": "#1b2f54",
    "listHighlight": "#723006",  # filter-match letters; keyword orange is 3.6:1 on the sidebar
    "panel": "#fdf4e8",  # terminal panel matches the explorer
    "guide": "#d99a4e",       # indent guides on the deep editor
    "divider": "#f7981d",  # Veeva Orange section dividers
    "activity": "#1b2f54",    # Midnight Indigo activity bar
    "activityFg": "#ffffff",
    "activityInactive": "#9da6b4",  # Slate Gray, 5.4:1 on indigo
    "activityBadgeFg": "#1b2f54",
    "listSel": "#1b2f5426",   # indigo tints read on orange; orange tints vanish
    "listInactiveSel": "#1b2f541c",
    "listHover": "#1b2f5414",
    "sideMuted": "#3a4560",   # Dawn Gray, deepened for the deep sidebar
    "warnText": "#5f4100",
    "widget": "#fbeedc",
    "hover": "#f3dcbd",
    "border": "#eccfaa",
    "fg": "#1b2f54",          # Midnight Indigo
    "muted": "#484a4c",  # Veeva Dark Gray, deepened for the deep editor
    "accent": "#f7981d",      # Veeva Orange (surfaces only; 2.0:1 as text)
    "accentFg": "#1b2f54",
    "cursor": "#1b2f54",  # orange cursors vanish on the deep editor
    "keyword": "#783509",  # Veeva Orange, deepened to 5:1 on the deep editor
    "string": "#634400",  # Sunshine Yellow, deepened
    "number": "#6e3271",  # off-brand plum
    "function": "#104e6f",  # Twilight Blue, deepened
    "type": "#005254",        # Teal Green, deepened
    "comment": "#3f4a5e",  # Dawn Gray, deepened
    "punct": "#484a4c",  # Veeva Dark Gray, deepened
    "tag": "#104e6f",
    "attr": "#005254",
    "decorator": "#104e6f",
    "escape": "#783509",
    "lineNo": "#484a4c",
    "lineNoActive": "#783509",
    "lineHL": "#ffffff33",  # lighter band reads on deep orange
    "selection": "#93cae59c", # Oasis Blue, translucent
    "selectionHL": "#93cae560",
    "find": "#fdf4e8d9",  # cream match boxes; yellow washes out on orange
    "findHL": "#fdf4e880",
    "error": "#91171e",  # off-brand red
    "warning": "#634400",
    "info": "#104e6f",
    "added": "#004f51",       # git colors deepened to clear 5:1 on the sidebar
    "modified": "#0f4a6a",
    "untracked": "#004f51",
    "gitDeleted": "#8f141c",
    "gitConflict": "#723006",
    "gitIgnored": "#444648",
    "userBg": "#d8f3f2",
    "userFg": "#005a5c",
    "userBorder": "#00b6b9",
    "userPlaceholder": "#2a6f70",
    "brackets": ["#783509", "#104e6f", "#005254"],
    "ansi": {"black": "#1b2f54", "red": "#c8202a", "green": "#006d70", "yellow": "#7d5600",
             "blue": "#156690", "magenta": "#8b3f8f", "cyan": "#007a7c", "white": "#636669",
             "brightBlack": "#53627d", "brightRed": "#a3480c", "brightGreen": "#007a7c",
             "brightYellow": "#8a5f00", "brightBlue": "#1a76a3", "brightMagenta": "#9b4f9f",
             "brightCyan": "#00797c", "brightWhite": "#1b2f54"},
}


def with_defaults(p):
    """Keys added for the light rework fall back to the original single-surface
    behavior, so any palette that omits them renders as before."""
    d = {
        "chrome": p["side"], "panel": p["side"], "divider": p["border"],
        "title": p.get("chrome", p["side"]), "titleFg": p["fg"], "titleInactiveFg": p["muted"],
        "listHighlight": p["keyword"],
        "activity": p["side"], "activityFg": p["fg"], "activityInactive": p["muted"],
        "activityBadgeFg": p["accentFg"],
        "listSel": p["accent"] + ("33" if p["type"] == "dark" else "40"),
        "listInactiveSel": p["hover"],
        "listHover": p["hover"] + ("99" if p["type"] == "dark" else ""),
        "sideMuted": p["muted"], "warnText": p["warning"],
        "gitDeleted": p["error"], "gitConflict": p["keyword"], "gitIgnored": p["muted"],
    }
    return {**d, **p}


def workbench(p):
    p = with_defaults(p)
    a, dark = p["accent"], p["type"] == "dark"
    c = {
        "focusBorder": a + "cc",
        "foreground": p["fg"],
        "descriptionForeground": p["muted"],
        "disabledForeground": p["muted"] + "99",
        "errorForeground": p["error"],
        "icon.foreground": p["fg"],
        "selection.background": p["selection"],
        "textLink.foreground": p["function"],
        "textLink.activeForeground": p["keyword"],
        "textBlockQuote.background": p["widget"],
        "textBlockQuote.border": a,
        "textCodeBlock.background": p["widget"],
        "textPreformat.foreground": p["number"],
        "widget.border": p["border"],
        "widget.shadow": "#00000040" if dark else "#7a4a1426",
        "sash.hoverBorder": a,
        "progressBar.background": a,
        "badge.background": a,
        "badge.foreground": p["accentFg"],

        "activityBar.background": p["activity"],
        "activityBar.foreground": p["activityFg"],
        "activityBar.inactiveForeground": p["activityInactive"],
        "activityBar.activeBorder": a,
        "activityBar.border": p["divider"],
        "activityBarBadge.background": a,
        "activityBarBadge.foreground": p["activityBadgeFg"],

        "sideBar.background": p["side"],
        "sideBar.foreground": p["fg"],
        "sideBar.border": p["divider"],
        "sideBarTitle.foreground": p["sideMuted"],
        "sideBarSectionHeader.background": p["side"],
        "sideBarSectionHeader.foreground": p["fg"],
        "sideBarSectionHeader.border": p["divider"],
        "sideBarActivityBarTop.border": p["divider"],

        "list.activeSelectionBackground": p["listSel"],
        "list.activeSelectionForeground": p["fg"],
        "list.inactiveSelectionBackground": p["listInactiveSel"],
        "list.inactiveSelectionForeground": p["fg"],
        "list.hoverBackground": p["listHover"],
        "list.focusOutline": a + "cc",
        "list.highlightForeground": p["listHighlight"],
        "list.errorForeground": p["gitDeleted"],
        "list.warningForeground": p["warnText"],
        "tree.indentGuidesStroke": p["border"],

        "editorGroupHeader.tabsBackground": p["chrome"],
        "editorGroupHeader.tabsBorder": p["divider"],
        "editorGroup.border": p["divider"],
        "tab.activeBackground": p["bg"],
        "tab.activeForeground": p["fg"],
        "tab.activeBorderTop": a,
        "tab.inactiveBackground": p["chrome"],
        "tab.inactiveForeground": p["muted"],
        "tab.border": p["border"],
        "tab.hoverBackground": p["hover"],
        "tab.unfocusedActiveBorderTop": a + "66",
        "tab.activeModifiedBorder": a,
        "breadcrumb.foreground": p["muted"],
        "breadcrumb.focusForeground": p["fg"],
        "breadcrumb.activeSelectionForeground": p["keyword"],

        "editor.background": p["bg"],
        "editor.foreground": p["fg"],
        "editorCursor.foreground": p["cursor"],
        "editorLineNumber.foreground": p["lineNo"],
        "editorLineNumber.activeForeground": p["lineNoActive"],
        "editor.lineHighlightBackground": p["lineHL"],
        "editor.lineHighlightBorder": "#00000000",
        "editor.selectionBackground": p["selection"],
        "editor.inactiveSelectionBackground": p["selectionHL"],
        "editor.selectionHighlightBackground": p["selectionHL"],
        "editor.wordHighlightBackground": p["selectionHL"],
        "editor.wordHighlightStrongBackground": p["selection"],
        "editor.findMatchBackground": p["find"],
        "editor.findMatchBorder": p["warning"],
        "editor.findMatchHighlightBackground": p["findHL"],
        "editor.rangeHighlightBackground": p["findHL"],
        "editorIndentGuide.background1": p.get("guide", p["border"]),
        "editorIndentGuide.activeBackground1": p["muted"],
        "editorWhitespace.foreground": p.get("guide", p["border"]),
        "editorRuler.foreground": p["border"],
        "editorBracketMatch.background": p["selectionHL"],
        "editorBracketMatch.border": a,
        "editorBracketHighlight.foreground1": p["brackets"][0],
        "editorBracketHighlight.foreground2": p["brackets"][1],
        "editorBracketHighlight.foreground3": p["brackets"][2],
        "editorBracketHighlight.unexpectedBracket.foreground": p["error"],
        "editorCodeLens.foreground": p["muted"],
        "editorLink.activeForeground": p["function"],
        "editorError.foreground": p["error"],
        "editorWarning.foreground": p["warning"],
        "editorInfo.foreground": p["info"],
        "editorHint.foreground": p["muted"],
        "editorGutter.addedBackground": p["added"],
        "editorGutter.modifiedBackground": p["modified"],
        "editorGutter.deletedBackground": p["error"],
        "editorOverviewRuler.border": "#00000000",
        "editorOverviewRuler.errorForeground": p["error"],
        "editorOverviewRuler.warningForeground": p["warning"],
        "editorOverviewRuler.findMatchForeground": p["warning"],
        "editorOverviewRuler.modifiedForeground": p["modified"],
        "editorOverviewRuler.addedForeground": p["added"],
        "editorOverviewRuler.deletedForeground": p["error"],
        "editorInlayHint.background": p["widget"],
        "editorInlayHint.foreground": p["muted"],
        "editorStickyScroll.background": p["bg"],
        "editorStickyScrollHover.background": p["hover"],

        "editorWidget.background": p["widget"],
        "editorWidget.border": p["border"],
        "editorSuggestWidget.background": p["widget"],
        "editorSuggestWidget.border": p["border"],
        "editorSuggestWidget.selectedBackground": a + "33",
        "editorSuggestWidget.highlightForeground": p["keyword"],
        "editorHoverWidget.background": p["widget"],
        "editorHoverWidget.border": p["border"],
        "peekView.border": a,
        "peekViewEditor.background": p["bg"],
        "peekViewResult.background": p["widget"],
        "peekViewTitle.background": p["widget"],
        "peekViewTitleLabel.foreground": p["fg"],
        "peekViewEditor.matchHighlightBackground": p["find"],
        "peekViewResult.matchHighlightBackground": p["find"],

        # Inputs. The Claude Code extension styles sent user messages and
        # its prompt box from these, so they carry the teal "you" color.
        # Side effect: every input in VS Code (search, settings) is teal too.
        "input.background": p["userBg"],
        "input.foreground": p["userFg"],
        "input.border": p["userBorder"] + p.get("userBorderAlpha", "99"),
        "input.placeholderForeground": p["userPlaceholder"],
        "inlineChatInput.border": p["userBorder"],
        "inputOption.activeBorder": a,
        "inputOption.activeBackground": a + "33",
        "inputValidation.errorBackground": p["widget"],
        "inputValidation.errorBorder": p["error"],
        "inputValidation.warningBackground": p["widget"],
        "inputValidation.warningBorder": p["warning"],
        "inputValidation.infoBackground": p["widget"],
        "inputValidation.infoBorder": p["info"],

        "dropdown.background": p["widget"],
        "dropdown.foreground": p["fg"],
        "dropdown.border": p["border"],
        "quickInput.background": p["widget"],
        "quickInput.foreground": p["fg"],
        "quickInputList.focusBackground": a + "33",
        "quickInputList.focusForeground": p["fg"],
        "pickerGroup.foreground": p["keyword"],
        "pickerGroup.border": p["border"],
        "keybindingLabel.background": p["hover"],
        "keybindingLabel.foreground": p["fg"],
        "keybindingLabel.border": p["border"],
        "keybindingLabel.bottomBorder": p["border"],

        "button.background": a,
        "button.foreground": p["accentFg"],
        "button.hoverBackground": "#fdb913" if dark else "#db6015",
        "button.secondaryBackground": p["hover"],
        "button.secondaryForeground": p["fg"],
        "checkbox.background": p["widget"],
        "checkbox.border": p["border"],
        "checkbox.foreground": p["fg"],

        "scrollbarSlider.background": p["muted"] + "33",
        "scrollbarSlider.hoverBackground": p["muted"] + "55",
        "scrollbarSlider.activeBackground": a + "88",

        "panel.background": p["panel"],
        "panel.border": p["divider"],
        "panelSection.border": p["divider"],
        "panelSectionHeader.border": p["divider"],
        "panelTitle.activeBorder": a,
        "panelTitle.activeForeground": p["fg"],
        "panelTitle.inactiveForeground": p["muted"],
        "terminal.background": p["panel"],
        "terminal.foreground": p["fg"],
        "terminalCursor.foreground": p["cursor"],
        "terminal.selectionBackground": p["selection"],

        "statusBar.background": a,
        "statusBar.foreground": p["accentFg"],
        "statusBar.border": a,
        "statusBar.noFolderBackground": a,
        "statusBar.noFolderForeground": p["accentFg"],
        "statusBar.debuggingBackground": "#1a76a3",
        "statusBar.debuggingForeground": "#ffffff",
        "statusBarItem.hoverBackground": "#00000022",
        "statusBarItem.remoteBackground": "#db6015",
        "statusBarItem.remoteForeground": "#ffffff" if not dark else "#0f1726",
        "statusBarItem.errorBackground": p["error"],
        "statusBarItem.errorForeground": "#ffffff",

        "titleBar.activeBackground": p["title"],
        "titleBar.activeForeground": p["titleFg"],
        "titleBar.inactiveBackground": p["title"],
        "titleBar.inactiveForeground": p["titleInactiveFg"],
        "titleBar.border": p["divider"],
        "menu.background": p["widget"],
        "menu.foreground": p["fg"],
        "menu.selectionBackground": a + "33",
        "menu.selectionForeground": p["fg"],
        "menu.border": p["border"],
        "commandCenter.background": p["widget"],
        "commandCenter.foreground": p["fg"],
        "commandCenter.border": p["border"],

        "notifications.background": p["widget"],
        "notifications.foreground": p["fg"],
        "notifications.border": p["border"],
        "notificationLink.foreground": p["function"],
        "notificationsErrorIcon.foreground": p["error"],
        "notificationsWarningIcon.foreground": p["warning"],
        "notificationsInfoIcon.foreground": p["info"],

        "gitDecoration.addedResourceForeground": p["added"],
        "gitDecoration.modifiedResourceForeground": p["modified"],
        "gitDecoration.deletedResourceForeground": p["gitDeleted"],
        "gitDecoration.untrackedResourceForeground": p["untracked"],
        "gitDecoration.ignoredResourceForeground": p["gitIgnored"],
        "gitDecoration.conflictingResourceForeground": p["gitConflict"],
        "diffEditor.insertedTextBackground": p["added"] + "26",
        "diffEditor.removedTextBackground": p["error"] + "26",
        "diffEditor.insertedLineBackground": p["added"] + "14",
        "diffEditor.removedLineBackground": p["error"] + "14",

        "chat.requestBackground": p["userBg"],
        "chat.requestBorder": p["userBorder"] + "99",
        "chat.slashCommandForeground": p["keyword"],
        "chat.avatarBackground": p["widget"],
    }
    for k, v in p["ansi"].items():
        c["terminal.ansi" + k[0].upper() + k[1:]] = v
    return c


def tokens(p):
    def t(scope, fg, style=None):
        s = {"foreground": fg}
        if style:
            s["fontStyle"] = style
        return {"scope": scope, "settings": s}
    return [
        t(["comment", "punctuation.definition.comment"], p["comment"], "italic"),
        t(["keyword", "storage.type", "storage.modifier", "keyword.operator.new",
           "keyword.operator.expression", "keyword.operator.logical.python",
           "keyword.control", "variable.language.this", "variable.language.self"], p["keyword"]),
        t(["keyword.operator", "punctuation", "meta.brace", "punctuation.separator",
           "punctuation.terminator"], p["punct"]),
        t(["string", "punctuation.definition.string", "string.template"], p["string"]),
        t(["constant.character.escape", "string.regexp", "constant.other.placeholder",
           "punctuation.definition.template-expression"], p["escape"]),
        t(["constant.numeric", "constant.language", "constant.other.enum",
           "variable.other.constant", "support.constant"], p["number"]),
        t(["entity.name.function", "support.function", "meta.function-call entity.name.function",
           "variable.function"], p["function"]),
        t(["entity.name.type", "entity.name.class", "entity.other.inherited-class",
           "support.type", "support.class", "entity.name.namespace",
           "storage.type.primitive", "storage.type.built-in"], p["type"]),
        t(["meta.decorator", "punctuation.decorator", "entity.name.function.decorator",
           "meta.attribute", "storage.type.annotation"], p["decorator"]),
        t(["entity.name.tag", "punctuation.definition.tag"], p["tag"]),
        t(["entity.other.attribute-name"], p["attr"]),
        t(["variable", "variable.other.readwrite", "meta.definition.variable"], p["fg"]),
        t(["variable.parameter"], p["fg"], "italic"),
        t(["variable.other.property", "variable.other.object.property", "support.variable.property",
           "meta.object-literal.key"], p["fg"]),
        t(["support.type.property-name.json", "support.type.property-name"], p["function"]),
        t(["markup.heading", "entity.name.section", "punctuation.definition.heading"], p["keyword"], "bold"),
        t(["markup.bold"], p["fg"], "bold"),
        t(["markup.italic"], p["fg"], "italic"),
        t(["markup.underline.link", "markup.link", "string.other.link"], p["function"]),
        t(["markup.inline.raw", "markup.fenced_code", "markup.raw"], p["number"]),
        t(["markup.quote"], p["comment"], "italic"),
        t(["markup.list punctuation.definition.list.begin"], p["keyword"]),
        t(["markup.inserted"], p["added"]),
        t(["markup.deleted", "invalid"], p["error"]),
        t(["markup.changed"], p["modified"]),
    ]


def semantic(p):
    return {
        "keyword": p["keyword"],
        "function": p["function"], "method": p["function"],
        "class": p["type"], "interface": p["type"], "type": p["type"], "enum": p["type"],
        "typeParameter": p["type"], "namespace": p["type"],
        "enumMember": p["number"],
        "variable.defaultLibrary": p["type"],
        "variable.constant": p["number"],
        "parameter": {"foreground": p["fg"], "italic": True},
        "property": p["fg"],
        "decorator": p["decorator"],
        "string": p["string"], "number": p["number"], "regexp": p["escape"],
        "comment": {"foreground": p["comment"], "italic": True},
    }


def build(p):
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": p["name"],
        "type": p["type"],
        "semanticHighlighting": True,
        "colors": workbench(p),
        "tokenColors": tokens(p),
        "semanticTokenColors": semantic(p),
    }


# ---------------------------------------------------------------- contrast audit
def _lum(h):
    h = h.lstrip("#")[:6]
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _blend(top, base):
    """Flatten an #rrggbbaa color over an opaque base."""
    t, b = top.lstrip("#"), base.lstrip("#")
    a = int(t[6:8], 16) / 255 if len(t) == 8 else 1.0
    mix = [round(int(t[i:i + 2], 16) * a + int(b[i:i + 2], 16) * (1 - a)) for i in (0, 2, 4)]
    return "#" + "".join(f"{v:02x}" for v in mix)


def ratio(a, b):
    hi, lo = sorted([_lum(a), _lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def audit(p):
    p = with_defaults(p)
    pairs = [("text", p["fg"], p["bg"]), ("sidebar text", p["fg"], p["side"]),
             ("sidebar title", p["sideMuted"], p["side"]),
             ("git added (side)", p["added"], p["side"]), ("git modified (side)", p["modified"], p["side"]),
             ("git deleted (side)", p["gitDeleted"], p["side"]), ("warning file (side)", p["warnText"], p["side"]),
             ("filter match (side)", p["listHighlight"], p["side"]),
             ("title bar", p["titleFg"], p["title"]),
             ("divider vs sidebar", p["divider"], p["side"]),
             ("divider vs editor", p["divider"], p["bg"]),
             ("divider vs title", p["divider"], p["title"]),
             ("activity icon", p["activityFg"], p["activity"]),
             ("activity inactive", p["activityInactive"], p["activity"])]
    for k in ["keyword", "string", "number", "function", "type", "comment", "punct", "tag", "lineNo", "muted"]:
        pairs.append((k, p[k], p["bg"]))
    pairs.append(("keyword on line hl", p["keyword"], _blend(p["lineHL"], p["bg"])))
    pairs.append(("keyword in selection", p["keyword"], _blend(p["selection"], p["bg"])))
    pairs += [("user msg", p["userFg"], p["userBg"]), ("user placeholder", p["userPlaceholder"], p["userBg"]),
              ("status bar", p["accentFg"], p["accent"]), ("error", p["error"], p["bg"])]
    print(f"\n{p['name']}")
    worst = 99
    for label, fg, bg in pairs:
        r = ratio(fg, bg)
        worst = min(worst, r)
        floor = 3.0 if label.startswith("divider") else 4.5  # WCAG: 3:1 for UI lines, 4.5:1 for text
        print(f"  {label:<20} {fg} on {bg}  {r:5.1f}:1 {'' if r >= floor else f'  << below {floor}'}")
    return worst


if __name__ == "__main__":
    out = Path(__file__).parent / "themes"
    out.mkdir(exist_ok=True)
    for pal in (DARK, LIGHT):
        (out / pal["file"]).write_text(json.dumps(build(pal), indent=2) + "\n")
        audit(pal)
    print("\nWrote themes/ ✔")
