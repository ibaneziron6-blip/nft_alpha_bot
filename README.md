# 🚀 NFT Alpha Bot v2 — RapidAPI Edition

Monitor akun X (Twitter) NFT secara otomatis dan kirim notifikasi ke Telegram via VPS.
**Tidak butuh Twitter Developer Account** — cukup RapidAPI key!

---

## ✨ Fitur

| Fitur | Detail |
|---|---|
| 👤 Profil lengkap | Kirim nama, bio, followers, dll saat bot start |
| 🐦 Tweet baru | Deteksi & kirim tweet baru secara real-time |
| 🚨 NFT Alpha filter | Hanya kirim tweet yang mengandung keyword NFT |
| 📈 Followers alert | Notifikasi jika followers naik/turun ≥5% |
| 📎 Media detection | Tandai tweet yang memiliki gambar/video |
| 🔄 Auto-restart | Berjalan 24/7 via systemd atau screen |

---

## 🔑 CARA DAPAT RAPIDAPI KEY (GRATIS)

1. Buka → **https://rapidapi.com/omarmhaimdat/api/twitter154**
2. Klik **"Subscribe to Test"**
3. Pilih plan:
   - **BASIC** → **FREE** (500 request/bulan) — cukup untuk test
   - **PRO** → $9/bulan (15.000 request/bulan) — untuk produksi
4. Klik **Subscribe**
5. Kembali ke halaman API → klik tab **"Code Snippets"**
6. Copy nilai **`X-RapidAPI-Key`** (contoh: `a1b2c3d4e5f6...`)
7. Paste ke `config.py` → `RAPIDAPI_KEY`

> 💡 **Tips hemat kuota FREE:**
> Set `CHECK_INTERVAL_SECONDS = 3600` (1 jam) dan monitor max 3 akun
> = ~432 req/bulan → masih aman di bawah 500 limit

---

## 🤖 CARA DAPAT TELEGRAM BOT TOKEN

1. Buka Telegram → cari **@BotFather**
2. Ketik `/newbot`
3. Isi nama bot (contoh: `My NFT Alpha Bot`)
4. Isi username bot (contoh: `mynftalpha_bot`) — harus diakhiri `_bot`
5. Copy token yang diberikan (format: `123456789:AAF...`)
6. Paste ke `config.py` → `TELEGRAM_BOT_TOKEN`

### Dapat Chat ID:
- **Personal:** Chat dengan **@userinfobot** → dia kirim ID Anda
- **Group:** Tambah bot ke group → kirim `/start` → buka URL:
  `https://api.telegram.org/bot<TOKEN>/getUpdates`
  Cari `"chat":{"id":` — itu Chat ID-nya (group ID dimulai dengan `-`)

---

## 🖥️ INSTALASI DI VPS

### Prasyarat VPS
- OS: Ubuntu 20.04 / 22.04 / Debian 11+
- RAM: 512MB minimum
- Internet: Stabil

### Step 1 — Upload file ke VPS

```bash
# Dari komputer lokal (terminal/cmd):
scp -r nft_alpha_bot/ ubuntu@<IP_VPS>:/home/ubuntu/

# Atau jika pakai SSH key:
scp -i ~/.ssh/id_rsa -r nft_alpha_bot/ ubuntu@<IP_VPS>:/home/ubuntu/
```

### Step 2 — Masuk ke VPS dan setup

```bash
ssh ubuntu@<IP_VPS>
cd /home/ubuntu/nft_alpha_bot
chmod +x setup.sh
sudo ./setup.sh
```

### Step 3 — Isi konfigurasi

```bash
nano config.py
```

Wajib diisi:
```python
RAPIDAPI_KEY         = "a1b2c3..."       # dari rapidapi.com
TELEGRAM_BOT_TOKEN   = "123456:AAF..."   # dari @BotFather
TELEGRAM_CHAT_ID     = "987654321"       # dari @userinfobot
TRACKED_USERNAMES    = ["beaniemaxi", "punk6529"]
```

Simpan: `Ctrl+O` → `Enter` → `Ctrl+X`

### Step 4 — Test bot

```bash
source venv/bin/activate
python3 bot.py
```

Jika berhasil, Telegram akan langsung menerima profil akun yang dimonitor.
Tekan `Ctrl+C` untuk stop.

---

## ▶️ JALANKAN 24/7

### Opsi A — Screen (Mudah)

```bash
# Buat session baru
screen -S nftbot

# Jalankan bot
source venv/bin/activate
python3 bot.py

# Detach (bot tetap berjalan di background)
# Tekan: Ctrl+A lalu D

# Kembali lihat log kapanpun:
screen -r nftbot

# Lihat daftar session:
screen -list
```

### Opsi B — Systemd (Auto-restart, Lebih Stabil)

```bash
# Copy service file
sudo cp nftbot.service /etc/systemd/system/

# Jika username VPS bukan 'ubuntu', edit dulu:
sudo nano /etc/systemd/system/nftbot.service
# Ganti semua 'ubuntu' → username Anda

# Aktifkan dan mulai
sudo systemctl daemon-reload
sudo systemctl enable nftbot
sudo systemctl start nftbot

# Cek status
sudo systemctl status nftbot

# Lihat log realtime
sudo journalctl -u nftbot -f
```

---

## 📊 MANAJEMEN KUOTA RAPIDAPI

Rumus kebutuhan request per bulan:
```
Request/bulan = (2.592.000 / interval) × jumlah_akun × 2
```

| Plan | Kuota | Max Akun | Min Interval |
|------|-------|----------|-------------|
| FREE | 500/bulan | 3 akun | 3600s (1 jam) |
| PRO $9 | 15.000/bulan | 5 akun | 300s (5 menit) |
| ULTRA $29 | 50.000/bulan | 10 akun | 120s (2 menit) |

---

## 📱 CONTOH NOTIFIKASI

**Profil Akun:**
```
👤 PROFIL X ✅
━━━━━━━━━━━━━━━━━━━━━
🔹 Nama: beanie
🔹 Username: @beaniemaxi
🔹 Bio: NFT collector & curator
🔹 Followers: 125,430
🔹 Following: 2,891
🔹 Total Tweet: 18,203
━━━━━━━━━━━━━━━━━━━━━
🔗 https://x.com/beaniemaxi
⏰ 28/02/2026 10:30 WIB
```

**Tweet NFT Alpha:**
```
🚨 [NFT ALPHA] — Kata kunci terdeteksi!
🐦 TWEET BARU — @punk6529
━━━━━━━━━━━━━━━━━━━━━
Floor sweep incoming. 
This collection is undervalued. #NFT #ETH
━━━━━━━━━━━━━━━━━━━━━
❤️ 2,341   🔁 891   💬 234   👁 89,234
📅 2026-02-28 03:15 UTC
🔗 https://x.com/punk6529/status/...
```

---

## 🛠️ TROUBLESHOOTING

| Masalah | Penyebab | Solusi |
|---------|----------|--------|
| `403 Forbidden` | RapidAPI key salah/expired | Cek key di rapidapi.com |
| `429 Too Many Requests` | Kuota habis | Tambah interval atau upgrade plan |
| Telegram tidak menerima | Chat ID salah | Ulangi langkah get Chat ID |
| Bot error `KeyError` | Response API berubah | Cek `bot.log`, laporkan issue |
| Bot stop sendiri | Crash/error | Pakai systemd untuk auto-restart |

### Cek log:
```bash
tail -f bot.log          # Log realtime
cat bot.log | grep ERROR # Hanya error
```

---

## 🔄 UPDATE DAFTAR AKUN (Tanpa Restart)

Edit `config.py`, tambah username baru, lalu restart bot:
```bash
# Jika pakai screen:
screen -r nftbot
# Ctrl+C untuk stop, jalankan ulang

# Jika pakai systemd:
sudo systemctl restart nftbot
```

---

*NFT Alpha Bot v2 — RapidAPI Edition*
*Tidak berafiliasi dengan Twitter/X atau RapidAPI*
