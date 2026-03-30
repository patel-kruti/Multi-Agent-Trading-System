# Python Script to fetch 1 min Nifty 50 data using yfinance 
# Identifies High/Low values in the 9:15 am to 10:00 am time frame

import yfinance as yf
import pandas as pd
from datetime import datetime, time

def get_opening_range(symbol="^NSEI"):
    #1. Fetch 1-min data
    data = yf.download(symbol, interval="1m", period="1d")

    if data.empty:
        print("No data fetched. Ensure the market is open or check the symbol.")
        return None, None

    #Reset index to make 'Datetime' a column
    df = data.reset_index()

    #2. Filter for opening range (9:15 am to 10:00 am) window
    # Adjust for timezone if needed
    start_time = time(9, 15)
    end_time = time(10, 0)

    range_data = df[(df['Datetime'].dt.time >= start_time) & (df['Datetime'].dt.time <= end_time)]

    if range_data.empty:
        print("Wait until 10:00 am for the range to be fully formed.")
        return None, None

    #3. Calculate High/Low values (yfinance MultiIndex columns make max/min return a Series)
    high = float(range_data['High'].max().squeeze())
    low = float(range_data['Low'].min().squeeze())

    return high, low

# Execution
nifty_high, nifty_low = get_opening_range()

if nifty_high is not None:
    print(f"Nifty 50 Opening Range - High: {nifty_high:.2f}, Low: {nifty_low:.2f}")
else:
    print("No data available for the opening range.")
