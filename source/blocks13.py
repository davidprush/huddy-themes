"""HUDdy Themes 1.3: write the three HUDdy Slate paste blocks (VS Code, Obsidian, Ghostty) into paste-blocks/.
Each block needs huddy-themes-1.3.zip, checks the zip's MANIFEST.sha256 AND the sha256 of every file it installs
(embedded below, so a zip whose MANIFEST was rewritten still stops), installs Slate as an opt-in file only, and never
changes the active theme.   Usage: python3 source/blocks13.py   (run from the pack root)
"""
import hashlib
from pathlib import Path

R = Path(__file__).resolve().parent.parent


def sha(p):
    return hashlib.sha256((R / p).read_bytes()).hexdigest()


HEAD = r'''( set -e -o pipefail
  cd ~
  echo "== HUDdy Slate for {app} · pre-check (docked and Ollama: report only; swap must be 0.00M)"
  TB=$( {{ /sbin/ifconfig bridge0 2>/dev/null || true; }} | /usr/bin/awk '/status:/ {{print $2}}')
  if [ "$TB" = "active" ]; then echo "docked: yes (Thunderbolt Bridge up)"; else echo "docked: no (Thunderbolt Bridge ${{TB:-absent}}; not needed here)"; fi
  OLL=$( /usr/bin/curl -s -m 3 -o /dev/null -w '%{{http_code}}' http://127.0.0.1:11434/api/version || true )
  if [ "$OLL" = "200" ]; then echo "Ollama: answering (not used by themes)"; else echo "Ollama: not answering here (${{OLL:-no reply}}; not used by themes)"; fi
  SW=$(/usr/sbin/sysctl -n vm.swapusage 2>/dev/null || true)
  echo "swap: ${{SW:-unreadable}}"
  SWU=$(print -r -- "$SW" | /usr/bin/sed -n 's/.*used = \([0-9.]*[KMGT]\).*/\1/p')
  if [ "$SWU" != "0.00M" ]; then
    echo "STOP: swap is in use (used = ${{SWU:-unreadable}}). David's rule: swap must be 0.00M before installing. Nothing changed."
    echo "  Hint: quit heavy apps (browsers, builds, VMs) or restart the Mac until 'sysctl vm.swapusage' shows used = 0.00M, then paste again."
    exit 5
  fi
  ZIP="${{HUDDY_ZIP:-$HOME/Downloads/huddy-themes-1.3.zip}}"
  if [ ! -f "$ZIP" ]; then
    echo "STOP: $ZIP not found. Nothing changed."
    echo "  Hint: save huddy-themes-1.3.zip in Downloads, or paste again with HUDDY_ZIP=/path/to/huddy-themes-1.3.zip in front."
    exit 2
  fi
  TMPB="${{TMPDIR:-/tmp}}"; TMPB="${{TMPB%/}}"
  WORK=$(/usr/bin/mktemp -d "$TMPB/huddy-slate-1.3.XXXXXX")
  trap '/bin/rm -rf "$WORK"' EXIT
  echo "working folder: $WORK"
  /usr/bin/ditto -x -k "$ZIP" "$WORK" 2>/dev/null || {{ echo "STOP: $ZIP is not a readable zip. Nothing changed."; echo "  Hint: download huddy-themes-1.3.zip again."; exit 2; }}
  P="$WORK/huddy-themes-1.3"
  [ -f "$P/MANIFEST.sha256" ] || {{ echo "STOP: $ZIP is not the HUDdy Themes 1.3 zip (no huddy-themes-1.3/MANIFEST.sha256). Nothing changed."; echo "  Hint: check the file name and download it again."; exit 2; }}
  ( cd "$P" && /usr/bin/shasum -a 256 -c --quiet MANIFEST.sha256 >/dev/null 2>&1 ) || {{ echo "STOP: the zip does not match its MANIFEST (damaged or changed). Nothing changed."; echo "  Hint: download huddy-themes-1.3.zip again and check it: shasum -a 256 -c huddy-themes-1.3.zip.sha256"; exit 2; }}
  ( cd "$P" && /usr/bin/shasum -a 256 -c --quiet >/dev/null 2>&1 <<'SUMS'
{sums}
SUMS
  ) || {{ echo "STOP: the {app} files in the zip are not the HUDdy Themes 1.3 files this block expects. Nothing changed."; echo "  Hint: use the huddy-themes-1.3.zip that came with this block (or the block from inside that zip)."; exit 2; }}
  echo "zip: MANIFEST OK ($(/usr/bin/wc -l < "$P/MANIFEST.sha256" | /usr/bin/tr -d ' ') files), {app} files OK"
  N=0; C=0
  put() {{  # put <file in pack> <destination>: write only when it differs; back up first
    if [ -f "$2" ] && /usr/bin/cmp -s "$P/$1" "$2"; then C=$((C+1)); echo "already current: $2"; return 0; fi
    /bin/mkdir -p "$(/usr/bin/dirname "$2")"
    if [ -f "$2" ]; then /bin/cp -p "$2" "$2.huddy-backup.$(/bin/date +%Y%m%d-%H%M%S)"; echo "backup: $2.huddy-backup.*"; fi
    /usr/bin/install -m 644 "$P/$1" "$2"; N=$((N+1)); echo "installed: $2"
  }}
  CFG="${{XDG_CONFIG_HOME:-$HOME/.config}}"; KEEP="$CFG/huddy-themes/1.3"
'''

VSIX = 'vscode/huddy-slate-theme-1.3.0.vsix'
VSCODE = r'''  echo "== keep a copy of the .vsix (the file you upload to the Marketplace)"
  put {vsix} "$KEEP/huddy-slate-theme-1.3.0.vsix"
  echo "== find VS Code's code command"
  CODE="${{CODE_BIN:-}}"
  if [ -z "$CODE" ]; then
    for c in "$(command -v code || true)" "/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" "$HOME/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"; do
      if [ -n "$c" ] && [ -x "$c" ]; then CODE="$c"; break; fi
    done
  fi
  if [ -z "$CODE" ]; then
    echo "STOP: VS Code's code command was not found. The .vsix is kept at $KEEP/huddy-slate-theme-1.3.0.vsix"
    echo "  Hint: install VS Code, or in VS Code use Extensions > ... > Install from VSIX... and pick that file."
    exit 3
  fi
  echo "code: $CODE"
  EXTS=$("$CODE" --list-extensions --show-versions 2>/dev/null || true)  # captured, not piped into grep -q: with pipefail an early grep exit can fail the pipe
  if [[ $'\n'$EXTS$'\n' == *$'\n'davidprush.huddy-slate-theme@1.3.0$'\n'* ]]; then
    echo "VS Code: davidprush.huddy-slate-theme@1.3.0 already installed, nothing changed"
  else
    "$CODE" --install-extension "$KEEP/huddy-slate-theme-1.3.0.vsix" --force >/dev/null 2>&1 || {{ echo "STOP: VS Code could not install the extension."; echo "  Hint: quit VS Code and paste again, or use Install from VSIX... with $KEEP/huddy-slate-theme-1.3.0.vsix"; exit 3; }}
    echo "VS Code: installed davidprush.huddy-slate-theme@1.3.0"
  fi
  EXTS=$("$CODE" --list-extensions --show-versions 2>/dev/null || true)
  [[ $'\n'$EXTS$'\n' == *$'\n'davidprush.huddy-slate-theme@1.3.0$'\n'* ]] || {{ echo "STOP: VS Code does not list davidprush.huddy-slate-theme@1.3.0 after the install."; echo "  Hint: quit VS Code and paste again."; exit 3; }}
  echo "Your colour theme is unchanged (this block never edits settings.json)."
  echo "To opt in: in VS Code press Cmd+K Cmd+T and pick HUDdy Slate. To go back, pick HUDdy."
  echo "PASS: HUDdy Slate for VS Code 1.3.0 is installed (opt-in; active theme unchanged)."
)
'''

OBS = r'''  echo "== which vault?"
  VAULTS=$(/usr/bin/osascript -l JavaScript -e 'function run() {{ ObjC.import("Foundation");
    const h = $.NSProcessInfo.processInfo.environment.objectForKey("HOME").js;
    const s = $.NSString.stringWithContentsOfFileEncodingError(h + "/Library/Application Support/obsidian/obsidian.json", 4, null);
    if (s.isNil()) return ""; return Object.values(JSON.parse(s.js).vaults || {{}}).map(v => v.path).join("\n"); }}' 2>/dev/null || true)
  LIST=("${{(@f)VAULTS}}"); [ -n "$VAULTS" ] || LIST=()
  ANS="${{HUDDY_VAULT:-}}"
  if [ -z "$ANS" ]; then
    if [ ${{#LIST}} -gt 0 ]; then echo "Vaults Obsidian knows on this Mac:"; i=1; for v in "${{LIST[@]}}"; do echo "  $i) $v"; i=$((i+1)); done
      PROMPT="Vault number(s), 'all', or a vault folder path [1]: "
    else echo "No vault list found."; PROMPT="Full path of your vault folder: "; fi
    [ -r /dev/tty ] || {{ echo "STOP: no terminal to ask on. Nothing changed."; echo "  Hint: paste again with HUDDY_VAULT=/path/to/vault in front."; exit 2; }}
    read -r "ANS?$PROMPT" < /dev/tty
    [ -n "$ANS" ] || ANS=1
  fi
  TARGETS=()
  if [ "$ANS" = "all" ]; then TARGETS=("${{LIST[@]}}")
  elif [[ "$ANS" =~ '^[0-9]+( [0-9]+)*$' ]]; then
    for n in ${{=ANS}}; do [ "$n" -ge 1 ] && [ "$n" -le ${{#LIST}} ] || {{ echo "STOP: there is no vault number $n. Nothing changed."; echo "  Hint: pick a number from the list, or give the vault folder path."; exit 2; }}; TARGETS+=("${{LIST[$n]}}"); done
  else TARGETS=("${{ANS/#\~/$HOME}}"); fi
  for V in "${{TARGETS[@]}}"; do
    [ -d "$V/.obsidian" ] || {{ echo "STOP: not an Obsidian vault (no .obsidian folder): $V. Nothing changed in it."; echo "  Hint: open the folder once in Obsidian (Open folder as vault), then paste again."; exit 2; }}
  done
  for V in "${{TARGETS[@]}}"; do
    echo "== vault: $V"
    A="$V/.obsidian/appearance.json"; AS=""; [ -f "$A" ] && AS=$(/usr/bin/shasum -a 256 "$A")
    put obsidian/HUDdy-Slate/manifest.json "$V/.obsidian/themes/HUDdy Slate/manifest.json"
    put obsidian/HUDdy-Slate/theme.css "$V/.obsidian/themes/HUDdy Slate/theme.css"
    if [ -n "$AS" ] && [ "$(/usr/bin/shasum -a 256 "$A")" != "$AS" ]; then echo "STOP: appearance.json changed while installing. It should not."; echo "  Hint: restore it from Obsidian (Settings > Appearance) and report this."; exit 4; fi
    echo "appearance.json: untouched (your active theme is unchanged)"
  done
  if /usr/bin/pgrep -qx Obsidian; then echo "Obsidian is open: the theme appears in Settings > Appearance > Themes (reopen Settings if needed)."; fi
  echo "To opt in: Settings > Appearance > Themes > HUDdy Slate (Base color scheme: Dark). To go back, pick HUDdy or Default."
  echo "PASS: HUDdy Slate for Obsidian 1.3.0 is in ${{#TARGETS}} vault(s) (opt-in; active theme unchanged)."
)
'''

GHOSTTY = r'''  echo "== Ghostty theme file"
  put ghostty/HUDdy-Slate "$CFG/ghostty/themes/HUDdy-Slate"
  G=""; for c in "$(command -v ghostty || true)" /Applications/Ghostty.app/Contents/MacOS/ghostty; do if [ -n "$c" ] && [ -x "$c" ]; then G="$c"; break; fi; done
  if [ -n "$G" ]; then
    THEMES=$("$G" +list-themes --plain 2>/dev/null || true)  # captured: grep -q in a pipe ends early, Ghostty gets SIGPIPE, pipefail stops the block
    [[ $'\n'$THEMES == *$'\n'HUDdy-Slate\ \(user\)* ]] || {{ echo "STOP: Ghostty does not list HUDdy-Slate."; echo "  Hint: check $CFG/ghostty/themes/HUDdy-Slate exists, then paste again."; exit 3; }}
    # validate the installed file alone: a scratch XDG/HOME holds only it, so your own config is neither read nor judged
    /bin/mkdir -p "$WORK/gx/ghostty/themes" "$WORK/gh"; /bin/cp "$CFG/ghostty/themes/HUDdy-Slate" "$WORK/gx/ghostty/themes/HUDdy-Slate"
    echo "theme = HUDdy-Slate" > "$WORK/try.conf"
    HOME="$WORK/gh" XDG_CONFIG_HOME="$WORK/gx" "$G" +validate-config --config-file="$WORK/try.conf" >/dev/null 2>&1 || {{ echo "STOP: Ghostty rejects a config with theme = HUDdy-Slate."; echo "  Hint: update Ghostty (1.2 or newer) and paste again."; exit 3; }}
    echo "Ghostty: lists HUDdy-Slate and validates 'theme = HUDdy-Slate'"
  else echo "Ghostty: not installed here; the theme file is ready for it"; fi
  echo "Your Ghostty config is unchanged (this block never edits it)."
  echo "To opt in: add 'theme = HUDdy-Slate' as the last line of your Ghostty config, then Cmd+Shift+, to reload. To go back, remove that line."
  echo "PASS: HUDdy Slate for Ghostty is installed (opt-in; active theme unchanged)."
)
'''

BLOCKS = {
    'slate-vscode.zsh': ('VS Code', '# ---- HUDdy Slate for VS Code 1.3.0 · HUDdy Themes 1.3 (any Mac; opt-in; safe to paste again) ----\n'
                         '# Installs davidprush.huddy-slate-theme 1.3.0 from the .vsix in huddy-themes-1.3.zip. It never changes your colour theme.\n',
                         [VSIX], VSCODE.format(vsix=VSIX)),
    'slate-obsidian.zsh': ('Obsidian', '# ---- HUDdy Slate for Obsidian 1.3.0 · HUDdy Themes 1.3 (any Mac; asks which vault; opt-in; safe to paste again) ----\n'
                           '# Copies the HUDdy Slate theme into <vault>/.obsidian/themes/HUDdy Slate/. appearance.json (your active theme) is never touched.\n',
                           ['obsidian/HUDdy-Slate/manifest.json', 'obsidian/HUDdy-Slate/theme.css'], OBS.format()),
    'slate-ghostty.zsh': ('Ghostty', '# ---- HUDdy Slate for Ghostty · HUDdy Themes 1.3 (any Mac; opt-in; safe to paste again) ----\n'
                          '# Installs ~/.config/ghostty/themes/HUDdy-Slate. Your Ghostty config is never edited.\n',
                          ['ghostty/HUDdy-Slate'], GHOSTTY.format()),
}

if __name__ == '__main__':
    for name, (app, top, files, body) in BLOCKS.items():
        sums = '\n'.join(f'{sha(f)}  {f}' for f in files)
        (R / 'paste-blocks' / name).write_text(top + HEAD.format(app=app, sums=sums) + body)
        print(name, ', '.join(files))
