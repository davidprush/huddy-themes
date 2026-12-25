# HUDdy Themes

A dark heads-up-display colour scheme for Ghostty, VS Code, Obsidian, btop and bpytop. Soft-navy `#080e19` canvas, deeper navy panels, cyan `#5ee1ff` accent, and green, amber and red status colours. The same palette is used by SSHush and NuzeHub TUI. **HUDdy macOS** adds a matched Dark and Light pair in the macOS system colours for Ghostty and VS Code.

This is **HUDdy Themes 1.1**, a colour-only update of 1.0: lifted near-black backgrounds, body text capped at `#c2cfdc`, and ink-high / selection text capped at `#d6e4f2`. Accents, status colours and hues are unchanged. There is no `#ffffff` in any HUDdy or HUDdy Slate file. Selected rows use dark text (`#080e19`) on the accent.

![HUDdy ANSI palette in Ghostty](screenshots/ghostty-huddy-palette.png)

![HUDdy in Visual Studio Code](screenshots/vscode-huddy.png)

The source of truth is [HUDdy Soft Contrast Spec 1.0](docs/HUDdy-Soft-Contrast-Spec-1.0.md). Tokens are listed in [PALETTE.md](PALETTE.md). The [App Design Template 1.1](docs/design-template/App-Design-Template-1.1.md) describes how HUDdy apps are laid out and themed.

## New in 1.4: HUDdy macOS Dark and Light

A matched pair for Ghostty and VS Code in the macOS system colours, the same ones used by the native Mac apps in this family. Dark is a `#1e1e1e` window with the `#0a84ff` accent; Light is `#f5f5f7` with `#007aff`. **Both apps switch between them when macOS changes appearance.** HUDdy and HUDdy Slate are unchanged.

![HUDdy macOS Dark in VS Code](screenshots/vscode-huddy-macos-dark.png)

![HUDdy macOS Light in VS Code](screenshots/vscode-huddy-macos-light.png)

![HUDdy macOS Dark in Ghostty](screenshots/ghostty-huddy-macos-dark.png)

![HUDdy macOS Light in Ghostty](screenshots/ghostty-huddy-macos-light.png)

Download from [Releases](https://github.com/davidprush/huddy-themes/releases):

| File | What it is |
| --- | --- |
| `huddy-macos-ghostty-1.0.0.tar.gz` | Both Ghostty themes and an installer |
| `huddy-macos-vscode-1.0.0.tar.gz` | The VS Code extension and an installer |
| `huddy-macos-theme-1.0.0.vsix` | The VS Code extension alone |

**Ghostty:** unpack and run `zsh install.zsh`. It copies the themes, backs up your config, and adds the line below. By hand, copy [`ghostty/HUDdy-macOS-Dark`](ghostty/HUDdy-macOS-Dark) and [`ghostty/HUDdy-macOS-Light`](ghostty/HUDdy-macOS-Light) to `~/.config/ghostty/themes/` and add the line yourself.

```
theme = light:HUDdy-macOS-Light,dark:HUDdy-macOS-Dark
```

**VS Code:** unpack and run `zsh install.zsh follow`. It installs `davidprush.huddy-macos-theme`, backs up `settings.json`, and adds the settings below. Or run `code --install-extension huddy-macos-theme-1.0.0.vsix` and add them yourself.

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "HUDdy macOS Dark",
"workbench.preferredLightColorTheme": "HUDdy macOS Light"
```

The extension is not on the Marketplace yet. Every colour is listed in the [HUDdy macOS palette](docs/HUDdy-macOS-Palette.md), and the generator is in [`source/macos/`](source/macos/).

## New in 1.3: HUDdy Slate, complete (still opt-in)

1.3 finishes HUDdy Slate for the three apps: a publishable VS Code extension **`davidprush.huddy-slate-theme` 1.3.0**
(icon, README, CHANGELOG, MIT license, packaged `.vsix`), an installable Obsidian theme folder **HUDdy Slate** 1.3.0,
and the confirmed-complete Ghostty theme `HUDdy-Slate`. Selected rows use dark `#090e18` text on the `#78c8dc` accent.
**HUDdy is still the default and every HUDdy file is byte-identical to 1.2.**

Install with one paste block per app: [`slate-ghostty.zsh`](paste-blocks/slate-ghostty.zsh),
[`slate-vscode.zsh`](paste-blocks/slate-vscode.zsh), [`slate-obsidian.zsh`](paste-blocks/slate-obsidian.zsh). They read
`~/Downloads/huddy-themes-1.3.zip` and **never change your active theme**. Full steps, and how to publish the extension
to the Marketplace, are in [HUDdy-Slate-Install-Guide.md](HUDdy-Slate-Install-Guide.md).

![HUDdy Slate in VS Code](screenshots/vscode-huddy-slate.png)

## New in 1.2: HUDdy Slate (opt-in) and seven more tools

**HUDdy stays the default.** 1.2 adds **HUDdy Slate**, a calmer opt-in alternate (frame `#06090f`, panels `#090e18`,
body `#d9e4f1`, accent `#78c8dc` with dark `#090e18` text on it), and themes for **bat, delta, eza, lazygit, fzf, Atuin
and yazi** in both HUDdy and HUDdy Slate. Every HUDdy 1.1 file (Ghostty, btop, bpytop, Obsidian, VS Code) is
byte-identical to 1.1; each gains a Slate file next to it. No `#ffffff` anywhere.

The [`huddy-themes-1.2.zsh`](paste-blocks/huddy-themes-1.2.zsh) paste block installs the Slate files and the new tools'
themes from `~/Downloads/huddy-themes-1.2.zip` and **changes no active theme**: it prints one opt-in line per app.
The 1.1 paste blocks are unchanged and still install (and select) HUDdy.

| Tool | HUDdy | HUDdy Slate | Where it goes / how to opt in |
|---|---|---|---|
| Ghostty | `ghostty/HUDdy` | `ghostty/HUDdy-Slate` | `~/.config/ghostty/themes/`; `theme = HUDdy-Slate` |
| btop / bpytop | `btop/huddy.theme`, `bpytop/huddy.theme` | `*/huddy-slate.theme` | `themes/`; `color_theme` |
| Obsidian | `obsidian/HUDdy/` | `obsidian/HUDdy-Slate/` | vault `.obsidian/themes/` |
| VS Code | `vscode/huddy-theme/` | `vscode/huddy-slate-theme/` | separate extension `davidprush.huddy-slate-theme` |
| bat | `bat/HUDdy.tmTheme` | `bat/HUDdy-Slate.tmTheme` | `$(bat --config-dir)/themes/`, `bat cache --build`; `BAT_THEME` |
| delta | `delta/huddy.gitconfig` | `delta/huddy-slate.gitconfig` | `[include] path = ...`; `features = huddy-slate` |
| eza | `eza/huddy.yml` | `eza/huddy-slate.yml` | as `~/.config/eza/theme.yml` |
| lazygit | `lazygit/huddy.yml` | `lazygit/huddy-slate.yml` | merge into `config.yml`, or `LG_CONFIG_FILE=a,b` |
| fzf | `fzf/huddy.fzfrc` | `fzf/huddy-slate.fzfrc` | `FZF_DEFAULT_OPTS_FILE` |
| Atuin | `atuin/huddy.toml` | `atuin/huddy-slate.toml` | `~/.config/atuin/themes/`; `[theme] name` |
| yazi | `yazi/huddy.yazi/` | `yazi/huddy-slate.yazi/` | `~/.config/yazi/flavors/`; `[flavor] dark` |

All files are generated by the `huddy-theme` 0.2.0 Python package (`python -m huddy_theme.pack <folder>`); see
[source/README-1.2.md](source/README-1.2.md).

## Features

- One palette, generated once, copied into every target app so the colours match exactly.
- Ghostty 16-colour theme, cursor, selection and split colours.
- VS Code colour theme `davidprush.huddy-theme` (workbench, terminal ANSI, TextMate and semantic tokens).
- Obsidian community-format dark theme (`manifest.json` + `theme.css`).
- btop and bpytop themes, including graph gradients.
- Paste-once installers for macOS, safe to run again (existing files are backed up before a change).

## Requirements

- macOS is the intended platform for the paste-block installers (`base64 -D`, Ghostty paths, `code` CLI).
- [Ghostty](https://ghostty.org) 1.1 or newer for the terminal theme (recommended).
- Visual Studio Code, Obsidian, btop and/or bpytop, depending on which themes you install.
- No Python runtime is required to install or use the themes. Python is only needed if you regenerate them from `source/`.

Ollama and LM Studio are not used by these themes. The paste blocks report dock, Ollama and swap status first, then continue either way.

## Install

Each app has a paste block in [`paste-blocks/`](paste-blocks/). Working files go in `${TMPDIR:-/tmp}/huddy-themes-1.1`. Nothing is downloaded. Each file is checked with `shasum -a 256` before it is used. A file is only rewritten when its content would change, and is backed up first as `<file>.huddy-backup.<time>`.

Paste each block whole into zsh in Ghostty. It runs in a subshell, stops at the first error and leaves your shell as it was.

You can also copy the theme files by hand, as below.

### Ghostty

Copy [`ghostty/HUDdy`](ghostty/HUDdy) to `~/.config/ghostty/themes/HUDdy` and add `theme = HUDdy` to `~/.config/ghostty/config` (or `config.ghostty`). Or paste [`paste-blocks/huddy-ghostty.zsh`](paste-blocks/huddy-ghostty.zsh).

Then run `ghostty +list-themes` and confirm `HUDdy (user)` is listed. Restart Ghostty, or reload the config, to apply it.

### Visual Studio Code

The extension id is **`davidprush.huddy-theme`**.

- From the Marketplace: Extensions ‣ search for **HUDdy** ‣ Install, then Command Palette ‣ **Preferences: Color Theme** ‣ **HUDdy**.
- From this repo, package and install the extension in `vscode/huddy-theme/` (or install a built `.vsix` of version 1.0.1 if you have one):

```zsh
# if you have vsce
npx @vscode/vsce package --cwd vscode/huddy-theme
code --install-extension vscode/huddy-theme/huddy-theme-1.0.1.vsix
```

Or paste [`paste-blocks/huddy-vscode.zsh`](paste-blocks/huddy-vscode.zsh).

Semantic highlighting is on, so languages with a semantic token provider (TypeScript, Python with Pylance, Rust, Go and others) get richer colouring for types, parameters and read-only values.

### Obsidian

Copy [`obsidian/HUDdy/`](obsidian/HUDdy/) into `<your vault>/.obsidian/themes/HUDdy/`, then pick **HUDdy** in Settings → Appearance → Themes. Or paste [`paste-blocks/huddy-obsidian.zsh`](paste-blocks/huddy-obsidian.zsh). Dark mode only: if Obsidian is set to Light, it uses its own light colours.

![HUDdy in Obsidian](screenshots/obsidian-huddy.png)

### btop and bpytop

Copy [`btop/huddy.theme`](btop/huddy.theme) to `~/.config/btop/themes/huddy.theme` and set `color_theme = "huddy"` in `~/.config/btop/btop.conf`.

Copy [`bpytop/huddy.theme`](bpytop/huddy.theme) to `~/.config/bpytop/themes/huddy.theme` and set `color_theme="+huddy"` in `~/.config/bpytop/bpytop.conf`.

Or paste [`paste-blocks/huddy-bpytop-btop.zsh`](paste-blocks/huddy-bpytop-btop.zsh). Run them inside Ghostty with the HUDdy Ghostty theme for the same chrome.

![btop with the HUDdy theme](screenshots/btop-huddy-cpu.png)

![bpytop with the HUDdy theme](screenshots/bpytop-huddy-cpu.png)

## Palette

| Role | Colour |
| --- | --- |
| Background | `#080e19` |
| Surface / panels | `#0d192c` / `#112138` |
| Body text | `#c2cfdc` |
| Ink-high (headings, ANSI 15, selection text) | `#d6e4f2` |
| Muted text | `#7d93ad` |
| Accent cyan | `#5ee1ff` |
| Text on accent | `#080e19` |
| Selected tint | `#142c3d` |
| OK / warn / danger | `#3dffa8` / `#ffb547` / `#ff5470` |

Body text on the background is 12.19:1; ink-high on the selected tint is 9.09:1; text on accent is 12.59:1. The full token table and ANSI palette are in [PALETTE.md](PALETTE.md).

### Truecolor note

Ghostty and the VS Code integrated terminal use the 24-bit values above. Over ssh, forward `COLORTERM=truecolor` (or use a terminal that SSHush and NuzeHub TUI already detect, such as Ghostty) so `#080e19` arrives exact. `NO_COLOR` should be left unset if you want the theme colours.

## Configuration

- **Ghostty:** `theme = HUDdy` in `~/.config/ghostty/config`. The paste block wraps this in a managed `# >>> huddy-theme >>>` section so a second paste replaces it rather than duplicating it.
- **VS Code:** Color Theme ‣ HUDdy. The workbench and terminal colours come from `vscode/huddy-theme/themes/HUDdy-color-theme.json`.
- **Obsidian:** Settings → Appearance → Themes ‣ HUDdy (dark mode).
- **btop / bpytop:** `color_theme` as above. Selected process rows use the accent with dark text.

## Troubleshooting

- **Ghostty still shows another theme.** A config in `~/Library/Application Support/com.mitchellh.ghostty/` loads later than `~/.config/ghostty/config`. Check `ghostty +show-config` and that `theme = HUDdy` is the last theme line.
- **VS Code theme does not appear.** Confirm the extension id is `davidprush.huddy-theme` and that you selected the **HUDdy** colour theme, not only installed the extension.
- **Obsidian looks light.** Switch Obsidian itself to dark mode; this theme does not provide a light variant.
- **btop or bpytop still uses the default.** Confirm the theme file is in the `themes/` folder named `huddy.theme` and that `color_theme` matches the names above, then restart the app.
- **Colours look washed out over ssh.** The remote session may be 256-colour only. Use Ghostty and ensure truecolor is advertised (`echo $COLORTERM` should be `truecolor`).

## Project structure

```
ghostty/               # Ghostty theme file + LICENSE
vscode/huddy-theme/    # VS Code extension (davidprush.huddy-theme)
vscode/huddy-macos-theme/  # VS Code extension (davidprush.huddy-macos-theme)
obsidian/HUDdy/        # Obsidian community theme
btop/  bpytop/         # huddy.theme for each
paste-blocks/          # macOS zsh installers
screenshots/           # Ghostty, VS Code, Obsidian, btop, bpytop
source/                # palette + generators
source/macos/          # HUDdy macOS palette, generator, checks and packaging
docs/                  # Soft Contrast spec
docs/design-template/  # App Design Template 1.1
PALETTE.md             # token table
```

## Contributing

Theme files are generated from [`source/palette.py`](source/palette.py) by [`source/gen.py`](source/gen.py). Edit the palette (or the Soft Contrast spec), regenerate, and check that no HUDdy or HUDdy Slate file contains `#ffffff` and that accents are unchanged. Please keep the four apps in lock-step.

```zsh
python3 source/gen.py    # from the repo root, after reading source/gen.py
```

HUDdy macOS has its own palette and generator:

```zsh
python3 source/macos/build.py
python3 source/macos/check-ghostty.py
python3 source/macos/check-vscode.py
bash source/macos/package.sh    # release files, in dist/
```

## License

MIT, Copyright (c) 2026 David P. Rush. See [LICENSE](LICENSE). Individual theme folders also include a copy of the license.
