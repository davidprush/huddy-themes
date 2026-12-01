# HUDdy Themes 1.3 (HUDdy Slate, complete)

Completes the opt-in HUDdy Slate family for VS Code, Obsidian and Ghostty. Approved by David on Dec 1, 2026.

- **Slate stays opt-in.** No block, file or default selects it; the blocks prove settings.json, appearance.json and the Ghostty config are unchanged.
- **HUDdy byte-identical to 1.2:** all 53 HUDdy files hash-match the 1.2 release (evidence/huddy-byte-identity.txt in the build tree). Changed: 4 Slate files (VS Code theme JSON + package.json, Obsidian theme.css + manifest.json) and the pack notes (CHANGES.md, CHANGELOG.md, README.md).
- **VS Code:** davidprush.huddy-slate-theme 1.3.0, vscode/huddy-slate-theme-1.3.0.vsix (12993 B, sha256 8e2b6f4533711beee84eebfdae456f0c71e079f80f064ae0aec794bf66a93853), @vscode/vsce 4.1.1. Not published; no login.
- **Obsidian:** obsidian/HUDdy-Slate 1.3.0 (theme.css, manifest.json, versions.json, README, LICENSE, screenshot.png).
- **Ghostty:** ghostty/HUDdy-Slate unchanged from 1.2, confirmed complete.
- **Paste blocks:** slate-ghostty.zsh, slate-vscode.zsh, slate-obsidian.zsh; test-slate-blocks.zsh 59/59 on the candidate (fresh, rerun, missing zip, not-a-zip, tampered file, tampered file + MANIFEST, opt-in, staging removed, text rules).
- **Guide:** HUDdy-Slate-Install-Guide.md (install + Marketplace publishing, token never echoed).
- **Screenshots:** real Ghostty 1.4.0, VS Code 1.148.0, Obsidian 1.15.1; hue guard and #ffffff guard PASS on every Slate file and screenshot. Windows were not focused (no keyboard session): see the guide's Caveats.
- Fix rounds: 1 of 2 (Ghostty block exit 3 on a fresh HOME).

GO
