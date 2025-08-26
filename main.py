# main.py
import os
import requests
from telegram import Bot
from telegram.error import TelegramError

# === Load secrets from environment (Replit → Secrets) ===
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")  # Channel or group ID
SOLANA_RPC = os.getenv("SOLANA_RPC", "https://api.mainnet-beta.solana.com")

# === Setup Telegram Bot ===
bot = Bot(token=TELEGRAM_TOKEN)

def send_telegram_message(message: str):
    """Send message to Telegram channel"""
    try:
        bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message, parse_mode="HTML")
    except TelegramError as e:
        print(f"Telegram error: {e}")

# === Example: Fetch latest Solana block ===
def get_latest_block():
    payload = {
        "jsonrpc":"2.0",
        "id":1,
        "method":"getSlot"
    }
    response = requests.post(SOLANA_RPC, json=payload).json()
    return response.get("result")

def main():
    # Example test
    latest_block = get_latest_block()
    msg = f"✅ Solana Profit Tracker started!\nLatest Block: {latest_block}"
    print(msg)
    send_telegram_message(msg)

if __name__ == "__main__":
    main()

