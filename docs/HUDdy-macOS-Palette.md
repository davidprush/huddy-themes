# HUDdy macOS palette

The source of truth is [source/macos/palette.json](https://github.com/davidprush/huddy-themes/blob/main/source/macos/palette.json).

## Core colours

These come from the Dark and Light looks of the native macOS app suite. The window, text and accent colours are the same in every app; Nuzeva, OpsDeck, Keynora and Nestora use the whole set.

| Role | Dark | Light |
| --- | --- | --- |
| Window, editor and terminal | `#1e1e1e` | `#f5f5f7` |
| Sidebar and bars (from Keynora) | `#242426` | `#f0f0f3` |
| Raised surface, current line | `#2a2a2c` | `#ffffff` |
| Text | `#f5f5f7` | `#1d1d1f` |
| Secondary text | `#b8b8bd` | `#515154` |
| Muted text | `#98989d` | `#6e6e73` |
| Accent | `#0a84ff` | `#007aff` |
| Green | `#30d158` | `#248a3d` |
| Amber | `#ffd60a` | `#a05a00` |
| Red | `#ff453a` | `#d70015` |
| Purple | `#bf5af2` | `#8944ab` |
| Cyan | `#64d2ff` | `#0071a4` |
| Selection | `#0a3a6b` | `#d9e9ff` |
| Line | `#3d3d40` | `#dcdce0` |

## Readable-text versions

Some system colours are too pale or too deep for small text, so syntax, links and filled buttons use these instead. Light green and dark red text are the versions HiveDeck uses.

| Role | Dark | Light |
| --- | --- | --- |
| Blue text | `#409cff` | `#0064d2` |
| Green text | `#30d158` | `#1d7a33` |
| Amber text | `#ffd60a` | `#a05a00` |
| Red text | `#ff6961` | `#d70015` |
| Purple text | `#da8fff` | `#8944ab` |
| Cyan text | `#64d2ff` | `#0071a4` |
| Comments | `#98989d` | `#66666b` |
| Filled buttons and badges | `#0064d2` | `#0064d2` |

## Terminal colours

Ghostty and the VS Code integrated terminal use the same sixteen.

| ANSI | Name | Dark | Light |
| --- | --- | --- | --- |
| 0 | Black | `#323234` | `#1d1d1f` |
| 1 | Red | `#ff453a` | `#d70015` |
| 2 | Green | `#30d158` | `#1d7a33` |
| 3 | Yellow | `#ffd60a` | `#a05a00` |
| 4 | Blue | `#0a84ff` | `#0064d2` |
| 5 | Magenta | `#bf5af2` | `#8944ab` |
| 6 | Cyan | `#64d2ff` | `#0071a4` |
| 7 | White | `#b8b8bd` | `#6e6e73` |
| 8 | Bright Black | `#98989d` | `#6e6e73` |
| 9 | Bright Red | `#ffa099` | `#98000f` |
| 10 | Bright Green | `#4fdc78` | `#0f5423` |
| 11 | Bright Yellow | `#ffe566` | `#683e00` |
| 12 | Bright Blue | `#8ec7ff` | `#004a9e` |
| 13 | Bright Magenta | `#e2b4fb` | `#652c82` |
| 14 | Bright Cyan | `#7fdcff` | `#004f73` |
| 15 | Bright White | `#f5f5f7` | `#515154` |

Dark ANSI 0 is a fill, not a text colour: it is dark enough to read as ink on the coloured backgrounds, so it has low contrast on the window. In Light, "white" (7 and 15) is grey so text that a program prints in white stays readable.
