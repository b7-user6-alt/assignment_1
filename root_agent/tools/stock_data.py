"""Tool for fetching stock data from Yahoo Finance.

Provides functions to retrieve current prices, historical performance,
and price momentum metrics for analysis.
"""
import yfinance as yf
import pandas as pd

def get_stock_data(ticker: str):
    """
    Fetch current and recent stock price metrics for a ticker.

    Args:
        ticker (str): Stock ticker symbol (e.g., "GOOGL", "TSLA").

    Returns:
        dict: {
            "stock_code": str,
            "latest_date": datetime,
            "current_price": float,
            "price_change_7d": float,         # e.g., "+2.4%"
            "price_change_30d": float,        # e.g., "-1.1%"
            "fifty_two_week_high": float,
            "fifty_two_week_low": float
        }
    """
    # Create ticker object for data retrieval
    t = yf.Ticker(ticker)
    
    # Fetch 60 days of historical price data at daily intervals
    hist_60d = t.history(period="60d", interval="1d", auto_adjust=False)

    # Validate that we have data for this ticker
    if hist_60d.empty:
        raise ValueError(f"""
            No price data found for this ticker: {ticker}. Possible reasons:
            - Incorrect ticker: possible because Ticker is incorrectly resolved
            - Ticker data is not avaialable
            - API is not working
            """)
    
    # Get the latest date and closing price from 60-day data
    latest_date = hist_60d.index.max()
    latest_close = float(hist_60d.loc[latest_date, "Close"])

    # Extract and sort closing prices for time-based lookups
    closing = hist_60d["Close"].sort_index()
    
    # Calculate 7-day price change percentage
    d7 = latest_date - pd.Timedelta(days=7)
    close_7d = float(closing.asof(d7))
    price_change_7d = float(((latest_close - close_7d) / close_7d)*100) if close_7d else None
    
    # Calculate 30-day price change percentage
    d30 = latest_date - pd.Timedelta(days=30)
    close_30d = float(closing.asof(d30))
    price_change_30d = float(((latest_close - close_30d) / close_30d)*100) if close_30d else None


    hist_1y = t.history(period="1y", interval="1d", auto_adjust=False)
    fifty_two_week_high = hist_1y["High"].max()
    fifty_two_week_low = hist_1y["Low"].min()

    op = {
        "stock_code": ticker,  # Stock ticker symbol
        "latest_date": latest_date,  # Most recent trading date
        "current_price": latest_close,  # Current closing price
        "price_change_7d": price_change_7d,  # 7-day percentage change
        "price_change_30d": price_change_30d,  # 30-day percentage change
        "fifty_two_week_high": fifty_two_week_high,  # Highest price in past year
        "fifty_two_week_low": fifty_two_week_low,  # Lowest price in past year
    }
    return op

