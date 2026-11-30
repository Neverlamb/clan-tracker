![Clan Tracker](assets/banner.png)

# 🛡️ Clan Tracker · Pets Universe

Every hour this posts two pictures to Discord about the **Clan War** clan standings on
[petsuniverse.org/players](https://petsuniverse.org/players):

1. **Top clans:** the top 10 clans, plus the clans you follow, even far below the top 10. For each one you see:
   - war points
   - points gained in the last hour
   - a speed bar (average points per hour over the last 3 hours)
   - place changes (▲ ▼)
   - 🔥 for the fastest clan in the top 10, 😴 for clans with no gain
2. **Watching:** a short report for each followed clan (and your own clan). It shows:
   - a verdict: 🔥 doing great, 👍 doing well, 🐢 slower than most, 😴 no gain
   - gains this hour and today
   - the clan just above and just below, and whether they're catching up or falling back
   - how far it is to the reward places (top 25) and to the top 10

3. **Members:** one picture per clan in `CLANS_MEMBERS` (Sade and TURKIYE), sent as a second message. It lists every member of the clan with their war points and the points they gained in the last hour, best gainers first (🔥 for the top 3).

It runs for free on GitHub Actions and starts itself again every few hours. When the war ends (`STOP_AT`), it posts a final message and stops.

## 🆕 What's new

| Date | Change |
|---|---|
| **30 Nov 2026** | 👥 A member picture for **Sade** and **TURKIYE** every hour: what each player earned |
| **27 Nov 2026** | 🎨 Banner, and a bot icon for the webhook (`assets/avatar.png`) |
| **27 Nov 2026** | 🛡️ Born: top 10 Clan War clans plus **Sade** and **TURKIYE**, every hour |

## ⚙️ Settings

Everything is in the `env:` block at the top of [`.github/workflows/clans.yml`](.github/workflows/clans.yml):

| Setting | Example | What it does |
|---|---|---|
| `CLANS_FOLLOW` | `Sade,TURKIYE` | clans that are always shown, even outside the top 10: exact name or tag, comma separated |
| `CLANS_MEMBERS` | `Sade,TURKIYE` | clans that get a member picture every hour (name or tag) |
| `CLANS_MINE` | `A2H` | your own clan's tag, marked **YOUR CLAN** |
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
- **Member lists come from the site.** If it doesn't share a clan's members (Sade's list is empty right now), the post says so instead of a picture, and the picture appears as soon as the list is back.
- **Member gains need history.** The first member picture is a starting point; gains show from the next hour.
- **Speeds need history.** The first picture is only a starting point; speeds and verdicts appear from the next hour.
- **Test it:** Actions → clans-runner → Run workflow → tick **preview**. You get one report now, and nothing is saved.

---
*Not affiliated with Pets Universe. Data from the site's public API.*
