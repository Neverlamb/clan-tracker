![Clan Tracker](assets/banner.png)

# 🛡️ Clan Tracker · Pets Universe

Every hour this posts pictures to Discord about the **Clan War** clan standings on
[petsuniverse.org/players](https://petsuniverse.org/players):

1. **Top clans:** the top 10 clans, plus the clans you follow, even far below the top 10. For each one you see:
   - war points
   - points gained in the last hour
   - a speed bar (average points per hour over the last 3 hours)
   - place changes (▲ ▼)
   - 🔥 for the fastest clan in the top 10, 😴 for clans with no gain
2. **Members:** one picture per clan in `CLANS_MEMBERS` (you choose which), sent as a second message. It lists every member of the clan with their war points and the points they gained in the last hour, best gainers first (🔥 for the top 3).

It runs for free on GitHub Actions and starts itself again every few hours. When the war ends (`STOP_AT`), it posts a final message and stops.

## 🆕 What's new

| Date | Change |
|---|---|
| **30 Nov 2026** | 🗑️ The *Watching* picture is gone; the member pictures replace it |
| **1 Dec 2026** | 💬 **AI assistant:** a ready prompt you paste into any AI chat, tell it which clans you want, and it sets the tracker up for you (see below) |
| **30 Nov 2026** | 👥 A member picture for the clans you pick, every hour: what each player earned |
| **27 Nov 2026** | 🎨 Banner, and a bot icon for the webhook (`assets/avatar.png`) |
| **27 Nov 2026** | 🛡️ Born: the top 10 Clan War clans plus the clans you follow, every hour |

## ⚙️ Settings

Everything is in the `env:` block at the top of [`.github/workflows/clans.yml`](.github/workflows/clans.yml):

| Setting | Example | What it does |
|---|---|---|
| `CLANS_FOLLOW` | `MyClan,RivalClan` | clans that are always shown, even outside the top 10: exact name or tag, comma separated |
| `CLANS_MEMBERS` | `MyClan,RivalClan` | clans that get a member picture every hour (name or tag) |
| `CLANS_MINE` | `ABC` | your own clan's tag, marked **YOUR CLAN** |
| `CLANS_DB` | `data/clans.json` | the history file (one snapshot per hour) |
| `TRACK_ACCENT` | `#38bdf8` | color of the pictures and the Discord post |
| `TRACK_LABEL` | `🛡️ CLANS` | badge in the corner of the pictures |
| `TRACK_HEADER` | `🛡️ **CLANS** 🛡️` | a line of text above each post |
| `STOP_AT` | `2026-12-04T19:00:00+01:00` | when the war ends (Stockholm time). Empty = never stop |

**Secret:** `DISCORD_WEBHOOK_URL` (Settings → Secrets and variables → Actions) is the Discord channel the pictures go to.
Optional bot picture: in Discord's webhook screen, upload `assets/avatar.png` and name it *Clan Tracker*.

## 📁 Files

| File | What it is |
|---|---|
| `clans.py` | fetches the clan standings, works out gains and speeds, draws and posts the pictures, and loops hourly |
| `card.py` | the picture style |
| `pu.py` | helpers: the site's API, number format (K, M, B…), sending to Discord |
| `data/clans.json` | the history |
| `assets/` | the banner and the bot icon |

## 💡 Good to know
- **Places come from the war points.** The site's own place number can lag behind, so the tracker sorts clans by points itself.
- **The site's war board lists 50 clans.** A followed clan below that shows as *unranked*, with the gap to #50.
- **Member lists come from the site.** If it doesn't share a clan's members (some clans' lists are empty at times), the post says so instead of a picture, and the picture appears as soon as the list is back.
- **Member gains need history.** The first member picture is a starting point; gains show from the next hour.
- **Speeds need history.** The first picture is only a starting point; speeds and verdicts appear from the next hour.
- **Test it:** Actions → clans-runner → Run workflow → tick **preview**. You get one report now, and nothing is saved.

## 🚀 Run your own

1. **Fork** this repo and keep it **public** (unlimited free Actions minutes).
2. Make a Discord webhook (*Channel settings → Integrations → Webhooks*) and save it as the secret `DISCORD_WEBHOOK_URL` (*Settings → Secrets and variables → Actions*).
3. Replace the contents of `data/clans.json` with `{"clans":{},"snaps":[]}` so you start with a clean history.
4. Edit the settings block in `.github/workflows/clans.yml` (see above).
5. *Actions → clans-runner → Run workflow*. Tick **preview** for a test post first.

## 💬 Set it up with an AI assistant

You don't need to know how to code. Paste the whole block below into any AI chat (ChatGPT, Claude, Gemini…) and **then write what you want** underneath it, for example *"I'm in the clan ABC and want to follow it plus the clans XYZ and QRS. The war ends Friday 19:00, I'm in Stockholm."* The AI asks for anything missing, then tells you exactly what to click and which lines to change. It also works later, when you want to change something ("make it red", "add another clan", "stop the member pictures").

```text
You are my setup assistant for a free Discord tracker for the Roblox game Pets Universe: a Clan War clan tracker.
Repo: https://github.com/sadecebar/clan-tracker (if you can browse, open it and read its README first).

WHAT IT DOES
Every hour a GitHub Actions job reads the Clan War clan standings from petsuniverse.org's public API and posts to a Discord channel: (1) a picture of the top 10 clans plus the clans I follow, with war points, points gained in the last hour, a speed bar, place changes and a fire/sleep tag; (2) one picture per clan I choose, listing every member with their war points and what each gained in the last hour. It runs free on GitHub, nothing has to stay open on my phone or PC. When the war ends it posts a final message and stops.

WHAT I NEED FROM YOU
Help me set up my own copy, step by step. I am not technical and may be on a phone.
1. Ask me these, ONE question at a time: (a) my own clan's name or tag; (b) which other clans I want to follow even if they are outside the top 10 (exact name or tag); (c) which clans get the member picture (usually mine and maybe one more); (d) when the Clan War ends (date, time, my time zone); (e) optional: a color, a badge text and a header line for the Discord posts.
2. Then give me the final values for the env block at the top of .github/workflows/clans.yml: CLANS_FOLLOW (comma separated), CLANS_MEMBERS (comma separated), CLANS_MINE (my clan's tag), TRACK_ACCENT (a hex color), TRACK_LABEL, TRACK_HEADER and STOP_AT (format YYYY-MM-DDTHH:MM:SS+01:00, the last part is my time zone offset; empty = never stop).
3. Walk me through, one step at a time, waiting for me to say "done": make a free GitHub account; Fork the repo (keep it PUBLIC); create a Discord webhook (Channel settings, Integrations, Webhooks, New Webhook, Copy Webhook URL); add it in my fork under Settings, Secrets and variables, Actions, New repository secret, named exactly DISCORD_WEBHOOK_URL; open data/clans.json, tap the pencil icon, replace everything with {"clans":{},"snaps":[]} and commit (so I don't inherit someone else's history); edit the env block of clans.yml the same way and commit; open the Actions tab, enable workflows, then Actions, clans-runner, Run workflow with "preview" ticked to get a test post.

RULES
- NEVER ask me to paste my webhook URL into this chat. It is a password; it only goes into the GitHub secret box.
- Don't tell me to edit any .py file. Everything is set in clans.yml and the secret.
- The repo must stay public (free unlimited Actions minutes). Secrets stay private.
- Some clans' member lists are empty on the site at times; that is normal, the picture comes back when the site shows them.
- Use exact button names and keep each step short. If I get an error, ask me to read it to you, then fix it.

MY REQUEST:
(write here what you want)
```

---
*Not affiliated with Pets Universe. Data from the site's public API.*
