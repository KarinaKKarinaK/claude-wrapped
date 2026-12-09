# Claude Wrapped: details

[Back to README](../README.md)

## The nine slides

![All nine slides of the example Wrapped](gallery.png)

| # | Slide | Shows |
|---|---|---|
| 1 | Intro | Rolling words that describe your year |
| 2 | When we talked | Heatmap, totals, streak, busiest day, time of day |
| 3 | By the numbers | Grid of your own stats, with cards of different sizes |
| 4 | What we talked about | Your top genre and the share of each topic |
| 5 | How you ask | Your most-used prompts, words you asked for and banned, languages |
| 6 | How you treated me | Your typing as you wrote it, plus a time you proved Claude wrong |
| 7 | Things I noticed | Up to five observations |
| 8 | Your year | Month-by-month timeline and the places you planned trips to |
| 9 | Share | The poster, with save, share and copy buttons |

## Data format

Every section is optional. If you leave one out, its slide is skipped. The full example is [`data/example.json`](../data/example.json).

| Key | What it drives |
|---|---|
| `name`, `year` | Used throughout |
| `intro` | `lead` text and the rolling `words` |
| `activity` | `days` (`"YYYY-MM-DD": count`) and `hours` (24 counts). Totals, streaks and peaks are calculated from these. |
| `numbers.items` | `value`, `label`, optional `sub`, plus a width `w` (1 to 6), height `h` in rows, and `tone` |
| `topics` | `top` genre, `categories` (`label`, `pct`), optional `extra` card |
| `prompts`, `words` | Top 5 prompts, plus `loved`, `banned` and `languages` |
| `treatment` | `headline`, `quotes`, four `stats`, plus `right` (a time you corrected Claude) |
| `observations` | Up to five cards (`title`, `body`) |
| `timeline`, `places` | Month entries, plus a `list` of places and the `next` one |
| `personality`, `summary`, `share`, `outro` | The poster and its tiles |
| `reflect` | Optional official numbers from **Claude Reflect** (Settings > Wellbeing > Reflect), per month (`"YYYY-MM"`): `total`, `mostActiveDay`, `peakHour`, `daily` (one count per day, which replaces the estimated counts for that month) and `topics` (`label`, `pct`, `detail`). Adds a slide. |

**Tones:** `red`, `paper`, `velvet`, `pink`, `navy`, `burg`, `black`

**Using Claude Reflect:** Reflect has no export, so copy the numbers in by hand. The table view (the grid icon next to the chart) shows the exact count for each day.

**Computed values** can go in any string: `{total}`, `{activeDays}`, `{span}`, `{streak}`, `{busiestCount}`, `{peakHour}`, `{late}`.

## Privacy

`.gitignore` excludes everything in `data/` except `example.json`, plus everything in `out/`. Your recap stays on your machine even if you fork this repo and push. Run `git status` before your first push to check.

The page loads the Geist fonts from Google Fonts. Nothing else is fetched, and no data leaves the page. Without a connection it falls back to system fonts.

## Rendering notes

- The layout is fixed at 440x880 and scales to fit any screen.
- The grain comes from SVG `feTurbulence` noise, and the irregular blobs from `feDisplacementMap`.
- The poster is drawn on a `<canvas>`, so saving it needs no server.
