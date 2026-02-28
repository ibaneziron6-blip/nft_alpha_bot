#!/usr/bin/env python3
"""
NFT Alpha Bot - RapidAPI Edition
Monitor X (Twitter) profiles & kirim notifikasi ke Telegram
API: twitter154 via RapidAPI (https://rapidapi.com/omarmhaimdat/api/twitter154)
"""

import time
import json
import logging
from datetime import datetime
from pathlib import Path
import requests

# ─── LOGGING ────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

# ─── CONFIG ──────────────────────────────────────────────────────────────────
from config import (
    RAPIDAPI_KEY,
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
    TRACKED_USERNAMES,
    CHECK_INTERVAL_SECONDS,
    NFT_KEYWORDS,
    SEND_PROFILE_ON_START,
    FILTER_NFT_ONLY,
)

RAPIDAPI_HOST = "twitter154.p.rapidapi.com"
RAPIDAPI_HEADERS = {
    "x-rapidapi-key": RAPIDAPI_KEY,
    "x-rapidapi-host": RAPIDAPI_HOST,
}

SEEN_FILE = "seen_tweets.json"

# ─── STATE ───────────────────────────────────────────────────────────────────
def load_seen() -> dict:
    if Path(SEEN_FILE).exists():
        with open(SEEN_FILE) as f:
            return json.load(f)
    return {}

def save_seen(data: dict):
    with open(SEEN_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ─── RAPIDAPI CALLS ──────────────────────────────────────────────────────────

def get_user_info(username: str) -> dict | None:
    """
    GET /user/details
    Returns profil lengkap: name, followers, bio, verified, dll
    """
    url = f"https://{RAPIDAPI_HOST}/user/details"
    params = {"username": username}
    try:
        r = requests.get(url, headers=RAPIDAPI_HEADERS, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
        # twitter154 mengembalikan data langsung di root
        if "user_id" in data or "username" in data:
            return data
        log.warning(f"Unexpected response for {username}: {data}")
        return None
    except Exception as e:
        log.error(f"get_user_info({username}) error: {e}")
        return None

def get_user_tweets(username: str, limit: int = 20) -> list:
    """
    GET /user/tweets
    Returns list tweet terbaru dari user
    """
    url = f"https://{RAPIDAPI_HOST}/user/tweets"
    params = {
        "username": username,
        "limit": str(limit),
        "include_replies": "false",
        "include_pinned": "false",
    }
    try:
        r = requests.get(url, headers=RAPIDAPI_HEADERS, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
        # twitter154 mengembalikan {"results": [...]}
        return data.get("results", [])
    except Exception as e:
        log.error(f"get_user_tweets({username}) error: {e}")
        return []

# ─── HELPERS ─────────────────────────────────────────────────────────────────

def is_nft_related(text: str) -> bool:
    if not NFT_KEYWORDS:
        return True  # Jika kosong → kirim semua
    text_lower = text.lower()
    return any(kw.lower() in text_lower for kw in NFT_KEYWORDS)

def safe_num(val) -> str:
    try:
        return f"{int(val):,}"
    except:
        return str(val) if val else "0"

# ─── TELEGRAM ────────────────────────────────────────────────────────────────

def send_telegram(message: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    try:
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        log.info("✅ Pesan terkirim ke Telegram")
        return True
    except Exception as e:
        log.error(f"Telegram error: {e}")
        return False

# ─── FORMAT PESAN ────────────────────────────────────────────────────────────

def fmt_profile(user: dict) -> str:
    name       = user.get("name", "—")
    username   = user.get("username", "—")
    bio        = user.get("description", "—") or "—"
    followers  = safe_num(user.get("follower_count") or user.get("followers_count", 0))
    following  = safe_num(user.get("following_count", 0))
    tweets     = safe_num(user.get("number_of_tweets") or user.get("tweet_count", 0))
    verified   = "✅" if user.get("is_blue_verified") or user.get("verified") else ""
    created    = str(user.get("creation_date", "—"))[:10]
    location   = user.get("location", "") or ""
    loc_line   = f"🔹 <b>Lokasi:</b> {location}\n" if location else ""

    return (
        f"👤 <b>PROFIL X</b> {verified}\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"🔹 <b>Nama:</b> {name}\n"
        f"🔹 <b>Username:</b> @{username}\n"
        f"🔹 <b>Bio:</b> {bio}\n"
        f"{loc_line}"
        f"🔹 <b>Followers:</b> {followers}\n"
        f"🔹 <b>Following:</b> {following}\n"
        f"🔹 <b>Total Tweet:</b> {tweets}\n"
        f"🔹 <b>Bergabung:</b> {created}\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"🔗 https://x.com/{username}\n"
        f"⏰ {datetime.now().strftime('%d/%m/%Y %H:%M')} WIB"
    )

def fmt_tweet(user: dict, tweet: dict) -> str:
    username  = user.get("username", "unknown")
    tweet_id  = tweet.get("tweet_id", "")
    text      = tweet.get("text", "")
    likes     = safe_num(tweet.get("favorite_count", 0))
    rts       = safe_num(tweet.get("retweet_count", 0))
    replies   = safe_num(tweet.get("reply_count", 0))
    views     = safe_num(tweet.get("views", 0))
    created   = str(tweet.get("creation_date", ""))[:16].replace("T", " ")

    # Badge NFT Alpha
    nft_badge = ""
    if is_nft_related(text):
        nft_badge = "🚨 <b>[NFT ALPHA]</b> — Kata kunci terdeteksi!\n"

    # Deteksi media
    media_note = ""
    if tweet.get("media_url") or tweet.get("video_url"):
        media_note = "📎 [Ada media terlampir]\n"

    return (
        f"{nft_badge}"
        f"🐦 <b>TWEET BARU</b> — @{username}\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"{text}\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"{media_note}"
        f"❤️ {likes}   🔁 {rts}   💬 {replies}   👁 {views}\n"
        f"📅 {created} UTC\n"
        f"🔗 https://x.com/{username}/status/{tweet_id}"
    )

def fmt_followers_alert(username: str, old: int, new: int) -> str:
    delta = new - old
    pct   = (delta / old * 100) if old > 0 else 0
    icon  = "📈" if delta > 0 else "📉"
    return (
        f"{icon} <b>FOLLOWERS ALERT</b> — @{username}\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"Sebelum : {old:,}\n"
        f"Sekarang: {new:,}\n"
        f"Delta   : {delta:+,} ({pct:+.1f}%)\n"
        f"🔗 https://x.com/{username}"
    )

# ─── MAIN LOOP ───────────────────────────────────────────────────────────────

def run():
    log.info("🤖 NFT Alpha Bot (RapidAPI) dimulai...")

    seen        = load_seen()
    user_cache  = {}  # username -> {info, followers}

    # ── Inisialisasi: ambil profil semua akun ──
    for username in TRACKED_USERNAMES:
        info = get_user_info(username)
        if not info:
            log.warning(f"⚠️ Gagal ambil profil @{username}, skip.")
            continue

        followers = int(info.get("follower_count") or info.get("followers_count", 0) or 0)
        user_cache[username] = {"info": info, "followers": followers}
        log.info(f"  ✓ @{username} — {followers:,} followers")

        if SEND_PROFILE_ON_START:
            send_telegram(fmt_profile(info))
            time.sleep(1.5)

        # Tandai tweet yang sudah ada agar tidak double-kirim saat start
        tweets = get_user_tweets(username, limit=20)
        for t in tweets:
            tid = t.get("tweet_id", "")
            seen[f"{username}:{tid}"] = True
        time.sleep(1)

    save_seen(seen)
    log.info(f"✅ Tracking {len(user_cache)} akun | Interval: {CHECK_INTERVAL_SECONDS}s")
    send_telegram(
        f"🤖 <b>NFT Alpha Bot aktif!</b>\n"
        f"Monitoring {len(user_cache)} akun X\n"
        f"Interval: {CHECK_INTERVAL_SECONDS}s\n"
        f"Filter NFT: {'ON' if FILTER_NFT_ONLY else 'OFF (semua tweet)'}"
    )

    # ── Loop utama ──
    while True:
        try:
            for username, cache in list(user_cache.items()):
                log.info(f"🔍 Cek @{username}...")

                # Ambil tweet terbaru
                tweets = get_user_tweets(username, limit=10)
                new_count = 0

                for tweet in reversed(tweets):  # urut dari lama ke baru
                    tid = tweet.get("tweet_id", "")
                    key = f"{username}:{tid}"

                    if key in seen:
                        continue  # sudah pernah dikirim

                    seen[key] = True
                    text = tweet.get("text", "")

                    # Filter: kirim jika NFT-related ATAU filter dimatikan
                    if not FILTER_NFT_ONLY or is_nft_related(text):
                        send_telegram(fmt_tweet(cache["info"], tweet))
                        new_count += 1
                        time.sleep(0.8)

                if new_count:
                    log.info(f"  → {new_count} tweet baru dikirim dari @{username}")

                # Cek perubahan followers (ambil profil terbaru)
                new_info = get_user_info(username)
                if new_info:
                    new_followers = int(
                        new_info.get("follower_count") or
                        new_info.get("followers_count", 0) or 0
                    )
                    old_followers = cache["followers"]

                    if old_followers > 0:
                        pct = abs(new_followers - old_followers) / old_followers * 100
                        if pct >= 5:  # Alert jika berubah ≥5%
                            send_telegram(fmt_followers_alert(username, old_followers, new_followers))

                    cache["followers"] = new_followers
                    cache["info"]      = new_info

                time.sleep(2)  # Buffer antar request

            save_seen(seen)
            log.info(f"💤 Selesai satu siklus. Tunggu {CHECK_INTERVAL_SECONDS}s...\n")
            time.sleep(CHECK_INTERVAL_SECONDS)

        except KeyboardInterrupt:
            log.info("Bot dihentikan.")
            save_seen(seen)
            break
        except Exception as e:
            log.error(f"Error di main loop: {e}")
            time.sleep(60)

if __name__ == "__main__":
    run()
