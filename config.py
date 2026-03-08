import os

# API Keys (Simulated for this prototype)
DATA_API_KEY = os.getenv("DATA_API_KEY", "your_api_key_here")

# Telegram Bot Credentials
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "your_telegram_bot_token")
TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID", "@your_channel_id")

# Alert Thresholds (Rule: Trigger alert when Delta > 0.6, Volume > 500, IV > 25%)
MIN_DELTA = 0.6
MIN_VOLUME = 500
MIN_IV_PERCENT = 25.0  # 25%

# Option parameters for Black-Scholes Model
RISK_FREE_RATE = 0.05  # 5% (Example risk-free rate)
