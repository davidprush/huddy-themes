#!/bin/zsh
# Install HUDdy macOS for Ghostty for the current user. Safe to run again. Undo steps are printed at the end.
set -eu
src="${0:A:h}/themes"
cfgdir="${XDG_CONFIG_HOME:-$HOME/.config}/ghostty"
line='theme = light:HUDdy-macOS-Light,dark:HUDdy-macOS-Dark'
mkdir -p "$cfgdir/themes"
for t in HUDdy-macOS-Dark HUDdy-macOS-Light; do
  [[ -r "$src/$t" ]] || { print -r -- "STOP: $src/$t is missing."; exit 1; }
  install -m 644 "$src/$t" "$cfgdir/themes/$t"
done

# config.ghostty loads after config, so use it when it exists.
cfg="$cfgdir/config"; [[ -e "$cfgdir/config.ghostty" ]] && cfg="$cfgdir/config.ghostty"
new="$(mktemp)"; trap 'rm -f "$new"' EXIT
if [[ -e "$cfg" ]]; then
  awk '/^# >>> huddy-macos >>>/ {s=1; next} /^# <<< huddy-macos <<</ {s=0; next} !s' "$cfg" > "$new"
  [[ -z "$(tail -c 1 "$new")" ]] || print >> "$new"
fi
print -rl -- '# >>> huddy-macos >>>' "$line" '# <<< huddy-macos <<<' >> "$new"
backup=""
if [[ -e "$cfg" ]] && cmp -s "$new" "$cfg"; then
  print -r -- "Config already set: $cfg"
else
  if [[ -e "$cfg" ]]; then backup="$cfg.backup.$(date +%Y%m%d-%H%M%S)"; cp -p "$cfg" "$backup"; fi
  cat "$new" > "$cfg"   # keeps a symlinked config a symlink
  print -r -- "Config updated: $cfg${backup:+ (backup: $backup)}"
fi

for f in "$HOME/Library/Application Support/com.mitchellh.ghostty/"{config,config.ghostty}; do
  [[ -r "$f" ]] && grep -Eq '^[[:space:]]*theme[[:space:]]*=' "$f" && print -r -- "NOTE: $f also sets a theme and may win."
done
app=/Applications/Ghostty.app/Contents/MacOS/ghostty
if [[ -x "$app" ]]; then
  "$app" +validate-config >/dev/null || print -r -- "NOTE: Ghostty reported a problem in your config. Run: ghostty +validate-config"
  "$app" +show-config | grep '^theme = ' || true
fi
print -r -- "Installed. Press Cmd+Shift+, in Ghostty to reload."
print -r -- "Undo: delete the huddy-macos block from $cfg"
