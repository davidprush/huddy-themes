#!/usr/bin/env python3
"""Validate both Ghostty themes: allowed keys, hex values, all 16 colours, and WCAG contrast."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "source/macos"))
from contrast import HEX, ratio  # noqa: E402

KEYS = {"background", "foreground", "cursor-color", "cursor-text", "selection-background",
        "selection-foreground", "split-divider-color"}
AA, bad = 4.5, []
for mode in ("Dark", "Light"):
    pal, kv = {}, {}
    for line in (ROOT / "ghostty" / f"HUDdy-macOS-{mode}").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        k, v = line.split(" = ", 1)
        if k == "palette":
            m = re.fullmatch(r"(\d+)=(#[0-9a-f]{6})", v)
            assert m and int(m[1]) not in pal, line
            pal[int(m[1])] = m[2]
        else:
            assert k in KEYS and k not in kv and HEX.match(v), line
            kv[k] = v
    assert sorted(pal) == list(range(16)) and set(kv) == KEYS, "missing keys"
    bg = kv["background"]
    rows = [("foreground", kv["foreground"], bg, AA),
            ("selection", kv["selection-foreground"], kv["selection-background"], AA),
            ("cursor text", kv["cursor-text"], kv["cursor-color"], AA if mode == "Dark" else 3.0),
            ("cursor on background", kv["cursor-color"], bg, 3.0)]
    rows += [(f"ansi {i}", c, bg, AA) for i, c in pal.items() if not (mode == "Dark" and i == 0)]
    if mode == "Dark":  # ANSI 0 is the dark fill here, so test it as ink on the coloured fills
        rows += [(f"ansi 0 on ansi {i}", pal[0], pal[i], 3.0) for i in (1, 2, 3, 4, 5, 6, 7)]
    print(f"HUDdy macOS {mode}")
    for what, f, b, need in rows:
        r = ratio(f, b)
        ok = r >= need
        print(f"  {'PASS' if ok else 'FAIL'} {r:5.2f} (min {need}) {what}: {f} on {b}")
        if not ok:
            bad.append((mode, what))
print("RESULT", "FAIL" if bad else "PASS")
sys.exit(bool(bad))
