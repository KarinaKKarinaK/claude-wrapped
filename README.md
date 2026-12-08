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

Nine slides, each a bento grid of cards. Every section is optional: leave one out and its slide disappears.

| Key | Slide |
|---|---|
| `name`, `year` | Used throughout |
| `intro` | Rolling words (`lead`, `words`) |
| `numbers` | `hero` stat plus 4 or 6 `items` (`value`, `label`) |
| `topics` | `top` genre (`name`, `stat`, `note`) plus `categories` (`label`, `pct`) |
| `prompts`, `words` | Top 5 prompts, plus `loved` / `banned` words |
| `treatment` | `headline`, `quotes`, 4 `stats`, `right` (a time you corrected Claude) |
| `observations` | Up to 4 short cards (`title`, `body`) |
| `timeline`, `places` | Months (`month`, `text`), plus a passport (`list`, `next`) |
| `personality` | `name`, `blurb`, `traits` |
| `summary`, `share`, `outro` | Downloadable poster: top lists, 4 `tiles`, `tagline`, `disclaimer` |

Numbers roll like an odometer. Values that aren't numbers ("Rare", "??") scramble in instead. The last slide draws a 1080×1920 poster you can save as a PNG, share (on mobile) or copy as text.

Keep text short: each card holds a few words, not paragraphs. Strings may contain simple HTML (`<b>`, `&amp;`).

Fonts (Geist, Geist Mono, Instrument Serif) load from Google Fonts. Offline, it falls back to system fonts.
