#!/usr/bin/env python3
"""Validate both VS Code themes: JSON shape, hex values, terminal/Ghostty parity, and WCAG contrast."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "source/macos"))
from contrast import HEX, over, ratio  # noqa: E402

PAL = json.loads((ROOT / "source/macos/palette.json").read_text())
EXT = ROOT / "vscode/huddy-macos-theme"
PKG = json.loads((EXT / "package.json").read_text())
# (foreground keys, background key): every pair must reach 4.5:1
UI = [
    ("editor.foreground editorLineNumber.foreground editorLineNumber.activeForeground breadcrumb.foreground editorGhostText.foreground editorCodeLens.foreground editorInlayHint.foreground editorError.foreground editorWarning.foreground editorInfo.foreground editorHint.foreground textLink.foreground tab.activeForeground panelTitle.activeForeground panelTitle.inactiveForeground editorBracketHighlight.foreground1 editorBracketHighlight.foreground2 editorBracketHighlight.foreground3 editorBracketHighlight.foreground4 editorBracketHighlight.foreground5 editorBracketHighlight.foreground6 terminal.foreground", "editor.background"),
    ("editorLineNumber.activeForeground editorLineNumber.foreground", "editor.lineHighlightBackground"),
    ("sideBar.foreground sideBarTitle.foreground sideBarSectionHeader.foreground descriptionForeground gitDecoration.addedResourceForeground gitDecoration.modifiedResourceForeground gitDecoration.deletedResourceForeground gitDecoration.untrackedResourceForeground gitDecoration.ignoredResourceForeground gitDecoration.renamedResourceForeground gitDecoration.conflictingResourceForeground gitDecoration.submoduleResourceForeground list.highlightForeground list.errorForeground list.warningForeground textLink.foreground", "sideBar.background"),
    ("activityBar.foreground activityBar.inactiveForeground", "activityBar.background"),
    ("titleBar.activeForeground titleBar.inactiveForeground", "titleBar.activeBackground"),
    ("statusBar.foreground", "statusBar.background"),
    ("statusBar.debuggingForeground", "statusBar.debuggingBackground"),
    ("statusBarItem.remoteForeground", "statusBarItem.remoteBackground"),
    ("statusBarItem.errorForeground", "statusBarItem.errorBackground"),
    ("statusBarItem.warningForeground", "statusBarItem.warningBackground"),
    ("tab.inactiveForeground", "tab.inactiveBackground"),
    ("commandCenter.foreground", "commandCenter.background"),
    ("input.foreground input.placeholderForeground", "input.background"),
    ("dropdown.foreground", "dropdown.background"),
    ("button.foreground", "button.background"), ("button.foreground", "button.hoverBackground"),
    ("button.secondaryForeground", "button.secondaryBackground"), ("button.secondaryForeground", "button.secondaryHoverBackground"),
    ("badge.foreground", "badge.background"), ("activityBarBadge.foreground", "activityBarBadge.background"),
    ("list.activeSelectionForeground list.focusHighlightForeground", "list.activeSelectionBackground"),
    ("list.inactiveSelectionForeground", "list.inactiveSelectionBackground"),
    ("menu.foreground", "menu.background"), ("menu.selectionForeground", "menu.selectionBackground"),
    ("editorWidget.foreground editorHoverWidget.foreground textLink.foreground", "editorWidget.background"),
    ("editorSuggestWidget.foreground editorSuggestWidget.highlightForeground", "editorSuggestWidget.background"),
    ("editorSuggestWidget.selectedForeground editorSuggestWidget.focusHighlightForeground", "editorSuggestWidget.selectedBackground"),
    ("quickInput.foreground pickerGroup.foreground", "quickInput.background"),
    ("notifications.foreground notificationLink.foreground", "notifications.background"),
    ("peekViewResult.lineForeground peekViewResult.fileForeground", "peekViewResult.background"),
    ("terminal.selectionForeground", "terminal.selectionBackground"),
]
bad, total, low = [], 0, {}


def need(mode, what, fg, bg, floor=4.5):
    global total
    total += 1
    r = ratio(fg, bg)
    if r < low.get((mode, floor), (99,))[0]:
        low[(mode, floor)] = (r, what)
    if r < floor:
        bad.append(f"{mode} {what}: {fg} on {bg} = {r:.2f} < {floor}")


for th in PKG["contributes"]["themes"]:
    d = json.loads((EXT / th["path"]).read_text())
    mode, c = d["type"], d["colors"]
    assert th["label"] == d["name"] and th["uiTheme"] == {"dark": "vs-dark", "light": "vs"}[mode]
    assert all(HEX.match(v) for v in c.values()), "bad hex"
    names = "Black Red Green Yellow Blue Magenta Cyan White".split()
    ansi = [c["terminal.ansi" + n] for n in names] + [c["terminal.ansiBright" + n] for n in names]
    assert ansi == PAL[mode]["ansi"], "terminal colours differ from the shared palette"
    bg = c["editor.background"]
    for fgs, b in UI:
        for f in fgs.split():
            need(mode, f"{f} / {b}", c[f], over(c[b], bg))
    for i, a in enumerate(ansi):
        if not (mode == "dark" and i == 0):
            need(mode, f"ansi {i}", a, bg)
    ink = {t["name"]: t["settings"]["foreground"] for t in d["tokenColors"]}
    for k, v in d["semanticTokenColors"].items():
        v = v if isinstance(v, str) else v.get("foreground")
        assert v is None or (HEX.match(v) and v in ink.values()), k
    surfaces = {"background": bg}
    for k in ("editor.lineHighlightBackground", "diffEditor.insertedLineBackground", "diffEditor.removedLineBackground"):
        surfaces[k] = over(c[k], bg)
    for name, v in ink.items():
        for s, b in surfaces.items():
            need(mode, f"{name} / {s}", v, b)
        for s in ("editor.selectionBackground", "editor.findMatchBackground", "editor.findMatchHighlightBackground"):
            need(mode, f"{name} / {s}", v, over(c[s], bg), 3.0)
        for s, l in (("diffEditor.insertedTextBackground", "diffEditor.insertedLineBackground"), ("diffEditor.removedTextBackground", "diffEditor.removedLineBackground")):
            need(mode, f"{name} / {s}", v, over(c[s], over(c[l], bg)), 3.0)
    print(f"{d['name']}: {len(c)} workbench colours, {len(d['tokenColors'])} token rules, {len(d['semanticTokenColors'])} semantic rules")
for (mode, floor), (r, what) in sorted(low.items()):
    print(f"  lowest {mode} (min {floor}): {r:.2f}  {what}")
print("\n".join(bad))
print(f"{total} pairs checked. RESULT", "FAIL" if bad else "PASS")
sys.exit(bool(bad))
