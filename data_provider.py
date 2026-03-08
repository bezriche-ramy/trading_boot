import random
from typing import List, Dict, Any
from datetime import datetime, timedelta

class DataProvider:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_options_data(self) -> List[Dict[str, Any]]:
        """
        Simulate fetching real-time options data from an API (e.g., Polygon.io, Tradier).
        Returns a list of option contracts with essential fields.
        """
        print("Fetching real-time options data (Simulated)...")
        
        symbols = ["AAPL", "TSLA", "NVDA", "SPY", "MSFT"]
        mock_data = []
        
        # Generate random hypothetical contracts for testing the bot
        for _ in range(10):
            is_call = random.choice([True, False])
            underlying_price = random.uniform(100, 500)
            days_to_expiry = random.choice([7, 14, 30, 45])
            expiration = datetime.now() + timedelta(days=days_to_expiry)
            
            # Strike around current price +/- 20%
            strike = round(underlying_price * random.uniform(0.8, 1.2), 0)
            
            mock_contract = {
                "symbol": random.choice(symbols),
                "expiration_date": expiration.strftime('%Y-%m-%d'),
                "strike_price": strike,
                "contract_type": "Call" if is_call else "Put",
                "last_price": round(random.uniform(1.0, 15.0), 2),
                "implied_volatility": round(random.uniform(0.1, 0.8), 4),  # 10% to 80%
                "volume": random.randint(100, 1500), # Mix of below and above threshold
                "underlying_price": round(underlying_price, 2),
                "days_to_expiration": days_to_expiry
                # Greeks omitted simulating an API that only sends pricing 
                # (so the Engine has to calculate Delta via Black-Scholes)
            }
            
            # Occasionally include Delta directly from the API mock
            if random.random() > 0.6:
                mock_contract['delta'] = round(random.uniform(0.1, 0.9) * (1 if is_call else -1), 4)

            mock_data.append(mock_contract)
            
        return mock_data
