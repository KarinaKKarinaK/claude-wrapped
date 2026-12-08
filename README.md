# Claude Wrapped

A Spotify Wrapped-style recap of your year with Claude. It's a single, self-contained HTML file with no dependencies. It plays as tappable stories: tap or use the arrow keys to move, and space to pause.

## Make your own

1. Copy `data/example.json` to `data/me.json`.
2. Fill it in. The easy way is to let Claude do it: see [PROMPT.md](PROMPT.md).
3. Build it:

   ```bash
   python3 scripts/build.py data/me.json   # -> out/me.html
   ```

4. Open `out/me.html` in any browser.

Python 3 is the only requirement.

## Privacy

`.gitignore` keeps everything in `data/` except `example.json` out of git, along with every built file in `out/`. Your personal data and your Wrapped stay on your machine even if you push this repo. Run `git status` before your first push to make sure.

## Data format

Nine slides, each a grid of cards. Every section is optional: leave one out and its slide disappears.

| Key | Slide |
|---|---|
| `name`, `year` | Used throughout |
| `intro` | Rolling words (`lead`, `words`) |
| `activity` | Heatmap and stats. `days` maps `YYYY-MM-DD` to a chat count, and `hours` is 24 counts by hour. Totals, active days, the longest streak, the busiest day, the peak hour and late-night chats are all calculated from these. |
| `numbers` | Irregular grid: `items` with `value`, `label`, optional `sub`, plus a width `w` (1 to 6), height `h` in rows, and `tone` |
| `topics` | `top` genre, `categories` (`label`, `pct`) and an optional `extra` card |
| `prompts`, `words` | Top 5 prompts, plus `loved`, `banned` and `languages` |
| `treatment` | `headline`, `quotes`, 4 `stats`, plus `right` for a time you corrected Claude |
| `observations` | Up to 5 cards (`title`, `body`) |
| `timeline`, `places` | Months (`month`, `text`), plus `list` and `next` |
| `personality`, `summary`, `share`, `outro` | The downloadable poster |

Tones: `red`, `paper`, `velvet`, `pink`, `navy`, `burg`, `black`.

Any string can use computed values: `{total}`, `{activeDays}`, `{span}`, `{streak}`, `{busiestCount}`, `{peakHour}`, `{late}`.

Numbers roll like an odometer. Values that aren't numbers ("Rare", "??") scramble in instead. The last slide draws a 1080×1920 poster you can save as a PNG, share from a phone, or copy as text. The layout is a fixed 440×880 that scales to fit any screen.

Fonts (Geist, Geist Mono) load from Google Fonts. Offline, the page falls back to system fonts.
