"""HUDdy Themes 1.3: write HUDdy-Slate-Install-Guide.md (HUDdy Themes 1.1 guide style) with the three paste blocks inlined
and the checksums of the files they install.   Usage: python3 source/guide13.py   (run from the pack root)
"""
import hashlib
from pathlib import Path

R = Path('.')


def sha(p):
    return hashlib.sha256((R / p).read_bytes()).hexdigest()


def block(name):
    return (R / 'paste-blocks' / name).read_text().rstrip('\n')


VSIX = 'vscode/huddy-slate-theme-1.3.0.vsix'
VSIX_SIZE = (R / VSIX).stat().st_size
FILES = ['ghostty/HUDdy-Slate', 'obsidian/HUDdy-Slate/manifest.json', 'obsidian/HUDdy-Slate/theme.css', VSIX,
         'vscode/huddy-slate-theme/package.json', 'vscode/huddy-slate-theme/themes/HUDdy-Slate-color-theme.json',
         'vscode/huddy-slate-theme/icon-huddy-slate.png', 'paste-blocks/slate-ghostty.zsh',
         'paste-blocks/slate-vscode.zsh', 'paste-blocks/slate-obsidian.zsh', 'paste-blocks/test-slate-blocks.zsh']
TICKS = '```'

g = f'''# HUDdy Themes 1.3: HUDdy Slate Install and Publish Guide

*Built and checked on the build Mac on Tue Dec 1, 2026, early afternoon ET. Palette: Ops-Brief-S24-HUDdy-Slate.md section 2 (accent `#78c8dc`, background `#090e18`, body `#d9e4f1`, dark `#090e18` text on the accent, no `#ffffff`). HUDdy Themes 1.3 completes the HUDdy Slate family the way HUDdy was done. Every HUDdy file is byte-identical to 1.2.*

**HUDdy Slate is opt-in, everywhere.** None of these blocks selects it. Each one installs the files, proves your active theme did not change, and prints one line telling you how to switch if you want to. HUDdy stays the default.

| App | What you get | Paste block installs to | How I checked it |
|---|---|---|---|
| **Ghostty** | `HUDdy-Slate` theme: 16-colour palette, background, text, cursor colour and cursor text, selection background and text, split lines | `~/.config/ghostty/themes/HUDdy-Slate` (your config is never edited) | Ghostty 1.4.0 `+list-themes` shows it and `+validate-config` accepts `theme = HUDdy-Slate`; real Ghostty screenshot; hue and `#ffffff` guards pass |
| **VS Code** | `davidprush.huddy-slate-theme` 1.3.0, a separate Marketplace-ready extension with its own icon, README, MIT license and CHANGELOG. Selected rows, the Command Palette and menus use dark text on the accent. | installed from the pack's `.vsix` with `code --install-extension`; a copy is kept in `~/.config/huddy-themes/1.3/` for the Marketplace upload | Packaged with `@vscode/vsce` 4.1.1; installed into VS Code 1.148.0 with a throwaway home; real screenshots (editor and explorer, and the Command Palette) |
| **Obsidian** | `HUDdy Slate` community-format theme (`manifest.json` + `theme.css`), dark mode, plus `versions.json`, README, LICENSE and a 512x288 `screenshot.png` | `<vault>/.obsidian/themes/HUDdy Slate/`; `appearance.json` (your `cssTheme`) is not touched, proven by checksum | Loaded in Obsidian 1.15.1 with a throwaway vault; real screenshot (active file, callout, checkboxes, code, tag) |

Screenshots are in `screenshots/` (`ghostty-huddy-slate.png`, `vscode-huddy-slate.png`, `vscode-huddy-slate-palette.png`, `obsidian-huddy-slate.png`). Every block was pasted into an interactive zsh on the build Mac with throwaway home folders: fresh, again, a missing zip, a file that is not a zip, and two kinds of tampered zip. The test is `paste-blocks/test-slate-blocks.zsh`.

---

## Before you paste

- **Put `huddy-themes-1.3.zip` in `~/Downloads`.** The blocks read the themes from the zip, so they stay short. If it lives somewhere else, put `HUDDY_ZIP=/path/to/huddy-themes-1.3.zip` on the line before the block (or `export` it). You can check the zip first: `cd ~/Downloads && shasum -a 256 -c huddy-themes-1.3.zip.sha256`.
- **Each block starts with a pre-check.** Docked (Thunderbolt Bridge) and Ollama are only reported; the themes don't use the network or Ollama. **Swap must be 0.00M:** if `sysctl vm.swapusage` shows any swap in use, the block stops with `STOP: swap is in use` and a hint, before it opens the zip, and nothing changes.
- **Two checks before anything is written.** The block unzips into a private folder under `${{TMPDIR:-/tmp}}`, checks every file against the zip's `MANIFEST.sha256`, then checks the files it installs against checksums written into the block itself. A damaged or edited zip stops with `STOP:` and a hint, and nothing changes. The private folder is removed when the block ends, pass or stop.
- **Safe to paste again.** A file is only rewritten when its content would change, and it's backed up first as `<file>.huddy-backup.<time>`. A second paste prints `already current`.
- **Your active theme never changes.** The VS Code block never edits `settings.json`, the Obsidian block checks `appearance.json` before and after (and stops if it ever changed), and the Ghostty block never edits your config.
- Paste each block whole into zsh in Ghostty. It runs in a subshell, stops at the first error and leaves your shell as it was. Each ends in one `PASS:` line, or a `STOP:` line with a `Hint:`.

---

## Step 1 · Ghostty

The block installs `~/.config/ghostty/themes/HUDdy-Slate` and asks Ghostty itself to list the theme and validate a scratch config that uses it. Your Ghostty config is not edited.

*Block file: `paste-blocks/slate-ghostty.zsh` (sha256 `{sha('paste-blocks/slate-ghostty.zsh')}`).*

{TICKS}zsh
{block('slate-ghostty.zsh')}
{TICKS}

**To opt in:** add `theme = HUDdy-Slate` as the last line of your Ghostty config, then press Cmd+Shift+, to reload. To go back, set `theme = HUDdy` again.

**Is the 1.2 file complete? Yes.** `ghostty/HUDdy-Slate` is unchanged from 1.2 and has every key a Ghostty theme needs. Nothing was missing, so no extra file was added.

| Key | Value |
|---|---|
| `palette = 0` to `15` | `#2e3744 #ff5470 #3dffa8 #ffb547 #64d2ff #c792ff #78c8dc #93a8bf` / `#7d93ad #ff879b #77ffc2 #ffcb7e #92e0ff #d8b3ff #a0d8e6 #e2ebf6` |
| `background` / `foreground` | `#090e18` / `#d9e4f1` |
| `cursor-color` / `cursor-text` | `#78c8dc` / `#090e18` (dark text on the accent) |
| `selection-background` / `selection-foreground` | `#1a2a3d` / `#e2ebf6` |
| `split-divider-color` | `#355866` |

![HUDdy Slate in Ghostty](screenshots/ghostty-huddy-slate.png)

---

## Step 2 · VS Code

The block keeps a copy of the `.vsix` in `~/.config/huddy-themes/1.3/` (that's the file you upload in Step 4), finds VS Code's `code` command (on your `PATH`, or inside `/Applications/Visual Studio Code.app`; set `CODE_BIN=` to point elsewhere), installs the extension and checks VS Code lists it. If the same version is already installed, it changes nothing.

*Block file: `paste-blocks/slate-vscode.zsh` (sha256 `{sha('paste-blocks/slate-vscode.zsh')}`).*

{TICKS}zsh
{block('slate-vscode.zsh')}
{TICKS}

**To opt in:** press Cmd+K Cmd+T and pick **HUDdy Slate**. To go back, pick **HUDdy**. Without the `code` command the block stops after keeping the `.vsix`; in VS Code use Extensions, **...**, **Install from VSIX...** and pick it.

![HUDdy Slate in VS Code](screenshots/vscode-huddy-slate.png)

![The Command Palette in HUDdy Slate: dark text on the accent](screenshots/vscode-huddy-slate-palette.png)

---

## Step 3 · Obsidian

The block installs the theme folder `HUDdy Slate` into one vault, or into every vault Obsidian knows if you answer `all`. It reads the vault list from Obsidian's own `obsidian.json`, or you can name the vault with `HUDDY_VAULT=/path/to/vault` (a number from the list works too). It only writes inside `.obsidian/themes/HUDdy Slate/`, and checks that `appearance.json` is byte-identical afterwards.

*Block file: `paste-blocks/slate-obsidian.zsh` (sha256 `{sha('paste-blocks/slate-obsidian.zsh')}`).*

{TICKS}zsh
{block('slate-obsidian.zsh')}
{TICKS}

**To opt in:** Settings, Appearance, Themes, **HUDdy Slate** (base colour scheme Dark). To go back, pick **HUDdy**. If Obsidian was open, reopen Settings so it sees the new theme.

![HUDdy Slate in Obsidian](screenshots/obsidian-huddy-slate.png)

---

## Step 4 · Publish HUDdy Slate to the VS Code Marketplace

**Nothing has been published, and I did not log in to anything.** These are the steps for you.

The extension is built the same way as `davidprush.huddy-theme`:

- publisher `davidprush`, category `Themes`
- a PNG icon, here `icon-huddy-slate.png` (128x128, the HUDdy icon in Slate colours)
- a dark `galleryBanner`, here `#090e18`
- `engines.vscode` `^1.103.0`
- a README in the same layout, a CHANGELOG, and the MIT license under David Rush

Its ID is **`davidprush.huddy-slate-theme`** and its display name is **HUDdy Slate**, version **1.3.0**. It is a **new extension**, separate from HUDdy, so people can install either one. This pack's file is `{VSIX}` ({VSIX_SIZE:,} bytes, sha256 `{sha(VSIX)}`).

> **⚠ Microsoft is retiring global PATs.**
>
> A token for *All accessible organizations*, the kind `vsce publish` has always needed, is a global Personal Access Token, and Microsoft is retiring them. The dates differ: the VS Code publishing docs (code.visualstudio.com/api/working-with-extensions/publishing-extension) say **December 1, 2026**, while the Azure DevOps update of Oct 23 and the Microsoft Learn PAT page say **January 27, 2027**. So the token route (Route B) may stop working at any point. **Use Route A first** (web upload, no token); Trusted Publishing (Route C) is the token-free command-line option.

### Route A · Upload the .vsix on the website (recommended; no token)

1. Run the Step 2 block on the Mac you'll upload from. It keeps the file at `~/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix`; `open -R ~/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix` shows it in Finder. Check it: `shasum -a 256 ~/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix` should print `{sha(VSIX)}`.
2. Open **https://marketplace.visualstudio.com/manage/publishers/davidprush** in **Brave** (your browser) and sign in there with the Microsoft account that owns the `davidprush` publisher (the one you used for HUDdy and KDE Plasma Breeze).
3. Click **+ New extension**, then **Visual Studio Code**. (This is a new extension. Don't use **Update** on the HUDdy row; that would try to replace HUDdy.)
4. Drag in `huddy-slate-theme-1.3.0.vsix`, or click to choose it, and click **Upload**.
5. The Marketplace checks the package. The new **HUDdy Slate** row shows "Verifying" for a few minutes, then version **1.3.0**.

### Route B · `vsce` with a Personal Access Token (may stop working at any point)

Global PATs are being retired (Dec 1, 2026 per the VS Code docs; Jan 27, 2027 per Azure DevOps and Microsoft Learn), so this route can fail without notice; if it does, use Route A. The token is a password: never print it, echo it, save it in a file, leave it in your shell history or paste it into a chat.

1. **Create the token.** At https://dev.azure.com open your organization, click the user-settings icon next to your picture, choose **Personal access tokens**, then **+ New Token**:
   - **Name:** for example `vsce HUDdy Slate`
   - **Organization:** **All accessible organizations** (a single organization gives 401/403 errors from `vsce`; this is the global PAT that is being retired)
   - **Expiration:** the shortest that works for you, for example 7 days
   - **Scopes:** **Custom defined**, **Show all scopes**, **Marketplace**, tick **Manage**

   Click **Create**, then **Copy**. Don't paste it anywhere except the hidden prompt below.
2. **Give it to `vsce` without showing it.** Either let `vsce` prompt for it (it doesn't echo what you paste):

   {TICKS}zsh
   npx --yes @vscode/vsce@latest login davidprush
   {TICKS}

   or read it into the environment with a hidden prompt, for this shell only. `vsce` reads `VSCE_PAT` by itself, so the token never appears on a command line, in `ps` or in your history:

   {TICKS}zsh
   read -s "VSCE_PAT?Azure DevOps token (hidden): "; echo; export VSCE_PAT
   npx --yes @vscode/vsce@latest verify-pat davidprush
   {TICKS}

   Either way you should see "The Personal Access Token verification succeeded for the publisher 'davidprush'." Never put the token after `-p` on a command line, and never `echo $VSCE_PAT`.
3. **Publish the exact .vsix you tested:**

   {TICKS}zsh
   npx --yes @vscode/vsce@latest publish --packagePath ~/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix
   {TICKS}

4. **Clean up:** `unset VSCE_PAT` (if you used `read -s`), or `npx --yes @vscode/vsce@latest logout davidprush` (if you used `login`). Revoke the token on the Personal access tokens page when you're done.

### Route C · Trusted Publishing (token-free command-line publishing)

Microsoft's replacement for PATs publishes from a **GitHub Actions** workflow with no stored secret. It needs a GitHub repo that **you** create and push; I don't push to GitHub.

1. On the publisher page (in Brave) open **Trusted Publishing**, then **Create**. Enter the repository owner `davidprush`, your repo name (for example `huddy-slate-vscode-theme`) and the workflow file name (for example `publish.yml`).
2. In that workflow the job needs `permissions: id-token: write` and runs `npx @vscode/vsce publish --oidc` (add `--packagePath huddy-slate-theme-1.3.0.vsix` for a prebuilt file).
3. For a private repo, run the workflow within 48 hours of creating the policy. The first successful run activates it.

If you publish from Azure Pipelines instead, Microsoft's other token-free route is a Microsoft Entra ID service connection with `vsce publish --azure-credential`. For a theme you update rarely, Route A is simpler.

### Building the package yourself

The project is in this pack at `vscode/huddy-slate-theme/`. Unzip the pack into a folder you keep (not your Desktop), for example `~/Projects/huddy-themes`.

{TICKS}zsh
cd ~/Projects/huddy-themes/huddy-themes-1.3/vscode/huddy-slate-theme
npx --yes @vscode/vsce@latest package --allow-missing-repository --out ../huddy-slate-theme-1.3.0.vsix
code --install-extension ../huddy-slate-theme-1.3.0.vsix --force
{TICKS}

The package step lists the 8 files it includes (LICENSE, changelog, icon, package.json, readme and the theme JSON) and ends with `DONE  Packaged: ../huddy-slate-theme-1.3.0.vsix (8 files, ...)`. A rebuilt `.vsix` has a different checksum from the pack's (zip timestamps) but the same contents.

### Releasing a new version later

1. Edit `themes/HUDdy-Slate-color-theme.json`, raise `"version"` in `package.json` (for example `1.3.1`) and add a `CHANGELOG.md` entry.
2. Package it as above (the file is then `huddy-slate-theme-1.3.1.vsix`) and try it locally with `code --install-extension ... --force`.
3. Upload it: on the publisher page click **...** on the **HUDdy Slate** row, choose **Update**, and upload the new `.vsix` (Route A); or run your Trusted Publishing workflow (Route C).
4. A version number can never be reused, even if you delete that version.

`--allow-missing-repository` is there because `package.json` has no `repository` field, as with HUDdy. If you create a public repo, add `"repository": "https://github.com/davidprush/<repo>"` and drop the flag. Then you can also add a screenshot to the README; the Marketplace needs README images to be `https` URLs or images in a linked repo.

### Checking the listing

- Open https://marketplace.visualstudio.com/items?itemName=davidprush.huddy-slate-theme. It shows the Slate icon, "HUDdy Slate", publisher davidprush, version 1.3.0, the Themes category and the README.
- Run `npx --yes @vscode/vsce@latest show davidprush.huddy-slate-theme`. It prints the published version and date (no login needed).
- In VS Code, search Extensions for `HUDdy Slate`. It can take a few minutes after "Verifying" ends before it shows in search. Install it from there on a Mac without the `.vsix` to confirm, then Cmd+K Cmd+T, **HUDdy Slate**.
- Check the HUDdy listing (`itemName=davidprush.huddy-theme`) still shows its own version. Slate is a separate extension and must not have replaced it.
- On the publisher page, **...**, **Reports** shows installs over time.

---

## Step 5 · Share the Obsidian theme in the Community directory (optional)

`obsidian/HUDdy-Slate/` has everything a submission needs: `manifest.json` (name `HUDdy Slate`, version `1.3.0`, `minAppVersion` `1.0.0`, author David Rush), `versions.json`, `theme.css`, `README.md`, `LICENSE` (MIT) and `screenshot.png` at 512x288. As for HUDdy: you create a public GitHub repo with those files at its root, make a GitHub release tagged exactly `1.3.0` with `manifest.json` and `theme.css` attached, then add it at https://community.obsidian.md. The name can't be changed after submission.

---

## Files and checksums

| File | sha256 |
|---|---|
''' + ''.join(f'| `{f}` | `{sha(f)}` |\n' for f in FILES) + '''
The full list for the whole pack is in `MANIFEST.sha256`. Check it with `shasum -a 256 -c MANIFEST.sha256` inside the unzipped `huddy-themes-1.3` folder.

## Palette

| Role | Colour |
|---|---|
| Frame / background (panels) | `#06090f` / `#090e18` |
| Surface / panel 2 | `#10192b` / `#16233c` |
| Body text / ink-high | `#d9e4f1` / `#e2ebf6` |
| Muted / secondary text | `#7d93ad` / `#93a8bf` |
| Accent (steel cyan) / text on the accent | `#78c8dc` / `#090e18` |
| Pane border / bracket / hairline | `#355866` / `#5c9aab` / `#162139` |
| Selection tint / disabled | `#1a2a3d` / `#2e3744` |
| OK / warn / error | `#3dffa8` / `#ffb547` / `#ff5470` |

No Slate file contains `#ffffff`, and every colour is a palette colour or within 4 degrees of the hue of one. `python3 source/slate13.py guard <files>` reruns the hue guard and the `#ffffff` guard; both also pass on every screenshot.

## Caveats

- **HUDdy Slate is dark only.** No light variant is included.
- **The screenshots were taken with the app windows in the background** (nobody is at the build Mac's keyboard). In VS Code that's why the explorer's selected row shows the selection tint, not the accent; the Command Palette shot shows the focused accent row with dark text. In Ghostty the cursor is drawn as an outline for the same reason.
- **VS Code and Obsidian ran from their official downloads in a scratch folder** with throwaway profiles (`--user-data-dir`), because neither is installed in the build Mac's Applications folder.
- **The `.vsix` copy in `~/.config/huddy-themes/1.3/` is kept on purpose** for the Marketplace upload. Delete it when you no longer need it.
- **ANSI black is the Slate disabled grey `#2e3744`,** not the background, so text printed in "black" stays faintly visible.
'''
(R / 'HUDdy-Slate-Install-Guide.md').write_text(g)
print('wrote HUDdy-Slate-Install-Guide.md', len(g), 'bytes')
