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

Every section is optional. Leave one out and its slide disappears.

| Key | Slide |
|---|---|
| `name`, `year` | Used throughout |
| `intro` | Title slide (`subtitle`, `marquee` words) |
| `total` | Conversation count (`count`, `suffix`, `caption`, `footnote`) |
| `topGenre` | Your top genre (`name`, `blurb`, `subgenres`, `footnote`) |
| `categories` | Ranked bars (`label`, `pct`) plus `categoriesFootnote` |
| `prompts` | Top 5 prompts (`title`, `note`) |
| `treatment` | How you treated Claude (`headline`, `intro`, `quotes`, `stats`) |
| `rightMoment` | A time you corrected Claude (`title`, `body`, `extra`, `footnote`) |
| `places` | Passport chips (`list`, `next`, `signature`) |
| `focus` | Courses or projects (`kicker`, `title`, `items`, `footnote`) |
| `moments` | Highlights (`title`, `note`) |
| `lateNight` | After-hours slide (`big`, `title`, `body`, `footnote`) |
| `personality` | Your personality (`name`, `blurb`, `stats`) |
| `summary`, `outro` | Final share card |

String values may contain simple HTML (`<b>`, `<br>`, `&shy;`). Stat colors can be `violet`, `pink`, `teal`, `orange`, `lime`, `yellow`, `blue` or `red`.
