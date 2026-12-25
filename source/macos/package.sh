#!/bin/bash
# Build the HUDdy macOS release files into dist/ (needs Node.js and GNU tar): bash source/macos/package.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
V=1.0.0; S=source/macos; D=dist
python3 $S/build.py; python3 $S/check-ghostty.py >/dev/null; python3 $S/check-vscode.py | tail -1
rm -rf $D; mkdir -p $D; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
(cd vscode/huddy-macos-theme; npx --yes @vscode/vsce package --out "../../$D/huddy-macos-theme-$V.vsix")
g=$T/huddy-macos-ghostty-$V; v=$T/huddy-macos-vscode-$V; mkdir -p "$g/themes" "$v"
cp ghostty/HUDdy-macOS-{Dark,Light} "$g/themes/"; cp $S/install-ghostty.zsh "$g/install.zsh"
cp $S/README-ghostty.md "$g/README.md"; cp docs/HUDdy-macOS-Palette.md "$g/PALETTE.md"; cp LICENSE "$g/"
cp $D/huddy-macos-theme-$V.vsix LICENSE "$v/"; cp $S/install-vscode.zsh "$v/install.zsh"
find "$T" -type d -exec chmod 755 {} +; find "$T" -type f -exec chmod 644 {} +; chmod 755 "$g/install.zsh" "$v/install.zsh"
for p in ghostty vscode; do
  tar --sort=name --owner=0 --group=0 --numeric-owner --mtime=2026-12-24T12:00:00Z --format=ustar -czf $D/huddy-macos-$p-$V.tar.gz -C "$T" huddy-macos-$p-$V
done
(cd $D; sha256sum ./*.vsix ./*.tar.gz | sed 's#\./##' > SHA256SUMS; cat SHA256SUMS)
