from telegram import Bot

class TelegramAlertBot:
    def __init__(self, token: str, channel_id: str):
        self.token = token
        self.channel_id = channel_id
        
        # We only initialize the wrapper if a token is provided
        if self.token and self.token != "your_telegram_bot_token":
            self.bot = Bot(token=self.token)
        else:
            self.bot = None

    async def send_alert(self, message: str):
        """
        Send a formatted markdown message to the assigned Telegram channel.
        """
        if not self.bot:
            print("⚠️ Skipping Telegram API call (Token not provided).")
            return

        try:
            # Send message asynchronously using Python Telegram Bot wrapper
            await self.bot.send_message(
                chat_id=self.channel_id,
                text=message,
                parse_mode='Markdown'
            )
            print(f"✅ Alert successfully sent to {self.channel_id}")
        except Exception as e:
            print(f"❌ Failed to send Telegram alert: {e}")
