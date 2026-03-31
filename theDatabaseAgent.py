import sqlite3
import pandas as pd
from datetime import datetime

class DatabaseAgent:
    def __init__(self, db_name="trading_system.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS trade_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                nifty_value REAL,
                trade_type TEXT,
                strike_price INTEGER,
                buy_price REAL,
                sell_price REAL,
                pnl REAL,
                entry_time TEXT,
                exit_time TEXT,
                hold_time TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def log_trade(self, data):
        """Expects a dictionary with trade details"""
        conn = sqlite3.connect(self.db_name)
        df = pd.DataFrame([data])
        df.to_sql('trade_logs', conn, if_exists='append', index=False)
        conn.close()
        print("Trade logged successfully to SQLite.")

    def export_to_excel(self, filename="trade_report.xlsx"):
        conn = sqlite3.connect(self.db_name)
        df = pd.read_sql_query("SELECT * FROM trade_logs", conn)
        
        # Adding simple color formatting logic for Excel
        writer = pd.ExcelWriter(filename, engine='xlsxwriter')
        df.to_excel(writer, index=False, sheet_name='Logs')
        
        # We will add the Green/Red highlight logic in the React UI stage, 
        # but the raw data is now ready for download.
        writer.close()
        conn.close()
        print(f"Report generated: {filename}")

# --- Example Usage ---
db_agent = DatabaseAgent()

sample_trade = {
    "date": datetime.now().strftime("%Y-%m-%d"),
    "nifty_value": 22455.50,
    "trade_type": "CALL",
    "strike_price": 22450,
    "buy_price": 110.00,
    "sell_price": 130.00,
    "pnl": 20.00,
    "entry_time": "10:05:01",
    "exit_time": "10:45:10",
    "hold_time": "40 mins"
}

db_agent.log_trade(sample_trade)
db_agent.export_to_excel()