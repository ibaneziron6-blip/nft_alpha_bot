#!/bin/bash
# ══════════════════════════════════════════════════════
#  NFT Alpha Bot v2 - VPS SETUP SCRIPT (RapidAPI)
#  Jalankan: chmod +x setup.sh && sudo ./setup.sh
# ══════════════════════════════════════════════════════
set -e

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║   NFT Alpha Bot v2 — VPS Setup           ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Update & install dependencies
echo "📦 [1/4] Update sistem..."
apt-get update -y -q
apt-get install -y -q python3 python3-pip python3-venv screen git curl

# Python virtual environment
echo "🐍 [2/4] Setup Python venv..."
python3 -m venv venv
source venv/bin/activate

# Install Python packages
echo "📚 [3/4] Install packages Python..."
pip install -q --upgrade pip
pip install -q requests

# Set permissions
echo "🔧 [4/4] Set permissions..."
chmod +x setup.sh

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║   ✅ SETUP SELESAI!                       ║"
echo "╚══════════════════════════════════════════╝"
echo ""
echo "LANGKAH SELANJUTNYA:"
echo "────────────────────────────────────────────"
echo ""
echo "1. Edit konfigurasi:"
echo "   nano config.py"
echo ""
echo "   Isi nilai berikut:"
echo "   • RAPIDAPI_KEY      → dari rapidapi.com"
echo "   • TELEGRAM_BOT_TOKEN → dari @BotFather"
echo "   • TELEGRAM_CHAT_ID  → dari @userinfobot"
echo "   • TRACKED_USERNAMES → akun X yang dimonitor"
echo ""
echo "2. Test bot (lihat output langsung):"
echo "   source venv/bin/activate"
echo "   python3 bot.py"
echo ""
echo "3. Jalankan 24/7 di background:"
echo "   screen -S nftbot"
echo "   source venv/bin/activate && python3 bot.py"
echo "   [Ctrl+A lalu D untuk detach]"
echo ""
echo "4. Cek bot masih berjalan:"
echo "   screen -list"
echo "   screen -r nftbot"
echo ""
echo "5. Lihat log:"
echo "   tail -f bot.log"
echo ""
echo "6. (Opsional) Install sebagai service systemd:"
echo "   sudo cp nftbot.service /etc/systemd/system/"
echo "   sudo systemctl enable --now nftbot"
echo "────────────────────────────────────────────"
