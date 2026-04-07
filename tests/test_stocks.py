"""
Test script for all functions in stocks.py
"""

import os
import sys

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.tools.stocks import get_stock_price, get_stock_price_range, compare_stock_prices

def test_get_stock_price():
    print("\n" + "="*70)
    print("🧪 TEST: get_stock_price")
    print("="*70 + "\n")

    test_date = "2024-01-19"
    tickers = ["AAPL", "GOOGL"]

    for ticker in tickers:
        print(f"📊 {ticker} on {test_date}")
        print("-" * 70)
        result = get_stock_price(ticker, test_date)
        print(result)
        print()

def test_get_stock_price_range():
    print("\n" + "="*70)
    print("🧪 TEST: get_stock_price_range")
    print("="*70 + "\n")

    start_date = "2024-01-01"
    end_date = "2024-01-31"
    tickers = ["AAPL", "GOOGL"]

    for ticker in tickers:
        print(f"📊 {ticker} from {start_date} to {end_date}")
        print("-" * 70)
        try:
            result = get_stock_price_range(ticker, start_date, end_date)
            print(result)
        except Exception as e:
            print(f"Error testing get_stock_price_range for {ticker}: {str(e)}")
        print()

def test_compare_stock_prices():
    print("\n" + "="*70)
    print("🧪 TEST: compare_stock_prices")
    print("="*70 + "\n")

    test_date = "2024-01-19"
    ticker1 = "AAPL"
    ticker2 = "GOOGL"

    print(f"📊 Comparing {ticker1} and {ticker2} on {test_date}")
    print("-" * 70)
    try:
        result = compare_stock_prices(ticker1, ticker2, test_date)
        print(result)
    except Exception as e:
        print(f"Error testing compare_stock_prices for {ticker1} and {ticker2}: {str(e)}")
    print()

def run_all_tests():
    test_get_stock_price()
    test_get_stock_price_range()
    test_compare_stock_prices()

if __name__ == "__main__":
    run_all_tests()