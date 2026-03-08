import asyncio
from config import DATA_API_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_ID
from data_provider import DataProvider
from alert_engine import AlertEngine
from telegram_bot import TelegramAlertBot

async def main():
    print("🚀 Starting Options Alert System...\n")
    
    # 1. Initialize components
    provider = DataProvider(api_key=DATA_API_KEY)
    engine = AlertEngine()
    tg_bot = TelegramAlertBot(token=TELEGRAM_BOT_TOKEN, channel_id=TELEGRAM_CHANNEL_ID)

    if not tg_bot.bot:
        print("Note: Configure TELEGRAM_BOT_TOKEN in config.py to enable Telegram messages.")
        print("Alerts will only be printed to the console for now.\n")

    # 2. Fetch market data
    print("--- Fetching Market Data ---")
    contracts = provider.fetch_options_data()
    print(f"Obtained {len(contracts)} contracts for processing.\n")
    
    # 3. Process contracts and run rules engine
    print("--- Running Alert Engine ---")
    alerts_triggered = 0
    for contract in contracts:
        # Evaluate against the rule (Delta > 0.6, Vol > 500, IV > 25%)
        is_alert = engine.evaluate_contract(contract)
        
        if is_alert:
            alerts_triggered += 1
            # 4. Format the alert message
            message = engine.format_alert_message(contract)
            
            # Print to console
            print("\n🚨 --- TRIGGERED ALERT --- 🚨")
            print(message)
            print("---------------------------\n")
            
            # 5. Send to Telegram
            await tg_bot.send_alert(message)
                
    print(f"\nScan complete. Total alerts triggered: {alerts_triggered}")

if __name__ == "__main__":
    # Main execution point for the asynchronous application
    asyncio.run(main())
