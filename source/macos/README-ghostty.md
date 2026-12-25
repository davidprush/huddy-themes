# HUDdy macOS for Ghostty

A matched pair of Ghostty themes in the macOS system colours. Dark uses a `#1e1e1e` window with the `#0a84ff` accent; Light uses `#f5f5f7` with `#007aff`. Ghostty switches between them when macOS changes appearance.

![HUDdy macOS Dark in Ghostty](https://raw.githubusercontent.com/davidprush/huddy-themes/main/screenshots/ghostty-huddy-macos-dark.png)

![HUDdy macOS Light in Ghostty](https://raw.githubusercontent.com/davidprush/huddy-themes/main/screenshots/ghostty-huddy-macos-light.png)

The captures are from a real display, so blues look slightly lighter than their exact values. The same colours are used by the [VS Code theme](https://github.com/davidprush/huddy-themes/tree/main/vscode/huddy-macos-theme) and the Dark and Light looks of the native app suite. Every value is in [PALETTE.md](PALETTE.md).

## Features

- Two themes, `HUDdy-macOS-Dark` and `HUDdy-macOS-Light`, that follow the macOS appearance.
- All 16 terminal colours, plus background, text, cursor, selection and split lines.
- Text and terminal colours reach at least 4.5:1 on the window in both modes. The one exception, Dark ANSI 0, is explained in [PALETTE.md](PALETTE.md).

## Requirements

- [Ghostty](https://ghostty.org) 1.1 or newer.

## Install

Copy both files from [`themes/`](themes/) to `~/.config/ghostty/themes/`, then add this line to the end of `~/.config/ghostty/config`:

```
theme = light:HUDdy-macOS-Light,dark:HUDdy-macOS-Dark
```

From this unpacked release, that is:

```zsh
mkdir -p ~/.config/ghostty/themes
cp themes/HUDdy-macOS-* ~/.config/ghostty/themes/
```

Reload with **Cmd+Shift+,** or open a new window. `ghostty +list-themes` lists both as `(user)`.

Or run `zsh install.zsh`. It copies the themes, adds one marked block to your config, backs up the config first, and is safe to run again.

To stay on one look, name it: `theme = HUDdy-macOS-Dark`.

## Troubleshooting

- **Another theme still shows.** The last `theme` line wins. `~/.config/ghostty/config.ghostty` and the files in `~/Library/Application Support/com.mitchellh.ghostty/` can load after `config`. `ghostty +show-config | grep '^theme'` shows the one in use.
- **Colours are off over SSH.** The remote program may be limited to 256 colours. Check that `echo $COLORTERM` prints `truecolor`.

## Source

This is part of [HUDdy Themes](https://github.com/davidprush/huddy-themes). Both HUDdy macOS packages are generated from one palette in [`source/macos/`](https://github.com/davidprush/huddy-themes/tree/main/source/macos). Report problems in [Issues](https://github.com/davidprush/huddy-themes/issues).

## License

MIT, Copyright (c) 2026 David P. Rush. See [LICENSE](LICENSE).

Ghostty and macOS are trademarks of their owners. This project is not affiliated with either.
