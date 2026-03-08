from config import MIN_DELTA, MIN_VOLUME, MIN_IV_PERCENT, RISK_FREE_RATE
from greeks import calculate_delta

class AlertEngine:
    def evaluate_contract(self, contract: dict) -> bool:
        """
        Evaluate if a contract meets the criteria for alerting.
        Criteria: Delta > 0.6 (magnitude), Volume > 500, IV > 25%
        """
        iv_percent = contract.get("implied_volatility", 0) * 100
        volume = contract.get("volume", 0)
        
        # Determine Delta (Use API value if present, else Calculate using Black-Scholes)
        delta = contract.get("delta")
        if delta is None:
            S = contract["underlying_price"]
            K = contract["strike_price"]
            T = contract["days_to_expiration"] / 365.0  # Convert to years
            r = RISK_FREE_RATE
            sigma = contract["implied_volatility"]
            option_type = contract["contract_type"]
            
            delta = calculate_delta(S, K, T, r, sigma, option_type)
            contract["delta"] = delta # Cache it
            
        print(f"[{contract['symbol']}] Evaluating {contract['contract_type']} Strike {contract['strike_price']} | "
              f"Delta: {abs(delta):.2f}, Vol: {volume}, IV: {iv_percent:.1f}%")

        # Rules:
        # absolute delta (e.g. Put delta can be -0.65 => magnitude is 0.65)
        meets_delta = abs(delta) > MIN_DELTA
        meets_vol = volume > MIN_VOLUME
        meets_iv = iv_percent > MIN_IV_PERCENT
        
        return meets_delta and meets_vol and meets_iv

    def format_alert_message(self, contract: dict) -> str:
        """
        Format the alert into a highly readable Telegram message.
        """
        iv_percentage = contract["implied_volatility"] * 100
        
        message = (
            "📈 *OPTIONS ALERT*\n\n"
            f"**Symbol**: {contract['symbol']}\n"
            f"**Type**: {contract['contract_type']}\n"
            f"**Strike**: ${contract['strike_price']}\n"
            f"**Expiration**: {contract['expiration_date']}\n\n"
            f"**Price**: ${contract['last_price']}\n"
            f"**Delta**: {contract['delta']:.2f}\n"
            f"**IV**: {iv_percentage:.1f}%\n"
            f"**Volume**: {contract['volume']}\n\n"
            "🚨 *Potential trade detected*"
        )
        return message
