#!/usr/bin/env python3
"""Write the HUDdy macOS themes for Ghostty and VS Code from palette.json: python3 source/macos/build.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = json.loads((ROOT / "source/macos/palette.json").read_text())
VSCODE = ROOT / "vscode/huddy-macos-theme/themes"
ANSI = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]


def workbench(t, dark):
    bg, bar, card, tile = t["window"], t["bar"], t["card"], t["tile"]
    bd, bs, tx, t2, mu = t["border"], t["borderStrong"], t["text"], t["text2"], t["muted"]
    ac, sel, fill, on = t["accent"], t["selected"], t["fill"], t["onFill"]
    blue, green, amber, red, purple, cyan = (t[c + "Text"] for c in ("blue", "green", "amber", "red", "purple", "cyan"))
    pop = card if dark else "#ffffff"
    hover = "#ffffff12" if dark else "#0000000d"
    faint = "#ffffff24" if dark else "#00000024"
    clear = "#00000000"
    g = {}

    def put(value, keys):
        for k in keys.split():
            assert k not in g, k
            g[k] = value

    # Text and accents
    put(tx, """foreground editor.foreground sideBar.foreground dropdown.foreground input.foreground menu.foreground
        editorWidget.foreground editorSuggestWidget.foreground editorHoverWidget.foreground quickInput.foreground
        notifications.foreground notificationCenterHeader.foreground terminal.foreground charts.foreground
        titleBar.activeForeground commandCenter.foreground commandCenter.activeForeground
        breadcrumb.focusForeground breadcrumb.activeSelectionForeground tab.activeForeground tab.hoverForeground
        button.secondaryForeground keybindingLabel.foreground sideBarTitle.foreground panelTitle.activeForeground
        activityBar.foreground activityBarTop.foreground settings.headerForeground peekViewTitleLabel.foreground
        list.activeSelectionForeground list.activeSelectionIconForeground list.inactiveSelectionForeground
        list.focusForeground list.hoverForeground quickInputList.focusForeground quickInputList.focusIconForeground
        editorSuggestWidget.selectedForeground editorSuggestWidget.selectedIconForeground menu.selectionForeground
        menubar.selectionForeground settings.textInputForeground settings.numberInputForeground
        settings.dropdownForeground settings.checkboxForeground checkbox.foreground peekViewResult.fileForeground
        peekViewResult.selectionForeground inputOption.activeForeground editorLineNumber.activeForeground""")
    put(t2, """descriptionForeground icon.foreground sideBarSectionHeader.foreground statusBar.foreground
        statusBar.noFolderForeground tab.inactiveForeground tab.unfocusedActiveForeground
        tab.unfocusedInactiveForeground activityBar.inactiveForeground activityBarTop.inactiveForeground
        panelTitle.inactiveForeground titleBar.inactiveForeground commandCenter.inactiveForeground
        breadcrumb.foreground peekViewTitleDescription.foreground peekViewResult.lineForeground
        editorBracketHighlight.foreground6 gitDecoration.submoduleResourceForeground
        editorGhostText.foreground editorInlayHint.foreground editorCodeLens.foreground charts.lines""")
    put(mu, "input.placeholderForeground disabledForeground editorLineNumber.foreground terminalCommandDecoration.defaultBackground")
    put(mu if dark else t2, "gitDecoration.ignoredResourceForeground")
    put(ac, """focusBorder textBlockQuote.border inputOption.activeBorder inputValidation.infoBorder
        progressBar.background list.focusOutline activityBar.activeBorder activityBarTop.activeBorder
        activityBar.activeFocusBorder tab.activeBorderTop editorCursor.foreground editorBracketMatch.border
        editorOverviewRuler.infoForeground peekView.border panelTitle.activeBorder terminalCursor.foreground
        terminal.tab.activeBorder sash.hoverBorder statusBar.focusBorder statusBarItem.focusBorder""")
    put(blue, """textLink.foreground textLink.activeForeground editorLink.activeForeground notificationLink.foreground
        list.highlightForeground editorSuggestWidget.highlightForeground
        pickerGroup.foreground editorInfo.foreground
        notificationsInfoIcon.foreground problemsInfoIcon.foreground editorBracketHighlight.foreground1
        gitDecoration.renamedResourceForeground charts.blue debugTokenExpression.name""")

    put(t["blueOnSelected"], "list.focusHighlightForeground editorSuggestWidget.focusHighlightForeground")

    # Surfaces
    put(bg, """editor.background editorGutter.background editorGroup.emptyBackground tab.activeBackground
        tab.unfocusedActiveBackground panel.background terminal.background minimap.background breadcrumb.background
        editorStickyScroll.background editorStickyScrollGutter.background peekViewEditorGutter.background
        welcomePage.background""")
    put(bar, """sideBar.background sideBarSectionHeader.background sideBarTitle.background activityBar.background
        activityBarTop.background titleBar.activeBackground titleBar.inactiveBackground statusBar.background
        statusBar.noFolderBackground editorGroupHeader.tabsBackground editorGroupHeader.noTabsBackground
        tab.inactiveBackground tab.unfocusedInactiveBackground""")
    put(pop, """dropdown.background dropdown.listBackground editorWidget.background editorSuggestWidget.background
        editorHoverWidget.background menu.background quickInput.background notifications.background
        notificationCenterHeader.background breadcrumbPicker.background debugToolBar.background
        peekViewResult.background peekViewTitle.background welcomePage.tileBackground
        editorStickyScrollHover.background textBlockQuote.background textCodeBlock.background
        walkThrough.embeddedEditorBackground input.background checkbox.background settings.textInputBackground
        settings.numberInputBackground settings.dropdownBackground settings.checkboxBackground
        inputValidation.errorBackground inputValidation.warningBackground inputValidation.infoBackground""")
    put(card, "editor.lineHighlightBackground peekViewEditor.background notebook.cellEditorBackground")
    put(tile, "commandCenter.background button.secondaryBackground editorHoverWidget.statusBarBackground keybindingLabel.background")
    put(bd, "button.secondaryHoverBackground")
    put(hover, """list.hoverBackground toolbar.hoverBackground tab.hoverBackground
        menubar.selectionBackground statusBarItem.hoverBackground commandCenter.activeBackground
        welcomePage.tileHoverBackground settings.rowHoverBackground settings.focusedRowBackground
        activityBarTop.activeBackground editor.rangeHighlightBackground""")
    put(faint, "statusBarItem.activeBackground activityBar.activeBackground toolbar.activeBackground")
    put(sel, """list.activeSelectionBackground list.focusBackground quickInputList.focusBackground
        editorSuggestWidget.selectedBackground menu.selectionBackground peekViewResult.selectionBackground
        editor.selectionBackground terminal.selectionBackground minimap.selectionHighlight""")
    put(tile if dark else "#e4e4e9", "list.inactiveSelectionBackground list.inactiveFocusBackground")
    put(sel + "99", "editor.inactiveSelectionBackground terminal.inactiveSelectionBackground selection.background")

    # Lines
    put(bd, """sideBar.border sideBarSectionHeader.border activityBar.border titleBar.border statusBar.border
        panel.border panelInput.border panelSection.border panelSectionHeader.border editorGroup.border
        editorGroupHeader.tabsBorder tab.border tab.lastPinnedBorder menu.separatorBackground pickerGroup.border
        terminal.border textSeparator.foreground tree.indentGuidesStroke tree.inactiveIndentGuidesStroke
        editorIndentGuide.background1 editorRuler.foreground editorOverviewRuler.border editorWhitespace.foreground
        welcomePage.tileBorder settings.headerBorder settings.sashBorder
        notebook.cellBorderColor chat.requestBorder""")
    put(bs, """menu.border dropdown.border input.border checkbox.border editorWidget.border editorHoverWidget.border
        editorSuggestWidget.border commandCenter.border commandCenter.activeBorder notifications.border
        notificationToast.border notificationCenter.border keybindingLabel.border keybindingLabel.bottomBorder
        settings.textInputBorder settings.numberInputBorder settings.dropdownBorder settings.checkboxBorder
        editorIndentGuide.activeBackground1 widget.border commandCenter.inactiveBorder debugToolBar.border""")
    put(clear, "button.border scrollbar.shadow")
    put("#00000066" if dark else "#00000026", "widget.shadow")

    # White-on-blue controls use the deeper accent so the label stays readable
    put(fill, """button.background badge.background activityBarBadge.background statusBarItem.remoteBackground
        extensionButton.prominentBackground extensionBadge.remoteBackground panelTitleBadge.background""")
    put(on, """button.foreground badge.foreground activityBarBadge.foreground statusBarItem.remoteForeground
        extensionButton.prominentForeground extensionBadge.remoteForeground panelTitleBadge.foreground
        statusBarItem.errorForeground""")
    put(t["fillHover"], "button.hoverBackground extensionButton.prominentHoverBackground statusBarItem.remoteHoverBackground")
    put(on, "statusBarItem.remoteHoverForeground")
    put(ac + ("40" if dark else "26"), "inputOption.activeBackground editor.selectionHighlightBackground")
    put(ac + "26", "list.dropBackground editorGroup.dropBackground editorBracketMatch.background editor.wordHighlightBackground")
    put(green + "2e", "editor.wordHighlightStrongBackground")

    # Status
    put(amber, """list.warningForeground editorWarning.foreground editorOverviewRuler.warningForeground
        minimap.warningHighlight inputValidation.warningBorder problemsWarningIcon.foreground
        notificationsWarningIcon.foreground tab.activeModifiedBorder editor.findMatchBorder
        editorGutter.modifiedBackground minimapGutter.modifiedBackground editorOverviewRuler.modifiedForeground
        editorBracketHighlight.foreground2 gitDecoration.modifiedResourceForeground
        gitDecoration.stageModifiedResourceForeground settings.modifiedItemIndicator charts.yellow charts.orange
        statusBar.debuggingBackground statusBarItem.warningBackground debugConsole.warningForeground""")
    put("#1d1d1f" if dark else "#ffffff", "statusBar.debuggingForeground statusBarItem.warningForeground")
    put(amber + "80", "tab.inactiveModifiedBorder")
    put(red, """errorForeground list.errorForeground list.invalidItemForeground editorError.foreground
        editorOverviewRuler.errorForeground minimap.errorHighlight inputValidation.errorBorder
        problemsErrorIcon.foreground notificationsErrorIcon.foreground editorGutter.deletedBackground
        minimapGutter.deletedBackground editorOverviewRuler.deletedForeground
        editorBracketHighlight.unexpectedBracket.foreground gitDecoration.deletedResourceForeground
        gitDecoration.stageDeletedResourceForeground debugIcon.breakpointForeground debugConsole.errorForeground
        testing.iconFailed charts.red terminalCommandDecoration.errorBackground""")
    put("#d70015", "statusBarItem.errorBackground")
    put(green, """editorGutter.addedBackground minimapGutter.addedBackground editorOverviewRuler.addedForeground
        editorHint.foreground editorBracketHighlight.foreground3 gitDecoration.addedResourceForeground
        gitDecoration.untrackedResourceForeground testing.iconPassed charts.green
        terminalCommandDecoration.successBackground debugIcon.startForeground textPreformat.foreground""")
    put(cyan, "editorBracketHighlight.foreground4")
    put(purple, "editorBracketHighlight.foreground5 gitDecoration.conflictingResourceForeground charts.purple")

    # Find, peek, diff, merge
    put(t["amber"] + ("38" if dark else "40"), "editor.findMatchBackground terminal.findMatchBackground")
    put(amber + "99", "minimap.findMatchHighlight")
    put(t["amber"] + ("2e" if dark else "26"), """editor.findMatchHighlightBackground terminal.findMatchHighlightBackground
        peekViewEditor.matchHighlightBackground peekViewResult.matchHighlightBackground editor.symbolHighlightBackground""")
    put(green + ("33" if dark else "2b"), "diffEditor.insertedTextBackground")
    put(red + ("33" if dark else "26"), "diffEditor.removedTextBackground")
    put(green + ("1a" if dark else "0d"), "diffEditor.insertedLineBackground diffEditorGutter.insertedLineBackground")
    put(red + ("1a" if dark else "0a"), "diffEditor.removedLineBackground diffEditorGutter.removedLineBackground")
    put(green, "diffEditorOverview.insertedForeground")
    put(red, "diffEditorOverview.removedForeground")
    put(bd, "diffEditor.border diffEditor.diagonalFill")
    put(bar, "diffEditor.unchangedRegionBackground")
    put(t2, "diffEditor.unchangedRegionForeground")
    put(green + "40", "merge.currentHeaderBackground")
    put(ac + "40", "merge.incomingHeaderBackground")
    put(green + "1a", "merge.currentContentBackground")
    put(ac + "1a", "merge.incomingContentBackground")

    # Scrollbars and minimap
    for part in ("scrollbarSlider", "minimapSlider"):
        for state, a in (("background", "26"), ("hoverBackground", "40"), ("activeBackground", "59")):
            put(("#ffffff" if dark else "#000000") + a, f"{part}.{state}")

    # Terminal: the same sixteen colours as the Ghostty theme
    for i, n in enumerate(ANSI):
        put(t["ansi"][i], f"terminal.ansi{n}")
        put(t["ansi"][i + 8], f"terminal.ansiBright{n}")
    put(tx, "terminal.selectionForeground statusBarItem.prominentForeground")
    put(faint, "statusBarItem.prominentBackground")
    put(pop, "quickInputTitle.background")
    put(clear, "tab.activeBorder tab.unfocusedActiveBorderTop editor.lineHighlightBorder")
    put(bg if dark else "#ffffff", "terminalCursor.background")

    # Symbol icons follow the syntax colours
    for value, kinds in ((purple, "keyword"), (cyan, "class interface struct enumerator namespace module package typeParameter"),
                         (blue, "function method constructor event"), (green, "string text"),
                         (amber, "constant number boolean enumeratorMember null"),
                         (t2, "variable field property object array key file folder operator reference snippet unit color")):
        for k in kinds.split():
            put(value, f"symbolIcon.{k}Foreground")
    return g


def syntax(t):
    tx, t2, mu = t["text"], t["text2"], t["mutedText"]
    blue, green, amber, red, purple, cyan = (t[c + "Text"] for c in ("blue", "green", "amber", "red", "purple", "cyan"))

    def rule(name, color, scopes, style=None):
        s = {"foreground": color}
        if style is not None:
            s["fontStyle"] = style
        return {"name": name, "scope": [x.strip() for x in scopes.split(",")], "settings": s}

    tokens = [
        rule("Comment", mu, "comment, punctuation.definition.comment, string.comment", "italic"),
        rule("Doc comment tag", t2, "storage.type.class.jsdoc, comment.block.documentation keyword, comment.line.documentation keyword, comment.block.documentation punctuation.definition.keyword"),
        rule("Keyword", purple, "keyword, keyword.control, storage, storage.type, storage.modifier, keyword.other, keyword.operator.new, keyword.operator.expression, keyword.operator.logical.python, keyword.operator.word"),
        rule("Operator and punctuation", t2, "keyword.operator, punctuation, meta.brace, punctuation.separator, punctuation.terminator, punctuation.accessor"),
        rule("Swift and Python operator words", purple, "keyword.operator.logical.python, keyword.operator.type-casting.swift, keyword.other.operator.swift"),
        rule("String", green, "string, string.quoted, string.template, punctuation.definition.string, string.unquoted.heredoc, markup.inline.raw.string"),
        rule("Interpolation", tx, "meta.embedded, meta.interpolation, meta.template.expression, source.groovy.embedded"),
        rule("Interpolation marks", red, "punctuation.definition.template-expression, punctuation.section.embedded, punctuation.definition.interpolation, constant.character.format.placeholder"),
        rule("Escape and regular expression", red, "constant.character.escape, string.regexp, constant.other.character-class.regexp, keyword.operator.quantifier.regexp"),
        rule("Number and constant", amber, "constant, constant.numeric, constant.language, constant.other.color, keyword.other.unit, support.constant, variable.other.constant, variable.other.enummember"),
        rule("Function", blue, "entity.name.function, support.function, meta.function-call entity.name.function, meta.function-call.generic, variable.function, entity.name.command, support.function.builtin"),
        rule("Type", cyan, "entity.name.type, entity.name.class, entity.name.namespace, entity.name.scope-resolution, support.type, support.class, entity.other.inherited-class, support.type.built-in, storage.type.built-in, storage.type.primitive, storage.type.cs, storage.type.vector.metal, meta.type.annotation entity.name.type"),
        rule("Variable", tx, "variable, variable.other.readwrite, meta.definition.variable, variable.other.object"),
        rule("Parameter", t2, "variable.parameter, meta.parameter, entity.name.variable.parameter", "italic"),
        rule("Property", t2, "variable.other.property, variable.other.object.property, support.variable.property, variable.other.member"),
        rule("Key", blue, "meta.object-literal.key, support.type.property-name, entity.name.tag.yaml, support.type.property-name.json, support.type.property-name.toml"),
        rule("self and this", purple, "variable.language, variable.language.this, variable.language.self, variable.parameter.function.language.special", "italic"),
        rule("Attribute and decorator", amber, "meta.decorator, entity.name.function.decorator, punctuation.decorator, punctuation.definition.decorator, storage.modifier.attribute.swift, meta.attribute, entity.name.function.macro, support.function.any-method.lua"),
        rule("Preprocessor", amber, "meta.preprocessor, keyword.control.directive, punctuation.definition.directive, entity.name.function.preprocessor"),
        rule("Tag", red, "entity.name.tag, meta.tag.sgml"),
        rule("Tag attribute", amber, "entity.other.attribute-name"),
        rule("CSS selector", blue, "entity.other.attribute-name.class.css, entity.other.attribute-name.id.css, entity.name.tag.css"),
        rule("Shell variable", amber, "variable.other.normal.shell, variable.other.positional.shell, variable.other.special.shell, variable.other.bracket.shell, punctuation.definition.variable.shell"),
        rule("Shell option", cyan, "constant.other.option, constant.other.option.shell, string.unquoted.argument.option.shell"),
        rule("Shell command", blue, "entity.name.command.shell, support.function.builtin.shell, entity.name.function.shell"),
        rule("Shell argument", tx, "string.unquoted.argument.shell"),
        rule("Markdown heading", blue, "markup.heading, markup.heading entity.name, punctuation.definition.heading.markdown, entity.name.section.markdown", "bold"),
        rule("Markdown bold", tx, "markup.bold", "bold"),
        rule("Markdown italic", tx, "markup.italic", "italic"),
        rule("Markdown strikethrough", mu, "markup.strikethrough", "strikethrough"),
        rule("Markdown link", blue, "markup.underline.link, string.other.link, constant.other.reference.link.markdown"),
        rule("Markdown code", green, "markup.inline.raw, markup.fenced_code, markup.raw, fenced_code.block.language"),
        rule("Markdown quote", t2, "markup.quote", "italic"),
        rule("Markdown list mark", amber, "punctuation.definition.list.begin.markdown, beginning.punctuation.definition.list.markdown"),
        rule("Diff added", green, "markup.inserted, punctuation.definition.inserted"),
        rule("Diff removed", red, "markup.deleted, punctuation.definition.deleted"),
        rule("Diff changed", amber, "markup.changed, punctuation.definition.changed"),
        rule("Diff header", blue, "meta.diff.header, meta.diff.range, meta.diff.index"),
        rule("Invalid", red, "invalid, invalid.illegal"),
        rule("Deprecated", amber, "invalid.deprecated", "strikethrough"),
    ]
    semantic = {k: cyan for k in ("namespace", "type", "class", "enum", "interface", "struct", "concept")}
    semantic.update({
        "typeParameter": {"foreground": cyan, "italic": True}, "parameter": {"foreground": t2, "italic": True},
        "variable": tx, "variable.readonly": tx, "variable.defaultLibrary": amber,
        "variable.constant": amber, "property": t2, "property.readonly": t2, "enumMember": amber,
        "function": blue, "method": blue, "function.defaultLibrary": blue, "macro": amber, "keyword": purple,
        "modifier": purple, "comment": {"foreground": mu, "italic": True}, "string": green, "number": amber,
        "boolean": amber, "regexp": red, "operator": t2, "decorator": amber, "attribute": amber, "label": amber,
        "selfParameter": {"foreground": purple, "italic": True}, "builtinConstant": amber,
        "*.deprecated": {"strikethrough": True}})
    return tokens, semantic


def ghostty(mode):
    t, name = P[mode], f"HUDdy-macOS-{mode.title()}"
    head = [
        f"# HUDdy macOS {mode.title()} for Ghostty {P['version']}. MIT, David P. Rush.",
        "# Follow macOS with: theme = light:HUDdy-macOS-Light,dark:HUDdy-macOS-Dark",
    ]
    rows = [f"palette = {i}={c}" for i, c in enumerate(t["ansi"])]
    rows += [
        f"background = {t['window']}",
        f"foreground = {t['text']}",
        f"cursor-color = {t['accent']}",
        f"cursor-text = {t['window'] if mode == 'dark' else '#ffffff'}",
        f"selection-background = {t['selected']}",
        f"selection-foreground = {t['text']}",
        f"split-divider-color = {t['borderStrong']}",
    ]
    (ROOT / "ghostty" / name).write_text("\n".join(head + rows) + "\n")


VSCODE.mkdir(parents=True, exist_ok=True)
for mode in ("dark", "light"):
    ghostty(mode)
    tokens, semantic = syntax(P[mode])
    out = {"$schema": "vscode://schemas/color-theme", "name": f"HUDdy macOS {mode.title()}", "type": mode,
           "semanticHighlighting": True, "colors": workbench(P[mode], mode == "dark"),
           "tokenColors": tokens, "semanticTokenColors": semantic}
    (VSCODE / f"HUDdy-macOS-{mode.title()}-color-theme.json").write_text(json.dumps(out, indent=2) + "\n")
