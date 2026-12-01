# ---- HUDdy Slate for VS Code 1.3.0 · HUDdy Themes 1.3 (any Mac; opt-in; safe to paste again) ----
# Installs davidprush.huddy-slate-theme 1.3.0 from the .vsix in huddy-themes-1.3.zip. It never changes your colour theme.
( set -e -o pipefail
  cd ~
  echo "== HUDdy Slate for VS Code · pre-check (docked and Ollama: report only; swap must be 0.00M)"
  TB=$( { /sbin/ifconfig bridge0 2>/dev/null || true; } | /usr/bin/awk '/status:/ {print $2}')
  if [ "$TB" = "active" ]; then echo "docked: yes (Thunderbolt Bridge up)"; else echo "docked: no (Thunderbolt Bridge ${TB:-absent}; not needed here)"; fi
  OLL=$( /usr/bin/curl -s -m 3 -o /dev/null -w '%{http_code}' http://127.0.0.1:11434/api/version || true )
  if [ "$OLL" = "200" ]; then echo "Ollama: answering (not used by themes)"; else echo "Ollama: not answering here (${OLL:-no reply}; not used by themes)"; fi
  SW=$(/usr/sbin/sysctl -n vm.swapusage 2>/dev/null || true)
  echo "swap: ${SW:-unreadable}"
  SWU=$(print -r -- "$SW" | /usr/bin/sed -n 's/.*used = \([0-9.]*[KMGT]\).*/\1/p')
  if [ "$SWU" != "0.00M" ]; then
    echo "STOP: swap is in use (used = ${SWU:-unreadable}). David's rule: swap must be 0.00M before installing. Nothing changed."
    echo "  Hint: quit heavy apps (browsers, builds, VMs) or restart the Mac until 'sysctl vm.swapusage' shows used = 0.00M, then paste again."
    exit 5
  fi
  ZIP="${HUDDY_ZIP:-$HOME/Downloads/huddy-themes-1.3.zip}"
  if [ ! -f "$ZIP" ]; then
    echo "STOP: $ZIP not found. Nothing changed."
    echo "  Hint: save huddy-themes-1.3.zip in Downloads, or paste again with HUDDY_ZIP=/path/to/huddy-themes-1.3.zip in front."
    exit 2
  fi
  TMPB="${TMPDIR:-/tmp}"; TMPB="${TMPB%/}"
  WORK=$(/usr/bin/mktemp -d "$TMPB/huddy-slate-1.3.XXXXXX")
  trap '/bin/rm -rf "$WORK"' EXIT
  echo "working folder: $WORK"
  /usr/bin/ditto -x -k "$ZIP" "$WORK" 2>/dev/null || { echo "STOP: $ZIP is not a readable zip. Nothing changed."; echo "  Hint: download huddy-themes-1.3.zip again."; exit 2; }
  P="$WORK/huddy-themes-1.3"
  [ -f "$P/MANIFEST.sha256" ] || { echo "STOP: $ZIP is not the HUDdy Themes 1.3 zip (no huddy-themes-1.3/MANIFEST.sha256). Nothing changed."; echo "  Hint: check the file name and download it again."; exit 2; }
  ( cd "$P" && /usr/bin/shasum -a 256 -c --quiet MANIFEST.sha256 >/dev/null 2>&1 ) || { echo "STOP: the zip does not match its MANIFEST (damaged or changed). Nothing changed."; echo "  Hint: download huddy-themes-1.3.zip again and check it: shasum -a 256 -c huddy-themes-1.3.zip.sha256"; exit 2; }
  ( cd "$P" && /usr/bin/shasum -a 256 -c --quiet >/dev/null 2>&1 <<'SUMS'
8e2b6f4533711beee84eebfdae456f0c71e079f80f064ae0aec794bf66a93853  vscode/huddy-slate-theme-1.3.0.vsix
SUMS
  ) || { echo "STOP: the VS Code files in the zip are not the HUDdy Themes 1.3 files this block expects. Nothing changed."; echo "  Hint: use the huddy-themes-1.3.zip that came with this block (or the block from inside that zip)."; exit 2; }
  echo "zip: MANIFEST OK ($(/usr/bin/wc -l < "$P/MANIFEST.sha256" | /usr/bin/tr -d ' ') files), VS Code files OK"
  N=0; C=0
  put() {  # put <file in pack> <destination>: write only when it differs; back up first
    if [ -f "$2" ] && /usr/bin/cmp -s "$P/$1" "$2"; then C=$((C+1)); echo "already current: $2"; return 0; fi
    /bin/mkdir -p "$(/usr/bin/dirname "$2")"
    if [ -f "$2" ]; then /bin/cp -p "$2" "$2.huddy-backup.$(/bin/date +%Y%m%d-%H%M%S)"; echo "backup: $2.huddy-backup.*"; fi
    /usr/bin/install -m 644 "$P/$1" "$2"; N=$((N+1)); echo "installed: $2"
  }
  CFG="${XDG_CONFIG_HOME:-$HOME/.config}"; KEEP="$CFG/huddy-themes/1.3"
  echo "== keep a copy of the .vsix (the file you upload to the Marketplace)"
  put vscode/huddy-slate-theme-1.3.0.vsix "$KEEP/huddy-slate-theme-1.3.0.vsix"
  echo "== find VS Code's code command"
  CODE="${CODE_BIN:-}"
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
    "$CODE" --install-extension "$KEEP/huddy-slate-theme-1.3.0.vsix" --force >/dev/null 2>&1 || { echo "STOP: VS Code could not install the extension."; echo "  Hint: quit VS Code and paste again, or use Install from VSIX... with $KEEP/huddy-slate-theme-1.3.0.vsix"; exit 3; }
    echo "VS Code: installed davidprush.huddy-slate-theme@1.3.0"
  fi
  EXTS=$("$CODE" --list-extensions --show-versions 2>/dev/null || true)
  [[ $'\n'$EXTS$'\n' == *$'\n'davidprush.huddy-slate-theme@1.3.0$'\n'* ]] || { echo "STOP: VS Code does not list davidprush.huddy-slate-theme@1.3.0 after the install."; echo "  Hint: quit VS Code and paste again."; exit 3; }
  echo "Your colour theme is unchanged (this block never edits settings.json)."
  echo "To opt in: in VS Code press Cmd+K Cmd+T and pick HUDdy Slate. To go back, pick HUDdy."
  echo "PASS: HUDdy Slate for VS Code 1.3.0 is installed (opt-in; active theme unchanged)."
)
