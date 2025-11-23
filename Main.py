import requests
import os
import json

URLS = [
    "https://www.pocketgamer.com/zombie-waves/codes/",
    "https://gamertweak.com/zombie-waves-codes/",
    "https://www.game.guide/zombie-waves-codes/",
]

DATA_FILE = "codes.json"

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def load_saved_codes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_codes(codes):
    with open(DATA_FILE, "w") as f:
        json.dump(codes, f)

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot" + TELEGRAM_TOKEN + "/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def extract_codes_from_html(html):
    codes = []
    for part in html.split():
        if len(part) >= 6 and any(char.isdigit() for char in part) and part.isalnum():
            codes.append(part)
    return codes

def main():
    saved_codes = load_saved_codes()
    new_codes = []

    for url in URLS:
        try:
            r = requests.get(url, timeout=10)
            found = extract_codes_from_html(r.text)

            for code in found:
                if code not in saved_codes:
                    new_codes.append(code)
        except:
            pass

    if new_codes:
        for code in new_codes:
            send_telegram_message("🧟 Nuevo código encontrado: " + code)

        save_codes(saved_codes + new_codes)

if __name__ == "__main__":
    main()
