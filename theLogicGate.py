import time

class ObserverAgent:
    def __init__(self, high_threshold, low_threshold):
        self.high = high_threshold
        self.low = low_threshold
        self.trade_active = False
        self.trade_count = 0  # Limit to 1 trade per day
        
    def monitor_price(self, current_price):
        if self.trade_count >= 1:
            return "SLEEP", "Daily limit reached."

        # Check for Upside Breakout
        if current_price > self.high:
            self.trade_active = True
            self.trade_count += 1
            return "BUY_CALL", self.calculate_exit_params(current_price, "CALL")

        # Check for Downside Breakout
        elif current_price < self.low:
            self.trade_active = True
            self.trade_count += 1
            return "BUY_PUT", self.calculate_exit_params(current_price, "PUT")

        return "WAITING", "Market inside range."

    def calculate_exit_params(self, entry_price, side):
        # Your 10 (Loss) : 20 (Profit) Rule
        if side == "CALL":
            stop_loss = entry_price - 10
            target = entry_price + 20
        else:
            stop_loss = entry_price + 10
            target = entry_price - 20
        
        return {
            "entry": round(entry_price, 2),
            "sl": round(stop_loss, 2),
            "target": round(target, 2)
        }

# --- Simulation ---
# Let's assume Checkpoint 1 gave us these values:
obs = ObserverAgent(high_threshold=22450.00, low_threshold=22380.00)

# Simulating live price updates every minute
live_prices = [22410, 22430, 22455] # The 3rd price breaks the high

for price in live_prices:
    status, details = obs.monitor_price(price)
    print(f"Price: {price} | Status: {status} | Info: {details}")