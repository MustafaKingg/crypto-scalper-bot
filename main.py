import time
import schedule
from datetime import datetime, timezone, timedelta
from data_fetcher import get_binance_data, get_funding_rate, get_fear_greed, get_macro_data
from strategy import calculate_zscore
from telegram_sender import send_telegram_message

last_btc_price = 0

def generate_and_send_report():
    print(f"[{datetime.now()}] Generating Daily Edge Report...")
    
    # 1. Crypto Prices
    btc_p, btc_c = get_binance_data("BTCUSDT")
    eth_p, eth_c = get_binance_data("ETHUSDT")
    sol_p, sol_c = get_binance_data("SOLUSDT")
    
    # 2. Fear and Greed
    fng_val, fng_class = get_fear_greed()
    
    # 3. Z-Score
    z_score, signal = calculate_zscore("BTCUSDT", "1h", 10)
    
    # 4. Funding
    funding = get_funding_rate("BTCUSDT")
    
    # 5. Macro
    macro = get_macro_data()
    dxy = macro.get("DXY", {"price": 0, "change": 0})
    spx = macro.get("SPX", {"price": 0, "change": 0})
    
    report = f"""🔥 *SCALPER CRITICAL SIGNALS (MUSTAFA)* 🔥
    
⚡ *Edge Insights & Action*
Data bol raha hai, noise pe dehaan nahi dena. Market open for London & NY overlap.

🪙 *Crypto Prices*
- BTC: ${btc_p:,.2f} ({btc_c}%)
- ETH: ${eth_p:,.2f} ({eth_c}%)
- SOL: ${sol_p:,.2f} ({sol_c}%)

📈 *CMC Fear & Greed:* {fng_val}/100 ({fng_class})

📊 *Derivatives & Edge*
- BTC Funding Rate: {funding:.4f}%
- DXY (Dollar): {dxy['price']:.2f} ({dxy['change']:.2f}%)
- SPX: {spx['price']:.2f} ({spx['change']:.2f}%)

🔬 *BTC Multi-TF (Z-Score 10-Candle)*
- Z-Score: {z_score:.2f}
- Action: *{signal}*

🚨 *Trump & Macro Alerts Box*
- Checking for latest breaking news... (Integrate News API here)
- Watch out for sudden unlocks in top 100 coins!
"""
    send_telegram_message(report)

def emergency_monitor():
    global last_btc_price
    btc_p, _ = get_binance_data("BTCUSDT")
    
    if last_btc_price == 0:
        last_btc_price = btc_p
        return

    # Check for > 2% spike in 1 minute
    change = ((btc_p - last_btc_price) / last_btc_price) * 100
    if abs(change) >= 2.0:
        alert = f"🚨 *EMERGENCY SCALPER ALERT* 🚨\n\nBTC moved by {change:.2f}% in the last minute!\nCurrent Price: ${btc_p:,.2f}\nAction Required!"
        send_telegram_message(alert)
        
    last_btc_price = btc_p

if __name__ == "__main__":
    print("Crypto Agent Started! Waiting for NY/London Overlap...")
    # Render servers run on UTC. 
    # NY (8AM EST) / London Overlap starts at 1:00 PM UTC (which is 6:00 PM PKT)
    schedule.every().day.at("13:00").do(generate_and_send_report)
    
    # Send an initial boot message
    send_telegram_message("✅ *System Booted Successfully on Cloud* \nWaiting for 6:00 PM PKT for the detailed report. Emergency monitor is ACTIVE.")

    while True:
        schedule.run_pending()
        emergency_monitor()
        time.sleep(60)
