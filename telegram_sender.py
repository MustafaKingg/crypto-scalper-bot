import requests
import urllib.parse
import time

BOT_TOKEN = "8916935628:AAFr0ahfVgXs-WhlEUDvQkFcgaiovwLqBsA"
CHAT_ID = "7735420740"

def send_telegram_message(text):
    """Sends a markdown formatted message to Telegram."""
    # Split message if it's too long (Telegram limit is 4096)
    if len(text) > 4000:
        parts = [text[i:i+4000] for i in range(0, len(text), 4000)]
        for part in parts:
            _send(part)
            time.sleep(1)
    else:
        _send(text)

def _send(text):
    try:
        encoded_text = urllib.parse.quote(text)
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage?chat_id={CHAT_ID}&text={encoded_text}&parse_mode=Markdown"
        response = requests.get(url, timeout=10)
        return response.json()
    except Exception as e:
        print(f"Error sending message: {e}")
        return None
