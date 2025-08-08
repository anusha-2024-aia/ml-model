!pip install yfinance

import yfinance as yf
import pandas as pd

# Fetch stock data for GOOGL
ticker = "GOOGL"
df = yf.download(ticker)

# Reset the index to flatten the DataFrame
df = df.reset_index()

# Select only required columns
df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]

# Create two new columns:
# HL_PCT = (High - Close) / Close * 100 — shows volatility in stock price
df['HL_PCT'] = (df['High'] - df['Close']) / df['Close'] * 100.0

# PCT_change = (Close - Open) / Open * 100 — shows percentage change in price
df['PCT_change'] = (df['Close'] - df['Open']) / df['Open'] * 100.0

# Keep only the useful columns for regression
df = df[['Date', 'Close', 'HL_PCT', 'PCT_change', 'Volume']]

# Show the first 5 rows
print(df.head())