import yfinance as yf
from crewai.tools import tool


SYMBOL_ALIASES = {
    "TESLA": "TSLA",
    "APPLE": "AAPL",
    "GOOGLE": "GOOGL",
    "MICROSOFT": "MSFT",
    "AMAZON": "AMZN",
    "NVIDIA": "NVDA",
    "META": "META",
}


@tool("Live Stock Information Tool")
def get_stock_price(stock_symbol: str) -> str:
    """
    Retrieves the latest stock price and other relevant info for a given stock symbol using Yahoo Finance.

    Parameters:
        stock_symbol (str): The ticker symbol of the stock (e.g., AAPL, TSLA, MSFT).

    Returns:
        str: A summary of the stock's current price, daily change, and other key data.
    """
    symbol = stock_symbol.strip().upper()
    symbol = SYMBOL_ALIASES.get(symbol, symbol)

    try:
        stock = yf.Ticker(symbol)
        info = stock.info
        current_price = info.get("regularMarketPrice") or info.get("currentPrice")
        previous_close = info.get("regularMarketPreviousClose") or info.get("previousClose")

        if current_price is not None and previous_close is not None:
            change = info.get("regularMarketChange")
            if change is None:
                change = float(current_price) - float(previous_close)
            change_percent = info.get("regularMarketChangePercent")
            if change_percent is None:
                change_percent = (float(change) / float(previous_close)) * 100
        else:
            change = info.get("regularMarketChange")
            change_percent = info.get("regularMarketChangePercent")

        currency = info.get("currency", "USD")
        volume = info.get("regularMarketVolume") or info.get("volume")

        if current_price is None:
            return f"Could not fetch price for {symbol}. Please check the ticker symbol."

        change_text = "N/A" if change is None else f"{float(change):.2f}"
        percent_text = "N/A" if change_percent is None else f"{float(change_percent):.2f}%"
        volume_text = "N/A" if volume is None else f"{int(volume):,}"

        return (
            f"Stock: {symbol}\n"
            f"Price: {current_price} {currency}\n"
            f"Change: {change_text} ({percent_text})\n"
            f"Volume: {volume_text}"
        )
    except Exception as exc:
        return f"Could not retrieve live data for {symbol}: {exc}"
