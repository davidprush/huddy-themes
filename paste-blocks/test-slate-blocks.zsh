#!/bin/zsh
# HUDdy Themes 1.3: test the three HUDdy Slate paste blocks against a huddy-themes-1.3.zip, each in throwaway HOMEs:
# fresh, rerun, missing zip, not-a-zip, tampered zip (file changed), tampered zip (file AND MANIFEST changed), the
# opt-in rule (VS Code settings.json, Obsidian appearance.json, Ghostty config byte-identical), staging removed, text rules.
# Usage: test-slate-blocks.zsh <huddy-themes-1.3.zip>   (VS Code: CODE_BIN=/path/to/code if it is not in /Applications)
set -u
B=${0:A:h}; ZIP=${1:?usage: test-slate-blocks.zsh <huddy-themes-1.3.zip>}; ZIP=${ZIP:A}
T=$(/usr/bin/mktemp -d "${TMPDIR:-/tmp}/huddy-slate-test.XXXXXX"); T=${T:A}
pass=0; fail=0
ok() { if eval "$2"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1  [$2]"; fail=$((fail+1)); fi }
# paste: like pasting into an interactive zsh in Ghostty, with a throwaway HOME and its own TMPDIR
paste() { local h=$1 blk=$2; shift 2; env -i HOME=$h TMPDIR=$h/tmp/ PATH=/usr/bin:/bin:/usr/sbin:/sbin USER=$USER LOGNAME=$USER "$@" /bin/zsh -f -i -o interactivecomments < $blk 2>&1; }
newhome() { mkdir -p $T/$1/tmp $T/$1/Downloads; [[ ${2:-zip} == zip ]] && cp $ZIP $T/$1/Downloads/huddy-themes-1.3.zip; echo $T/$1; }
# Swap: the build Mac may carry residual swap, so the paste runs use test copies of the blocks in which the one
# "/usr/sbin/sysctl -n vm.swapusage" call reads a stub. The shipped blocks have no override (no variable, no PATH lookup:
# the absolute path is used), so nothing can hide real swap in normal use; the last swap test runs a shipped block as is.
SB=$T/stub-blocks; mkdir -p $T/bin $SB
print -r -- '#!/bin/sh
echo "total = 0.00M  used = 0.00M  free = 0.00M  (encrypted)"' > $T/bin/swap-zero
print -r -- '#!/bin/sh
echo "total = 1024.00M  used = 12.50M  free = 1011.50M  (encrypted)"' > $T/bin/swap-busy
print -r -- '#!/bin/sh
echo "no such sysctl"' > $T/bin/swap-garbled
chmod +x $T/bin/swap-*
stub() { /usr/bin/sed "s#/usr/sbin/sysctl -n vm.swapusage#$T/bin/swap-$2#" $B/$1.zsh > $SB/$1-$2.zsh; }
for b in slate-ghostty slate-obsidian slate-vscode; do
  ok "$b: exactly one swap reading, absolute /usr/sbin/sysctl, no override variable" "[ \$(grep -c '/usr/sbin/sysctl -n vm.swapusage' $B/$b.zsh) = 1 ] && ! grep -nE 'HUDDY_[A-Z_]*SWAP|SWAP_OVERRIDE|[^/]sysctl -n' $B/$b.zsh"
  for v in zero busy garbled; do stub $b $v; done
  cp $SB/$b-zero.zsh $SB/$b.zsh
done
X=$T/pack; mkdir -p $X; /usr/bin/ditto -x -k $ZIP $X; P=$X/huddy-themes-1.3
mkbad() {  # mkbad <name> <file in pack> <fix-manifest 0|1>: a tampered copy of the zip
  local d=$T/$1; mkdir -p $d; cp -R $P $d/; print -r -- 'tampered' >> "$d/huddy-themes-1.3/$2"
  if [[ $3 == 1 ]]; then (cd $d/huddy-themes-1.3 && /usr/bin/find . -type f ! -name MANIFEST.sha256 | LC_ALL=C sort | sed 's#^\./##' | while IFS= read -r f; do /usr/bin/shasum -a 256 "$f"; done > MANIFEST.sha256); fi
  (cd $d && /usr/bin/ditto -c -k --keepParent huddy-themes-1.3 $d/bad.zip); echo $d/bad.zip
}
empty_tmp() { [ -z "$(ls -A $1/tmp)" ]; }
CODEB=${CODE_BIN:-/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code}
for blk in slate-ghostty slate-obsidian slate-vscode; do
  F=$B/$blk.zsh; echo "### $blk: text rules"
  BAN='Desk''top|/Vol''umes/Wo''rk|[.]loc''al"'
  ok "$blk: no desktop folder, Work-drive path or quoted .local name" "! grep -nE '$BAN' $F"
  ok "$blk: zsh -n" "zsh -n $F"
  ok "$blk: subshell with set -e -o pipefail, cd ~ first" "sed -n '3,4p' $F | tr -d ' ' | tr '\n' '|' | grep -q '^(set-e-opipefail|cd~|'"
  ok "$blk: stages in TMPDIR" "grep -q 'mktemp -d \"\$TMPB/huddy-slate-1.3' $F"
  ok "$blk: never writes an active-theme setting" "! grep -nE 'cssTheme|workbench.colorTheme|^[^#]*>>? *\"?\\\$[A-Z]*/ghostty/config' $F"
  for c in missing notzip bad1 bad2; do
    H=$(newhome $blk-$c nozip)
    case $c in
      notzip) print -r -- 'not a zip' > $H/Downloads/huddy-themes-1.3.zip ;;
    esac
    case $blk in slate-ghostty) tf=ghostty/HUDdy-Slate ;; slate-obsidian) tf=obsidian/HUDdy-Slate/theme.css ;; slate-vscode) tf=vscode/huddy-slate-theme-1.3.0.vsix ;; esac
    [[ $c == bad1 ]] && cp $(mkbad $blk-t1 $tf 0) $H/Downloads/huddy-themes-1.3.zip
    [[ $c == bad2 ]] && cp $(mkbad $blk-t2 $tf 1) $H/Downloads/huddy-themes-1.3.zip
    mkdir -p $H/vault/.obsidian
    paste $H $SB/$blk.zsh HUDDY_VAULT=$H/vault CODE_BIN=$CODEB > $T/$blk-$c.log; rc=$?
    case $c in
      missing) ok "$blk missing zip: STOP + hint, exit 2" "[ $rc = 2 ] && grep -q '^STOP: .* not found' $T/$blk-$c.log && grep -q 'Hint:' $T/$blk-$c.log" ;;
      notzip) ok "$blk not-a-zip: STOP, exit 2" "[ $rc = 2 ] && grep -q 'STOP: .* not a readable zip' $T/$blk-$c.log" ;;
      bad1) ok "$blk tampered zip (file changed): STOP on MANIFEST, exit 2" "[ $rc = 2 ] && grep -q 'STOP: the zip does not match its MANIFEST' $T/$blk-$c.log" ;;
      bad2) ok "$blk tampered zip (file + MANIFEST changed): STOP on the embedded sums, exit 2" "[ $rc = 2 ] && grep -q 'STOP: the .* files in the zip are not the HUDdy Themes 1.3 files' $T/$blk-$c.log" ;;
    esac
    ok "$blk $c: nothing installed, staging removed" "[ ! -e $H/.config ] && [ ! -e $H/.vscode ] && [ ! -e '$H/vault/.obsidian/themes' ] && empty_tmp $H"
  done
done
echo "### slate-ghostty: fresh + rerun"
H=$(newhome g1); mkdir -p $H/.config/ghostty; print -r -- 'theme = HUDdy' > $H/.config/ghostty/config; S0=$(shasum -a 256 < $H/.config/ghostty/config)
paste $H $SB/slate-ghostty.zsh > $T/g1-run1.log; r1=$?; paste $H $SB/slate-ghostty.zsh > $T/g1-run2.log; r2=$?
ok "ghostty fresh: PASS line, pre-check printed" "[ $r1 = 0 ] && grep -q '^PASS: HUDdy Slate for Ghostty' $T/g1-run1.log && grep -q '^docked: ' $T/g1-run1.log && grep -q '^Ollama: ' $T/g1-run1.log && grep -q '^swap: ' $T/g1-run1.log"
ok "ghostty fresh: theme file byte-identical to the pack" "cmp -s $P/ghostty/HUDdy-Slate $H/.config/ghostty/themes/HUDdy-Slate"
ok "ghostty: Ghostty lists and validates HUDdy-Slate (or is absent)" "grep -qE '^Ghostty: (lists HUDdy-Slate|not installed)' $T/g1-run1.log"
ok "ghostty: config untouched (opt-in)" "[ \"\$(shasum -a 256 < $H/.config/ghostty/config)\" = \"$S0\" ]"
ok "ghostty rerun: already current, PASS, no backup made" "[ $r2 = 0 ] && grep -q 'already current' $T/g1-run2.log && ! grep -q '^installed:' $T/g1-run2.log && grep -q '^PASS:' $T/g1-run2.log && ! ls $H/.config/ghostty/themes | grep -q backup"
ok "ghostty: staging removed" "empty_tmp $H"
echo "### slate-obsidian: fresh (vault picked by number from obsidian.json) + rerun + not a vault"
H=$(newhome o1); V="$H/My Vault"; mkdir -p "$V/.obsidian" "$H/Library/Application Support/obsidian"
print -r -- '{"cssTheme": "HUDdy", "theme": "obsidian"}' > "$V/.obsidian/appearance.json"; A0=$(shasum -a 256 < "$V/.obsidian/appearance.json")
print -r -- "{\"vaults\":{\"a1\":{\"path\":\"$V\",\"ts\":1}}}" > "$H/Library/Application Support/obsidian/obsidian.json"
paste $H $SB/slate-obsidian.zsh HUDDY_VAULT=1 > $T/o1-run1.log; r1=$?; paste $H $SB/slate-obsidian.zsh HUDDY_VAULT=1 > $T/o1-run2.log; r2=$?
ok "obsidian fresh: PASS line" "[ $r1 = 0 ] && grep -q '^PASS: HUDdy Slate for Obsidian 1.3.0 is in 1 vault' $T/o1-run1.log"
ok "obsidian fresh: theme folder = pack files" "cmp -s $P/obsidian/HUDdy-Slate/theme.css '$V/.obsidian/themes/HUDdy Slate/theme.css' && cmp -s $P/obsidian/HUDdy-Slate/manifest.json '$V/.obsidian/themes/HUDdy Slate/manifest.json'"
ok "obsidian: appearance.json byte-identical (cssTheme untouched)" "[ \"\$(shasum -a 256 < '$V/.obsidian/appearance.json')\" = \"$A0\" ]"
ok "obsidian rerun: already current, PASS" "[ $r2 = 0 ] && [ \$(grep -c 'already current' $T/o1-run2.log) = 2 ] && grep -q '^PASS:' $T/o1-run2.log"
H2=$(newhome o2); mkdir -p $H2/plain; paste $H2 $SB/slate-obsidian.zsh HUDDY_VAULT=$H2/plain > $T/o2.log; r=$?
ok "obsidian not a vault: STOP + hint, nothing written" "[ $r = 2 ] && grep -q '^STOP: not an Obsidian vault' $T/o2.log && grep -q 'Hint:' $T/o2.log && [ ! -e $H2/plain/.obsidian ]"
ok "obsidian: staging removed" "empty_tmp $H && empty_tmp $H2"
echo "### slate-vscode: fresh + rerun (real VS Code CLI, throwaway HOME)"
if [ -x "$CODEB" ]; then
  H=$(newhome v1); U="$H/Library/Application Support/Code/User"; mkdir -p "$U"; print -r -- '{ "workbench.colorTheme": "HUDdy" }' > "$U/settings.json"; S0=$(shasum -a 256 < "$U/settings.json")
  paste $H $SB/slate-vscode.zsh CODE_BIN=$CODEB > $T/v1-run1.log; r1=$?; paste $H $SB/slate-vscode.zsh CODE_BIN=$CODEB > $T/v1-run2.log; r2=$?
  ok "vscode fresh: installed + listed, PASS line" "[ $r1 = 0 ] && grep -q 'VS Code: installed davidprush.huddy-slate-theme@1.3.0' $T/v1-run1.log && grep -q '^PASS: HUDdy Slate for VS Code 1.3.0' $T/v1-run1.log"
  ok "vscode: extension folder in the throwaway HOME" "ls -d $H/.vscode/extensions/davidprush.huddy-slate-theme-1.3.0* >/dev/null 2>&1"
  ok "vscode: kept .vsix = pack .vsix" "cmp -s $P/vscode/huddy-slate-theme-1.3.0.vsix $H/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix"
  ok "vscode: settings.json byte-identical (colour theme untouched)" "[ \"\$(shasum -a 256 < '$U/settings.json')\" = \"$S0\" ]"
  ok "vscode rerun: already installed, nothing changed, PASS" "[ $r2 = 0 ] && grep -q 'already installed, nothing changed' $T/v1-run2.log && grep -q 'already current' $T/v1-run2.log && grep -q '^PASS:' $T/v1-run2.log"
  ok "vscode: staging removed" "empty_tmp $H"
  H3=$(newhome v3); paste $H3 $SB/slate-vscode.zsh CODE_BIN=$H3/no-such-code > $T/v3.log; r=$?
  ok "vscode without VS Code: STOP + hint, .vsix kept for Install from VSIX" "[ $r = 3 ] && grep -q '^STOP: VS Code' $T/v3.log && grep -q 'Hint:' $T/v3.log && [ -f $H3/.config/huddy-themes/1.3/huddy-slate-theme-1.3.0.vsix ]"
else echo "FAIL vscode: no VS Code CLI at $CODEB"; fail=$((fail+1)); fi
echo "### swap STOP (David's rule: swap must be 0.00M)"
ok "ghostty fresh with swap 0.00M: swap line read, block proceeded" "grep -q '^swap: .*used = 0.00M' $T/g1-run1.log && grep -q '^PASS:' $T/g1-run1.log"
for b in slate-ghostty slate-obsidian slate-vscode; do
  for v in busy garbled; do
    H=$(newhome sw-$b-$v); mkdir -p $H/vault/.obsidian $H/.config/ghostty; print -r -- 'theme = HUDdy' > $H/.config/ghostty/config
    paste $H $SB/$b-$v.zsh HUDDY_VAULT=$H/vault CODE_BIN=$CODEB > $T/sw-$b-$v.log; r=$?
    ok "$b swap $v: STOP + hint, exit 5" "[ $r = 5 ] && grep -q '^STOP: swap is in use' $T/sw-$b-$v.log && grep -q 'Hint:' $T/sw-$b-$v.log"
    ok "$b swap $v: nothing installed, nothing staged, zip not even opened" "[ ! -e $H/.config/ghostty/themes ] && [ ! -e $H/.config/huddy-themes ] && [ ! -e $H/.vscode ] && [ ! -e $H/vault/.obsidian/themes ] && empty_tmp $H && ! grep -q 'MANIFEST OK' $T/sw-$b-$v.log"
  done
done
REAL=$(/usr/sbin/sysctl -n vm.swapusage | /usr/bin/sed -n 's/.*used = \([0-9.]*[KMGT]\).*/\1/p')
H=$(newhome sw-real); paste $H $B/slate-ghostty.zsh > $T/sw-real.log; r=$?
if [ "$REAL" = "0.00M" ]; then
  ok "shipped block, real sysctl (used = $REAL): proceeds" "[ $r = 0 ] && grep -q '^PASS:' $T/sw-real.log"
else
  ok "shipped block, real sysctl (used = $REAL): STOPs, real swap is not hidden, nothing installed" "[ $r = 5 ] && grep -q '^STOP: swap is in use (used = $REAL)' $T/sw-real.log && [ ! -e $H/.config ] && empty_tmp $H"
fi
echo "### pack: names"
ok "no file or folder name in the zip starts with a date" "! (cd $X && find . | sed 's#.*/##' | grep -qE '^[0-9]{4}-?[0-9]{2}-?[0-9]{2}')"
echo "RESULT: $pass passed, $fail failed"
/bin/rm -rf $T
[ $fail = 0 ]
