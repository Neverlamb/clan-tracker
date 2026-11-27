"""Shared helpers for the clan tracker: the site's API, number format, Discord posts."""
import json
import math
import os
import time
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Stockholm")
URL = "https://petsuniverse.org/players"
WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL", "")
ACCENT = os.environ.get("TRACK_ACCENT", "").strip()   # picture + embed color
HEADER = os.environ.get("TRACK_HEADER", "").strip()   # line above each post
UA = "Mozilla/5.0 (compatible; pu-tracker/1.0)"
API = "https://petsuniverse.org/api/public.php?"
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def _api(q):
    req = urllib.request.Request(API + q, headers={"User-Agent": BROWSER_UA, "Referer": URL,
                                                   "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.load(r)
    if not d.get("ok"):
        raise RuntimeError(f"site API said not ok for {q.split('&')[0]}")
    return d


SUFFIX = ["", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc", "UDc", "DDc"]


def sh(v, signed=False):
    """107.92e24 -> '107.92Sp' (K, M, B, T, Qa, Qi, Sx, Sp, Oc, No, Dc ...)."""
    sign = ("-" if v < 0 else "+") if signed else ("-" if v < 0 else "")
    av = abs(v)
    if av < 999.995:
        return f"{sign}{int(av)}" if float(av).is_integer() else f"{sign}{av:.2f}"  # points: 784, not 784.00
    e = int(math.floor(math.log10(av))) // 3
    mant = av / 10 ** (3 * e)
    if round(mant, 2) >= 1000:
        e, mant = e + 1, mant / 1000
    if e >= len(SUFFIX):
        return f"{sign}{av:.2e}".replace("e+", "e")
    return f"{sign}{mant:.2f}{SUFFIX[e]}"


def _accent(embeds):
    """Embeds get the tracker's own color, so each tracker's posts look different in Discord."""
    try:
        c = int(ACCENT.lstrip("#"), 16) if ACCENT else None
    except ValueError:
        c = None
    for x in embeds if c is not None else []:
        x["color"] = c
    return embeds


def _multipart(payload, files):
    """files: PNG bytes (sent as board.png) or a list of (filename, PNG bytes)."""
    if isinstance(files, (bytes, bytearray)):
        files = [("board.png", files)]
    b = "----pu" + os.urandom(8).hex()
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
            f"Content-Type: application/json\r\n\r\n{json.dumps(payload)}\r\n").encode()
    for i, (name, data) in enumerate(files):
        body += (f"--{b}\r\nContent-Disposition: form-data; name=\"files[{i}]\"; filename=\"{name}\"\r\n"
                 f"Content-Type: image/png\r\n\r\n").encode() + data + b"\r\n"
    body += f"--{b}--\r\n".encode()
    return body, f"multipart/form-data; boundary={b}"


def notify(msg, embed=None, png=None):
    print(msg)
    if not WEBHOOK:
        print("[no DISCORD_WEBHOOK_URL set - not sent]")
        return False
    payload = ({"embeds": _accent(embed if isinstance(embed, list) else [embed])} if embed
               else {"content": ((HEADER + "\n") if HEADER else "") + msg[:1800]})
    if embed and HEADER:
        payload["content"] = HEADER
    if png:
        data, ctype = _multipart(payload, png)
    else:
        data, ctype = json.dumps(payload).encode(), "application/json"
    req = urllib.request.Request(WEBHOOK, data=data, headers={
        "Content-Type": ctype, "User-Agent": "pu-tracker/1.0"})
    for attempt in range(4):  # Discord sometimes says "slow down" or hiccups - try again, don't drop the post
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print("discord status", r.status)
            return True
        except urllib.error.HTTPError as ex:
            if attempt == 3 or not (ex.code == 429 or ex.code >= 500):
                raise
            wait = 5 + attempt * 5
            try:
                wait = max(wait, float(json.loads(ex.read() or b"{}").get("retry_after") or 0) + 1)
            except Exception:
                pass
            print(f"discord {ex.code}, retrying in {wait:.0f}s")
            time.sleep(min(wait, 60))
        except (urllib.error.URLError, TimeoutError, OSError) as ex:
            if attempt == 3:
                raise
            print("discord send error, retrying:", ex)
            time.sleep(5 + attempt * 5)
