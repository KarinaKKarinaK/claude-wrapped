# Prompt: have Claude fill in your data

Paste this into a Claude chat that can search your past conversations (claude.ai with chat search turned on):

---

Look through my past conversations with you this year, using chat search and recent chats, going back as far as you can. Then fill in a JSON file that follows the exact structure of the `data/example.json` I've pasted below. Rules:

- Base every claim on chats you actually found. If you can't support a field, leave it out.
- Counts and percentages are estimates, so say that in `outro.disclaimer`.
- `prompts`: the phrasings I actually use most, in my own words (typos included if that's funny).
- `treatment`: an honest read of how I talk to you. Don't flatter me.
- `rightMoment`: a time I corrected you and was right.
- For `activity.days`, page through my chats with recent_chats and count chats per day by their last-updated date in my time zone. Fill `activity.hours` the same way.
- Leave out health, money and other sensitive details. I might share this.
- Output only the JSON.

```json
<paste data/example.json here>
```

---

Save the result as `data/me.json`, then run `python3 scripts/build.py data/me.json`.
