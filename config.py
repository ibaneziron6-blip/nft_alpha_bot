# ══════════════════════════════════════════════════════════════
#  NFT Alpha Bot v2 — KONFIGURASI (RapidAPI Edition)
#  Edit file ini, isi semua nilai yang diperlukan
# ══════════════════════════════════════════════════════════════

# ── RAPIDAPI KEY ───────────────────────────────────────────────
# 1. Buka: https://rapidapi.com/omarmhaimdat/api/twitter154
# 2. Klik "Subscribe to Test" → pilih BASIC (FREE: 500 req/bulan)
#    atau PRO ($9/bulan: 15.000 req)
# 3. Copy API Key Anda di sini
RAPIDAPI_KEY = "MASUKKAN_RAPIDAPI_KEY_ANDA"

# ── TELEGRAM ───────────────────────────────────────────────────
# Cara dapat Bot Token:
#   → Buka Telegram → cari @BotFather → /newbot → ikuti instruksi
TELEGRAM_BOT_TOKEN = "MASUKKAN_BOT_TOKEN_TELEGRAM"

# Cara dapat Chat ID:
#   → Untuk personal: chat @userinfobot di Telegram
#   → Untuk group: tambah bot ke group, ketik /start, cek getUpdates
TELEGRAM_CHAT_ID = "MASUKKAN_CHAT_ID"

# ── AKUN X YANG DIMONITOR ──────────────────────────────────────
# Tambah/hapus username sesuai kebutuhan (tanpa @)
TRACKED_USERNAMES = [
    "beaniemaxi",       # NFT whale
    "punk6529",         # NFT thought leader
    "gmoney",           # NFT OG
    "franklinisbored",  # NFT collector
    # "username_lain",  # tambah di sini
]

# ── INTERVAL CEK (detik) ───────────────────────────────────────
# ⚠️ Perhatikan kuota RapidAPI Anda!
# Rumus kuota per hari = (86400 / interval) * jumlah_akun * 2
#   (× 2 karena tiap akun = 1 req tweets + 1 req profil)
#
# Contoh dengan 5 akun:
#   300s interval → 5 akun × 2 req × 288 siklus = 2.880 req/hari
#   600s interval → 5 akun × 2 req × 144 siklus = 1.440 req/hari
#
# FREE tier (500 req/bulan) → gunakan interval ≥ 3600s (1 jam)
# PRO tier  (15.000 req/bln) → gunakan interval ≥ 300s (5 menit)
CHECK_INTERVAL_SECONDS = 600  # default: 10 menit

# ── FILTER KEYWORD NFT ─────────────────────────────────────────
# Bot hanya kirim tweet yang mengandung salah satu kata ini.
# Kosongkan list [] untuk kirim SEMUA tweet tanpa filter.
NFT_KEYWORDS = [
    # NFT General
    "nft", "mint", "minting", "drop", "launch",
    "opensea", "blur", "looksrare", "foundation",
    # Metrics
    "floor", "sweep", "volume", "ath",
    # Collections
    "ape", "punk", "ordinal", "inscription",
    "pfp", "collection", "holders",
    # Crypto
    "eth", "sol", "btc", "alpha", "gem",
    # Community
    "whitelist", "wl", "allowlist", "al", "fcfs",
    "mint price", "public mint", "presale",
    # Market signals
    "bullish", "bearish", "degen", "ngmi", "wagmi",
]

# ── FITUR ──────────────────────────────────────────────────────
# Kirim profil lengkap saat bot pertama kali start
SEND_PROFILE_ON_START = True

# True  = hanya kirim tweet yang mengandung NFT_KEYWORDS
# False = kirim SEMUA tweet dari akun yang dimonitor
FILTER_NFT_ONLY = True
