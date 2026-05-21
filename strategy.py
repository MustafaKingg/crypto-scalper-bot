import statistics
from data_fetcher import get_binance_klines

def calculate_zscore(symbol="BTCUSDT", interval="1h", limit=10):
    klines = get_binance_klines(symbol, interval, limit)
    if not klines:
        return 0, "HOLD"
    
    closes = [float(k[4]) for k in klines]
    mean = statistics.mean(closes)
    stdev = statistics.stdev(closes)
    
    if stdev == 0:
        return 0, "HOLD"
        
    current_close = closes[-1]
    z_score = (current_close - mean) / stdev
    
    if z_score > 2:
        signal = "SELL 🔴"
    elif z_score < -2:
        signal = "BUY 🟢"
    else:
        signal = "HOLD 🟡"
        
    return z_score, signal
