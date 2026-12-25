# HUDdy Themes 1.4 — Changes

Adds **HUDdy macOS Dark and Light 1.0.0**, a matched pair in the macOS system colours that follows the macOS appearance.
HUDdy stays the default, HUDdy Slate stays opt-in, and none of their theme files changed.

- **Ghostty:** `ghostty/HUDdy-macOS-Dark` and `ghostty/HUDdy-macOS-Light`.
- **VS Code:** `davidprush.huddy-macos-theme` 1.0.0, one extension with both themes. Not on the Marketplace yet.
- **Release files:** `huddy-macos-ghostty-1.0.0.tar.gz`, `huddy-macos-vscode-1.0.0.tar.gz` and
  `huddy-macos-theme-1.0.0.vsix`, with `SHA256SUMS`.
- **Source:** palette, generator, contrast checks and packaging in `source/macos/`; colours in
  `docs/HUDdy-macOS-Palette.md`.
- **Older notes:** private machine and account names removed from the Slate guide, its generator, the Soft Contrast spec,
  one test comment and one evidence file.

# HUDdy Themes 1.3.1 - Changes (fix round 2)

- **Swap STOP:** the three Slate paste blocks (slate-ghostty.zsh, slate-vscode.zsh, slate-obsidian.zsh) now stop, exit 5,
  with `STOP: swap is in use` and a hint when `sysctl vm.swapusage` shows used above 0.00M (or cannot be read), before
  the zip is opened. Docked and Ollama stay report-only. The blocks read `/usr/sbin/sysctl` by absolute path with no
  override; `test-slate-blocks.zsh` stubs the reading only in its own test copies and also runs a shipped block as is.
- **Guide:** global-PAT wording corrected (Microsoft is retiring global PATs; the VS Code docs say Dec 1, 2026, the
  Azure DevOps update of Oct 23 and the Microsoft Learn PAT page say Jan 27, 2027; the token route may stop at any
  point; Route A, web upload with no token, first). Sign in to the Marketplace publisher page in Brave.
- Theme files, the .vsix and every HUDdy file are unchanged (HUDdy byte-identical to 1.2).

# HUDdy Themes 1.3 — Changes

Completes the **HUDdy Slate** family the way HUDdy was done. **Slate stays opt-in everywhere; HUDdy stays the default.**
Every HUDdy file is byte-identical to 1.2. Palette: Ops-Brief-S24-HUDdy-Slate.md section 2 (accent `#78c8dc`,
background `#090e18`, body `#d9e4f1`, dark text on the accent, no `#ffffff`).

- **VS Code:** `davidprush.huddy-slate-theme` 1.3.0 is now a complete, publishable extension with the same structure as
  `davidprush.huddy-theme`: 128x128 icon `icon-huddy-slate.png`, README, CHANGELOG, MIT license (David Rush),
  `.vscodeignore`, and the packaged `vscode/huddy-slate-theme-1.3.0.vsix` (`@vscode/vsce` 4.1.1). Selected list rows,
  the Command Palette's focused row and menu selections now use dark `#090e18` text on the accent (1.2 used a tint).
  Not published.
- **Obsidian:** `obsidian/HUDdy-Slate/` 1.3.0 is installable and submission-ready: `theme.css`, `manifest.json`,
  `versions.json`, README, LICENSE and a 512x288 `screenshot.png`. Active file, selected suggestion and menu rows use
  dark text on the accent; callouts are flat surface panels with a hairline; the modal backdrop is the Slate glass.
- **Ghostty:** `ghostty/HUDdy-Slate` is unchanged from 1.2 and confirmed complete (palette 0-15, background,
  foreground, cursor colour and text, selection background and foreground, split divider).
- **Paste blocks (one per app):** `paste-blocks/slate-ghostty.zsh`, `slate-vscode.zsh`, `slate-obsidian.zsh`. Each
  reads `huddy-themes-1.3.zip`, checks its MANIFEST and the block's own checksums, installs only, never changes the
  active theme, and ends in PASS or STOP with a hint. `test-slate-blocks.zsh` tests them in throwaway homes.
- **Guide:** `HUDdy-Slate-Install-Guide.md` (install steps and the Marketplace publishing guide).
- **Screenshots:** real Ghostty, VS Code and Obsidian screenshots of Slate in `screenshots/`.
- **Tools:** `source/slate13.py` (palette, icon, hue guard and `#ffffff` guard), `source/blocks13.py`,
  `source/guide13.py`.

# HUDdy Themes 1.2 — Changes

Additive release. **HUDdy remains the default**; nothing that 1.1 installed changes.

- **HUDdy Slate (opt-in alternate):** Brief S24 §2 palette — frame `#06090f`, background / panel `#090e18`, surface
  `#10192b`, panel-2 `#16233c`, body `#d9e4f1`, ink-high `#e2ebf6`, muted `#7d93ad`, secondary `#93a8bf`, accent
  `#78c8dc`, text on accent `#090e18`, pane border `#355866`, bracket `#5c9aab`, hairline `#162139`, selected tint
  `#1a2a3d`, status `#3dffa8` / `#ffb547` / `#ff5470`, bright cyan `#a0d8e6`. Slate files for Ghostty, btop, bpytop,
  Obsidian (`HUDdy-Slate` 1.2.0) and VS Code (`davidprush.huddy-slate-theme` 1.2.0, a separate extension).
- **New exporters:** bat (TextMate `.tmTheme`, also used by delta and yazi), delta (gitconfig feature), eza
  (`theme.yml`), lazygit (`gui.theme`), fzf (options file), Atuin (theme TOML) and yazi (flavor) — each in HUDdy and
  HUDdy Slate.
- **Generated from code:** every file comes from `huddy-theme` 0.2.0 (`huddy_theme.pack`). The 1.1 files it produces
  (`ghostty/HUDdy`, `btop/huddy.theme`, `bpytop/huddy.theme`, `obsidian/HUDdy/theme.css` + `manifest.json`,
  `vscode/huddy-theme/package.json` + `themes/HUDdy-color-theme.json`) are byte-identical to 1.1.
- **Paste block:** `paste-blocks/huddy-themes-1.2.zsh` installs Slate + the new tools' files from the zip, verifies
  the zip's MANIFEST first, is safe to paste again, and changes no active theme. `test-themes-1.2.zsh` tests it (fresh,
  upgrade from 1.1, rerun, missing zip, tampered zip).
- No `#ffffff` in any file; no date-first file names.

# HUDdy Themes 1.1 — Changes

Colour-only update of HUDdy Themes 1.0. Source of truth: HUDdy Soft Contrast Spec 1.0 (sha256 `8626a226adcd441356bd87a21b5db5a5e345997084d33602a7e440978686e5f9`). No hue shift beyond ±2°, no accent or status-colour changes, and no `#ffffff` left in any theme file.

## Tokens that changed

| Token | 1.0 | 1.1 |
|---|---|---|
| Background | `#03060b` | `#080e19` |
| Surface | `#0a1322` | `#0d192c` |
| Panel | `#0f1c30` | `#112138` |
| Foreground (body text) | `#d6e4f2` | `#c2cfdc` |
| Ink-high / ANSI 15 / selection text | `#ffffff` | `#d6e4f2` |
| Hairline | `#172634` | `#1b2e41` |
| Text on accent | `#03060b` | `#080e19` |

Everything else is unchanged, including `selected_bg` / `selected_fg` in btop and bpytop (accent on the selected tint) and the 1.0 graph gradients.

## Per app

- **Ghostty 1.1:** background, foreground, cursor text, selection foreground and ANSI 15 updated as in the spec §4.1 table.
- **btop / bpytop 1.1:** `main_bg`, `main_fg`, and btop `meter_bg` only.
- **Obsidian 1.1.0:** manifest version 1.1.0; background, surface, panel, hairline, body, bold/ink-high and text-on-accent tokens; `versions.json` added (`1.0.0` and `1.1.0`, both `minAppVersion` 1.0.0).
- **VS Code `davidprush.huddy-theme` 1.0.1:** same extension ID as 1.0.0. Workbench, terminal and token colours follow spec §4.3 and §4.1. The integrated terminal now uses the solid selected-tint background with ink-high text, and cursor text is `#080e19`. Packaged as `huddy-theme-1.0.1.vsix` with `vsce`; not published.

## What you need to do to ship the community updates

These steps are yours; nothing in this pack was pushed or published.

### VS Code 1.0.1 (update the existing listing)

1. Use `vscode/huddy-theme-1.0.1.vsix` from this pack (sha256 is in `SHA256SUMS.txt`), or paste the VS Code block to recreate it in `${TMPDIR:-/tmp}/huddy-themes-1.1/`.
2. Open https://marketplace.visualstudio.com/manage/publishers/davidprush and sign in as the `davidprush` publisher.
3. On the existing **HUDdy** row, click **⋯**, then **Update**, and upload `huddy-theme-1.0.1.vsix`. Do not create a new extension.
4. Wait until the row shows version **1.0.1**. A version number can never be reused.

Microsoft retires PAT-based `vsce publish` on 1 December 2026. The web upload needs no token. See the install guide, Step 5, Route A.

### Obsidian community theme 1.1.0

1. In your public theme repo (the one used for 1.0.0, or a new repo if you have not submitted yet), put `manifest.json` (version `1.1.0`), `theme.css`, `versions.json`, `README.md`, `LICENSE` and `screenshot.png` at the root.
2. Create a GitHub release whose tag is exactly `1.1.0` (do not reuse `1.0.0`). Attach `manifest.json` and `theme.css`.
3. If the theme is already in the Community directory, the new release is the update. If it is not, sign in at https://community.obsidian.md, link GitHub, and add the theme from the repo.

## Paste blocks

Working folder is `${TMPDIR:-/tmp}/huddy-themes-1.1`. Pre-check (docked, Ollama, swap) still runs first and is report-only. Existing theme files are backed up before overwrite. Decode remains `base64 -D`. No fixed volume path and no `~/Desktop`.
