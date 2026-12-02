# ---- HUDdy Slate for Ghostty · HUDdy Themes 1.3 (any Mac; opt-in; safe to paste again) ----
# Installs ~/.config/ghostty/themes/HUDdy-Slate. Your Ghostty config is never edited.
( set -e -o pipefail
  cd ~
  echo "== HUDdy Slate for Ghostty · pre-check (docked and Ollama: report only; swap must be 0.00M)"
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
ff79d74a6fbb3c69cf1ab05b7eff62eb86fab11ff6bdbfbd0f7d2b5941efe538  ghostty/HUDdy-Slate
SUMS
  ) || { echo "STOP: the Ghostty files in the zip are not the HUDdy Themes 1.3 files this block expects. Nothing changed."; echo "  Hint: use the huddy-themes-1.3.zip that came with this block (or the block from inside that zip)."; exit 2; }
  echo "zip: MANIFEST OK ($(/usr/bin/wc -l < "$P/MANIFEST.sha256" | /usr/bin/tr -d ' ') files), Ghostty files OK"
  N=0; C=0
  put() {  # put <file in pack> <destination>: write only when it differs; back up first
    if [ -f "$2" ] && /usr/bin/cmp -s "$P/$1" "$2"; then C=$((C+1)); echo "already current: $2"; return 0; fi
    /bin/mkdir -p "$(/usr/bin/dirname "$2")"
    if [ -f "$2" ]; then /bin/cp -p "$2" "$2.huddy-backup.$(/bin/date +%Y%m%d-%H%M%S)"; echo "backup: $2.huddy-backup.*"; fi
    /usr/bin/install -m 644 "$P/$1" "$2"; N=$((N+1)); echo "installed: $2"
  }
  CFG="${XDG_CONFIG_HOME:-$HOME/.config}"; KEEP="$CFG/huddy-themes/1.3"
  echo "== Ghostty theme file"
  put ghostty/HUDdy-Slate "$CFG/ghostty/themes/HUDdy-Slate"
  G=""; for c in "$(command -v ghostty || true)" /Applications/Ghostty.app/Contents/MacOS/ghostty; do if [ -n "$c" ] && [ -x "$c" ]; then G="$c"; break; fi; done
  if [ -n "$G" ]; then
    THEMES=$("$G" +list-themes --plain 2>/dev/null || true)  # captured: grep -q in a pipe ends early, Ghostty gets SIGPIPE, pipefail stops the block
    [[ $'\n'$THEMES == *$'\n'HUDdy-Slate\ \(user\)* ]] || { echo "STOP: Ghostty does not list HUDdy-Slate."; echo "  Hint: check $CFG/ghostty/themes/HUDdy-Slate exists, then paste again."; exit 3; }
    # validate the installed file alone: a scratch XDG/HOME holds only it, so your own config is neither read nor judged
    /bin/mkdir -p "$WORK/gx/ghostty/themes" "$WORK/gh"; /bin/cp "$CFG/ghostty/themes/HUDdy-Slate" "$WORK/gx/ghostty/themes/HUDdy-Slate"
    echo "theme = HUDdy-Slate" > "$WORK/try.conf"
    HOME="$WORK/gh" XDG_CONFIG_HOME="$WORK/gx" "$G" +validate-config --config-file="$WORK/try.conf" >/dev/null 2>&1 || { echo "STOP: Ghostty rejects a config with theme = HUDdy-Slate."; echo "  Hint: update Ghostty (1.2 or newer) and paste again."; exit 3; }
    echo "Ghostty: lists HUDdy-Slate and validates 'theme = HUDdy-Slate'"
  else echo "Ghostty: not installed here; the theme file is ready for it"; fi
  echo "Your Ghostty config is unchanged (this block never edits it)."
  echo "To opt in: add 'theme = HUDdy-Slate' as the last line of your Ghostty config, then Cmd+Shift+, to reload. To go back, remove that line."
  echo "PASS: HUDdy Slate for Ghostty is installed (opt-in; active theme unchanged)."
)
