import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# 1. SETUP PATHS
# Ensure you have moved the AAPL.csv from the 'stocks' folder into this path
script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, 'AAPL.csv')

# 2. LOAD & CLEAN DATA
try:
    df = pd.read_csv(file_path)
    print(f"Success: {os.path.basename(file_path)} loaded!")
    
    # Standardize column names (removes spaces and sets to lowercase for matching)
    df.columns = df.columns.str.strip().str.lower()
    
    # Convert Date and Sort
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by='date')
except FileNotFoundError:
    print(f"Error: AAPL.csv not found in {script_dir}. Please copy it from the 'stocks' folder.")
    sys.exit()
except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit()

# 3. TREND IDENTIFICATION (Moving Averages)
# Short-term (50 days) and Long-term (200 days) trends
df['ma50'] = df['close'].rolling(window=50).mean()
df['ma200'] = df['close'].rolling(window=200).mean()

# 4. VOLATILITY ANALYSIS (Daily Returns)
df['daily_return'] = df['close'].pct_change()

# 5. VISUALIZATION
plt.style.use('ggplot')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 10), sharex=True)

# Subplot 1: Price & Trend Lines
ax1.plot(df['date'], df['close'], label='Close Price', alpha=0.3, color='blue')
ax1.plot(df['date'], df['ma50'], label='50-Day MA (Trend)', color='orange', linewidth=2)
ax1.plot(df['date'], df['ma200'], label='200-Day MA (Long Term)', color='red', linewidth=2)
ax1.set_title('Stock Price Trend & Moving Average Crossovers', fontsize=16)
ax1.set_ylabel('Price ($)')
ax1.legend()

# Subplot 2: Volatility (Daily Returns)
ax2.fill_between(df['date'], df['daily_return'], color='purple', alpha=0.5)
ax2.set_title('Daily Returns (Market Volatility)', fontsize=14)
ax2.set_ylabel('Percentage Change')
ax2.set_xlabel('Year')

plt.tight_layout()
plt.show()

# 6. SUMMARY INSIGHTS
volatility = df['daily_return'].std()
print("\n--- Stock Performance Report ---")
print(f"Total Trading Days Analyzed: {len(df)}")
print(f"Historical Volatility (Risk): {volatility:.4f}")

# Trend Logic
last_ma50 = df['ma50'].iloc[-1]
last_ma200 = df['ma200'].iloc[-1]
if last_ma50 > last_ma200:
    print("Market Sentiment: BULLISH (MA50 > MA200)")
else:
    print("Market Sentiment: BEARISH (MA50 < MA200)")