import requests
import yfinance as yf

def get_binance_data(symbol="BTCUSDT"):
    try:
        r = requests.get(f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}", timeout=5)
        d = r.json()
        return float(d['lastPrice']), float(d['priceChangePercent'])
    except:
        return 0.0, 0.0

def get_binance_klines(symbol="BTCUSDT", interval="1h", limit=10):
    try:
        r = requests.get(f"https://fapi.binance.com/fapi/v1/klines?symbol={symbol}&interval={interval}&limit={limit}", timeout=5)
        return r.json()
    except:
        return []

def get_funding_rate(symbol="BTCUSDT"):
    try:
        r = requests.get(f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={symbol}", timeout=5)
        d = r.json()
        return float(d['lastFundingRate']) * 100
    except:
        return 0.0

def get_fear_greed():
    try:
        r = requests.get("https://api.alternative.me/fng/", timeout=5)
        data = r.json()['data'][0]
        return data['value'], data['value_classification']
    except:
        return "N/A", "N/A"

def get_macro_data():
    try:
        tickers = {"DXY": "DX-Y.NYB", "SPX": "^GSPC", "VIX": "^VIX", "Gold": "GC=F", "Oil": "CL=F"}
        data = {}
        for name, ticker in tickers.items():
            t = yf.Ticker(ticker)
            hist = t.history(period="2d")
            if len(hist) >= 2:
                prev_close = hist['Close'].iloc[0]
                curr_close = hist['Close'].iloc[1]
                change = ((curr_close - prev_close) / prev_close) * 100
                data[name] = {"price": curr_close, "change": change}
            else:
                data[name] = {"price": 0, "change": 0}
        return data
    except:
        return {}
