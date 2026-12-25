# HUDdy macOS for VS Code

A matched pair of colour themes in the macOS system colours. Dark uses a `#1e1e1e` editor with the `#0a84ff` accent; Light uses `#f5f5f7` with `#007aff`. VS Code switches between them when macOS changes appearance.

![HUDdy macOS Dark in VS Code](https://raw.githubusercontent.com/davidprush/huddy-themes/main/screenshots/vscode-huddy-macos-dark.png)

![HUDdy macOS Light in VS Code](https://raw.githubusercontent.com/davidprush/huddy-themes/main/screenshots/vscode-huddy-macos-light.png)

![A diff in Dark and Light](https://raw.githubusercontent.com/davidprush/huddy-themes/main/screenshots/vscode-huddy-macos-diff.png)

The integrated terminal uses the same 16 colours as the [Ghostty theme](https://github.com/davidprush/huddy-themes/tree/main/ghostty). Every value is in [the palette](https://github.com/davidprush/huddy-themes/blob/main/docs/HUDdy-macOS-Palette.md).

## Features

- **HUDdy macOS Dark** and **HUDdy macOS Light** in one extension.
- Covers the editor, sidebar, tabs, status bar, terminal, inputs, lists, Git colours, diffs and merge views.
- Syntax colours for Swift, TypeScript, Python, shell, JSON, Markdown and C++, with semantic highlighting on. Metal files use the C++ colours when you add `"files.associations": { "*.metal": "cpp" }`.
- Syntax text reaches at least 4.5:1 on the editor, the current line and changed lines in diffs. It reaches at least 3:1 over selections, search matches and changed words.

## Requirements

- Visual Studio Code 1.103 or newer.

## Install

Download `huddy-macos-theme-1.0.0.vsix` from [Releases](https://github.com/davidprush/huddy-themes/releases), then:

```zsh
code --install-extension huddy-macos-theme-1.0.0.vsix
```

To install and turn on automatic switching in one step on a Mac, unpack `huddy-macos-vscode-1.0.0.tar.gz` from the same release and run `zsh install.zsh follow` in its folder. It backs up `settings.json` first.

## Follow the macOS appearance

Add these to your `settings.json` (Command Palette, **Preferences: Open User Settings (JSON)**):

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "HUDdy macOS Dark",
"workbench.preferredLightColorTheme": "HUDdy macOS Light"
```

To stay on one look, turn `window.autoDetectColorScheme` off and pick a theme with **Preferences: Color Theme**.

## Troubleshooting

- **The theme does not follow macOS.** `window.autoDetectColorScheme` must be on. A workspace setting can override your user setting.
- **Some colours differ.** Check `workbench.colorCustomizations` and `editor.tokenColorCustomizations` in your settings. They apply on top of any theme.

## Source

This extension is part of [HUDdy Themes](https://github.com/davidprush/huddy-themes). It is generated from the palette in [`source/macos/`](https://github.com/davidprush/huddy-themes/tree/main/source/macos). Report problems in [Issues](https://github.com/davidprush/huddy-themes/issues).

## License

MIT, Copyright (c) 2026 David P. Rush. See [LICENSE](https://github.com/davidprush/huddy-themes/blob/main/LICENSE).

Visual Studio Code and macOS are trademarks of their owners. This project is not affiliated with either.
