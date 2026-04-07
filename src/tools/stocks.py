"""
Stock price query tools for the ReAct Agent.
Provides functions to fetch stock prices for given tickers and dates.
"""

import yfinance as yf
from datetime import datetime, timedelta
from src.telemetry.logger import logger
import pandas as pd

def sanitize_str(text: str) -> str:
    """Sanitize string for safe Unicode handling."""
    if not isinstance(text, str):
        return str(text)
    try:
        return text.encode('utf-8', 'replace').decode('utf-8', 'ignore')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return ''.join(char for char in text if ord(char) < 0xDC80 or ord(char) > 0xDCFF)

def get_stock_price(ticker: str, date: str) -> str:
    """
    Fetch the stock price for a given ticker on a specific date.
    
    Args:
        ticker (str): Stock ticker symbol (e.g., 'AAPL', 'GOOGL')
        date (str): Date in YYYY-MM-DD format (e.g., '2024-01-15')
    
    Returns:
        str: Price information or error message
    """
    try:
        # Validate ticker format
        ticker = sanitize_str(ticker).upper().strip()
        date = sanitize_str(date)
        
        # Validate date format
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        
        # Download stock data - use range to ensure we get the date
        # yfinance works better with a date range than exact date
        end_date = (date_obj + timedelta(days=1)).strftime("%Y-%m-%d")
        data = yf.download(ticker, start=date, end=end_date, progress=False)
        # print(data)
        
        if data.empty:
            return f"No data found for ticker {ticker} on {date}. The market may not have been open on this date."
        
        # KIỂM TRA VÀ XỬ LÝ MULTIINDEX
        if isinstance(data.columns, pd.MultiIndex):
            # 'level=1' tương ứng với hàng 'Ticker' trong hình của bạn
            data = data.xs(key=ticker.upper(), axis=1, level=1)

        # Trích xuất giá trị (Dùng .iloc[0] an toàn hơn .values[0])
        close_price = float(data['Close'].iloc[0])
        open_price  = float(data['Open'].iloc[0])
        high_price  = float(data['High'].iloc[0])
        low_price   = float(data['Low'].iloc[0])
        volume      = int(data['Volume'].iloc[0])
        
        result = (
            f"Stock: {ticker} on {date}\n"
            f"Open: ${open_price:.2f}\n"
            f"Close: ${close_price:.2f}\n"
            f"High: ${high_price:.2f}\n"
            f"Low: ${low_price:.2f}\n"
            f"Volume: {volume:,}"
        )
        
        logger.log_event("TOOL_STOCKS_SUCCESS", {
            "ticker": ticker,
            "date": date,
            "close_price": close_price
        })
        
        return sanitize_str(result)
        
    except ValueError as e:
        error = f"Invalid date format. Please use YYYY-MM-DD format. Error: {str(e)}"
        logger.log_event("TOOL_STOCKS_ERROR", {"error": error, "ticker": ticker, "date": date})
        return sanitize_str(error)
    except Exception as e:
        error = f"Error fetching stock data for {ticker}: {str(e)}"
        logger.log_event("TOOL_STOCKS_ERROR", {"error": error, "ticker": ticker, "date": date})
        return sanitize_str(error)


def get_stock_price_range(ticker: str, start_date: str, end_date: str) -> str:
    try:
        ticker = sanitize_str(ticker).upper().strip()
        start_date = sanitize_str(start_date)
        end_date = sanitize_str(end_date)
        
        # 1. Validate date format
        datetime.strptime(start_date, "%Y-%m-%d")
        datetime.strptime(end_date, "%Y-%m-%d")
        
        # 2. Download stock data
        data = yf.download(ticker, start=start_date, end=end_date, progress=False)
        # print(data)
        
        if data.empty:
            return f"No data found for ticker {ticker} between {start_date} and {end_date}."

        # 3. FIX: Xử lý MultiIndex (nếu có)
        # Nếu data.columns có 2 tầng (ví dụ: Price và Ticker)
        if isinstance(data.columns, pd.MultiIndex):
            # Kiểm tra xem ticker có trong level 1 không trước khi gọt
            if ticker in data.columns.get_level_values(1):
                data = data.xs(key=ticker, axis=1, level=1)
            else:
                # Trường hợp yfinance dùng ticker khác (hiếm gặp)
                return f"Ticker {ticker} not found in downloaded data levels."

        # 4. Kiểm tra cột Close sau khi đã xử lý cấu trúc bảng
        if 'Close' not in data.columns:
            return f"Missing 'Close' column for {ticker}. Available: {list(data.columns)}"
        
        # 5. Tính toán (ép kiểu float để an toàn)
        close_series = data['Close'].dropna() # Loại bỏ giá trị rỗng nếu có
        
        if close_series.empty:
            return f"Data exists but 'Close' prices are empty for {ticker}."

        avg_close = float(close_series.mean())
        min_close = float(close_series.min())
        max_close = float(close_series.max())
        
        # Lấy giá đầu và cuối (dùng .iloc để lấy theo vị trí)
        first_close = float(close_series.iloc[0])
        latest_close = float(close_series.iloc[-1])
        
        # Tính % thay đổi
        pct_change = ((latest_close - first_close) / first_close) * 100
        
        result = (
            f"Stock: {ticker} from {start_date} to {end_date}\n"
            f"Trading Days: {len(data)}\n"
            f"Average Close: ${avg_close:.2f}\n"
            f"Min Close: ${min_close:.2f}\n"
            f"Max Close: ${max_close:.2f}\n"
            f"Start Price: ${first_close:.2f}\n"
            f"End Price: ${latest_close:.2f}\n"
            f"Change: {pct_change:+.2f}%"
        )
        
        logger.log_event("TOOL_STOCKS_RANGE_SUCCESS", {
            "ticker": ticker,
            "start_date": start_date,
            "end_date": end_date,
            "pct_change": float(pct_change)
        })
        
        return sanitize_str(result)
        
    except Exception as e:
        error = f"Error fetching stock range for {ticker}: {str(e)}"
        logger.log_event("TOOL_STOCKS_ERROR", {"error": error, "ticker": ticker})
        return sanitize_str(error)


def compare_stock_prices(ticker1: str, ticker2: str, date: str) -> str:
    try:
        ticker1 = sanitize_str(ticker1).upper().strip()
        ticker2 = sanitize_str(ticker2).upper().strip()
        date = sanitize_str(date)
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        
        # 1. Chuẩn bị khoảng ngày (end_date là ngày tiếp theo)
        end_date = (date_obj + timedelta(days=1)).strftime("%Y-%m-%d")
        
        # 2. Download data cho cả 2 mã
        data1 = yf.download(ticker1, start=date, end=end_date, progress=False)
        data2 = yf.download(ticker2, start=date, end=end_date, progress=False)
        # print(data1)
        # print(data2)
        
        if data1.empty or data2.empty:
            missing = ticker1 if data1.empty else (ticker2 if data2.empty else "both")
            return f"No data found for {missing} on {date}. Market might be closed."

        # 3. FIX: Xử lý MultiIndex cho cả 2 bộ dữ liệu
        for ticker, df in [(ticker1, data1), (ticker2, data2)]:
            if isinstance(df.columns, pd.MultiIndex):
                # Gọt bỏ tầng Ticker (level 1) để lấy tầng Price (level 0)
                if ticker in df.columns.get_level_values(1):
                    if ticker == ticker1:
                        data1 = df.xs(key=ticker, axis=1, level=1)
                    else:
                        data2 = df.xs(key=ticker, axis=1, level=1)

        # 4. Kiểm tra cột 'Close' sau khi gọt
        if 'Close' not in data1.columns or 'Close' not in data2.columns:
            return f"Required 'Close' column missing in the downloaded data."

        # 5. Trích xuất giá trị (scalar)
        price1 = float(data1['Close'].iloc[0])
        price2 = float(data2['Close'].iloc[0])
        
        # 6. Tính toán chênh lệch
        diff = abs(price1 - price2)
        # Tính % chênh lệch so với giá trị của ticker2
        pct_diff = (diff / price2) * 100 if price2 != 0 else 0
        
        # Xác định mã nào cao hơn để mô tả rõ ràng hơn
        higher_ticker = ticker1 if price1 > price2 else ticker2
        
        # Thêm chức năng in barplot trên Streamlit
        try:
            import streamlit as st
            import matplotlib.pyplot as plt
            
            fig, ax = plt.subplots(figsize=(6, 4))
            ax.bar([ticker1, ticker2], [price1, price2], color=['#1f77b4', '#ff7f0e'])
            ax.set_title(f"So sánh giá cổ phiếu ngày {date}")
            ax.set_xlabel("Tên cổ phiếu")
            ax.set_ylabel("Giá (USD)")
            
            # Streamlit in ra màn hình luôn
            st.pyplot(fig)
        except ImportError:
            pass
        except Exception as e:
            logger.log_event("PLOT_ERROR", {"error": str(e)})

        result = (
            f"Stock Comparison on {date}:\n"
            f"  - {ticker1}: ${price1:.2f}\n"
            f"  - {ticker2}: ${price2:.2f}\n"
            f"--------------------------\n"
            f"Difference: ${diff:.2f}\n"
            f"{higher_ticker} is higher by {pct_diff:.2f}% (relative to {ticker2})"
        )
        
        # Log event thành công
        logger.log_event("TOOL_COMPARE_SUCCESS", {
            "ticker1": ticker1, "price1": price1,
            "ticker2": ticker2, "price2": price2,
            "date": date
        })
        
        return sanitize_str(result)
        
    except Exception as e:
        error = f"Error comparing stocks {ticker1} vs {ticker2}: {str(e)}"
        logger.log_event("TOOL_COMPARE_ERROR", {"error": error})
        return sanitize_str(error)
