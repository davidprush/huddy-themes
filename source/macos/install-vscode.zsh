#!/bin/zsh
# Install HUDdy macOS for VS Code for the current user. Safe to run again.
#   zsh install.zsh           install the extension only
#   zsh install.zsh follow    also follow the macOS appearance (edits settings.json after a backup)
set -eu
here="${0:A:h}"
found=("$here"/huddy-macos-theme-*.vsix(N) "$here"/dist/huddy-macos-theme-*.vsix(N))
(( $#found == 1 )) || { print -r -- "STOP: expected one huddy-macos-theme .vsix next to this script."; exit 1; }
code=""
for app in "/Applications/Visual Studio Code.app" "$HOME/Applications/Visual Studio Code.app"; do
  [[ -x "$app/Contents/Resources/app/bin/code" ]] && { code="$app/Contents/Resources/app/bin/code"; break; }
done
[[ -n "$code" ]] || { print -r -- "STOP: Visual Studio Code is not in Applications. Nothing changed."; exit 1; }
"$code" --install-extension "$found[1]" --force >/dev/null
"$code" --list-extensions --show-versions | grep -i '^davidprush\.huddy-macos-theme@' || { print -r -- "STOP: VS Code does not list the extension."; exit 1; }
[[ "${1:-}" == follow ]] || { print -r -- "Installed. Settings not changed."; exit 0; }

user="$HOME/Library/Application Support/Code/User"; cfg="$user/settings.json"
mkdir -p "$user"
new="$(mktemp)"; trap 'rm -f "$new"' EXIT
{ [[ -e "$cfg" ]] && cat "$cfg" || true; } | perl -0777 -e '
  my $t = <STDIN>; $t = "{}\n" unless defined $t && $t =~ /\S/;
  my @s = (["workbench.preferredLightColorTheme", "\"HUDdy macOS Light\""],
           ["workbench.preferredDarkColorTheme", "\"HUDdy macOS Dark\""],
           ["window.autoDetectColorScheme", "true"]);
  for (@s) {
    my ($k, $v) = @$_;
    next if $t =~ s{^((?:(?!//)[^\n])*?)"\Q$k\E"\s*:\s*(?:"[^"\n]*"|true|false|null)}{$1"$k": $v}mg;
    $t =~ s{\A((?:\s|//[^\n]*\n|/\*.*?\*/)*)\{(\s*)(\}?)}{$1 . "{\n    \"$k\": $v" . ($3 ? "\n}" : ",$2")}es or exit 3;
  }
  print $t' > "$new" || { print -r -- "STOP: could not read $cfg as settings. The extension is installed; settings not changed."; exit 1; }
if [[ -e "$cfg" ]] && cmp -s "$new" "$cfg"; then print -r -- "Settings already set."; exit 0; fi
if [[ -e "$cfg" ]]; then backup="$cfg.backup.$(date +%Y%m%d-%H%M%S)"; cp -p "$cfg" "$backup"; print -r -- "Settings backup: $backup"; fi
cat "$new" > "$cfg"   # keeps a symlinked file a symlink
print -r -- "Installed. VS Code now follows the macOS appearance."
