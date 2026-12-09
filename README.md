<div align="center">

<img src="docs/logo.png" width="104" alt="Claude Wrapped logo">

# Claude Wrapped

**A Spotify Wrapped-style recap of your year with Claude.**

[Run it locally](#run-it-locally) | [Make your own](#make-your-own) | [Example data](data/example.json) | [Prompt](PROMPT.md) | [Details](docs/DETAILS.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-e5261b?style=flat-square)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3.8%2B-17286b?style=flat-square)
![No dependencies](https://img.shields.io/badge/dependencies-none-123b2e?style=flat-square)
![Single file](https://img.shields.io/badge/output-one%20HTML%20file-6b1430?style=flat-square)

<img src="docs/hero.png" alt="Five slides from an example Wrapped: intro, activity heatmap, numbers, top genre and share poster">

<sub>All screenshots use the fictional example in <code>data/example.json</code>.</sub>

</div>

## What it does

- **Nine slides** that play like stories. Tap or use the arrow keys to move, and press space to pause.
- **An activity heatmap**, GitHub-style, built from your chat dates, with totals, active days, longest streak, busiest day and the hours you chat most.
- **Animated numbers.** Figures roll in like an odometer, and words scramble into place.
- **A share poster**, a 1080x1920 PNG drawn in the browser. Save it, share it from your phone or copy it as text.
- **One self-contained file, private by default.** Open it offline or host it anywhere. Your data and built pages are kept out of git.

## How it works

1. Claude reads your chat history (using [`PROMPT.md`](PROMPT.md)) and fills in a JSON data file.
2. `scripts/build.py` puts that JSON into `template.html` and writes one standalone HTML page.
3. Everything else runs in the browser: the story player, the animations and the poster, drawn on a `<canvas>`.

## Tech stack

Python 3.8+ standard library (build script), plain HTML, CSS, SVG filters and canvas (page). No dependencies.

## Run it locally

```bash
git clone https://github.com/KarinaKKarinaK/claude-wrapped.git
cd claude-wrapped
python3 scripts/build.py data/example.json   # writes out/example.html
open out/example.html                        # or double-click it
```

## Make your own

1. **Let Claude fill it in.** Open a chat on claude.ai with chat search turned on, paste in the prompt from [`PROMPT.md`](PROMPT.md), and save the JSON it returns as `data/me.json`.
2. **Check it.** Read every line. Cut anything Claude could not back up from your chats.
3. **Build it.** `python3 scripts/build.py data/me.json` writes `out/me.html`.
4. **Share the poster.** The last slide has a **Save image** button.

<div align="center"><img src="docs/poster-example.png" width="270" alt="Example share poster"></div>

## More

- [docs/DETAILS.md](docs/DETAILS.md): all nine slides, the full data format, Claude Reflect support, privacy and rendering notes.
- [data/example.json](data/example.json): the full example data file.

Issues and pull requests are welcome, especially new slide types, colour themes and a better `PROMPT.md`.

## License

[MIT](LICENSE)
