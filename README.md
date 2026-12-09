<div align="center">

<img src="docs/logo.png" width="104" alt="Claude Wrapped logo">

# Claude Wrapped

**A Spotify Wrapped-style recap of your year with Claude.**<br>
Claude reads your chat history and fills in a data file, and one Python command turns that into a single HTML page.<br>
It's a story you tap through, with a share card at the end.

[Quick start](#quick-start) · [Make your own](#make-your-own) · [Example data](data/example.json) · [Prompt](PROMPT.md) · [Data format](#data-format)

[![License: MIT](https://img.shields.io/badge/license-MIT-e5261b?style=flat-square)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3.8%2B-17286b?style=flat-square)
![No dependencies](https://img.shields.io/badge/dependencies-none-123b2e?style=flat-square)
![Single file](https://img.shields.io/badge/output-one%20HTML%20file-6b1430?style=flat-square)

<img src="docs/hero.png" alt="Five slides from an example Wrapped: intro, activity heatmap, numbers, top genre and share poster">

<sub>All screenshots use the fictional example in <code>data/example.json</code>.</sub>

</div>

---

## What you get

- **Nine slides** that play like stories. Tap or use the arrow keys to move, and press space to pause.
- **An activity heatmap**, GitHub-style, built from your chat dates. It also shows totals, active days, your longest streak, your busiest day and the hours you chat most.
- **Numbers that animate.** Figures roll in like an odometer, and words scramble into place.
- **A share poster**, a 1080×1920 PNG drawn in the browser. You can save it, share it from your phone or copy it as text.
- **One self-contained file.** Open it offline, send it to a friend or host it anywhere.
- **Private by default.** Your data and your built pages are kept out of git.

<details>
<summary><b>See all nine slides</b></summary>
<br>
<div align="center"><img src="docs/gallery.png" width="640" alt="All nine slides of the example Wrapped"></div>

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

</details>

## Quick start

```bash
git clone https://github.com/KarinaKKarinaK/claude-wrapped.git
cd claude-wrapped
python3 scripts/build.py data/example.json   # writes out/example.html
open out/example.html                        # or double-click it
```

Python 3.8 or newer is all you need. There's nothing to install.

## Make your own

1. **Let Claude fill it in.** Open a chat on claude.ai with chat search turned on, paste in the prompt from [`PROMPT.md`](PROMPT.md), and save the JSON it returns as `data/me.json`.
2. **Check it.** Read every line. Anything Claude couldn't back up from your chats should be cut.
3. **Build it.**
   ```bash
   python3 scripts/build.py data/me.json      # writes out/me.html
   ```
4. **Share the poster.** The last slide has a **Save image** button.

<div align="center"><img src="docs/poster-example.png" width="270" alt="Example share poster"></div>

## Data format

Every section is optional. If you leave one out, its slide is skipped. The full example is [`data/example.json`](data/example.json).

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
| `reflect` | Optional official numbers from **Claude Reflect** (Settings → Wellbeing → Reflect), per month (`"YYYY-MM"`): `total`, `mostActiveDay`, `peakHour`, `daily` (one count per day, which replaces the estimated counts for that month) and `topics` (`label`, `pct`, `detail`). Adds a slide. |

**Tones:** `red` · `paper` · `velvet` · `pink` · `navy` · `burg` · `black`

**Using Claude Reflect:** Reflect has no export, so copy the numbers in by hand. The table view (the grid icon next to the chart) shows the exact count for each day.

**Computed values** can go in any string: `{total}`, `{activeDays}`, `{span}`, `{streak}`, `{busiestCount}`, `{peakHour}`, `{late}`.

## Privacy

`.gitignore` excludes everything in `data/` except `example.json`, plus everything in `out/`. Your recap stays on your machine even if you fork this repo and push. Run `git status` before your first push to check.

The page loads the Geist fonts from Google Fonts. Nothing else is fetched, and no data leaves the page. Without a connection it falls back to system fonts.

## How it works

`template.html` holds the design and the player. `scripts/build.py` puts your JSON into it and writes one standalone page. Everything else runs in the browser:

- The layout is fixed at 440×880 and scales to fit any screen.
- The grain comes from SVG `feTurbulence` noise, and the irregular blobs from `feDisplacementMap`.
- The poster is drawn on a `<canvas>`, so saving it needs no server.

## Contributing

Issues and pull requests are welcome, especially new slide types, colour themes and a better `PROMPT.md`.

## License

[MIT](LICENSE)
