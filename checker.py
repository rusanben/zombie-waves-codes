import requests
import re

# URLs donde buscar códigos (añadiré más si quieres)
URLS = [
    "https://www.pocketgamer.com/zombie-waves/codes/",
    "https://gamertweak.com/zombie-waves-codes/",
    "https://www.game.guide/zombie-waves-codes/",
]

TELEGRAM_TOKEN = "<TOKEN_DEL_BOT>"
CHAT_ID = "<TU_CHAT_ID>"

def extract_codes(text):
    # Busca patrones tipo: ZOMBIE2024, FREEGEMS, etc.
    return re.findall(r"[A-Z0-9]{6,20}", text)

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def main():
    # 1. Cargar códigos antiguos
    with open("codes.txt", "r") as f:
        old_codes = set(code.strip() for code in f.readlines())

    new_codes = set()

    # 2. Revisar webs
    for url in URLS:
        try:
            r = requests.get(url, timeout=10)
            found = extract_codes(r.text)
            for code in found:
                if code not in old_codes:
                    new_codes.add(code)
        except:
            pass

    # 3. Si hay nuevos códigos
    if new_codes:
        # Guardarlos
        with open("codes.txt", "a") as f:
            for code in new_codes:
                f.write(code + "\n")

        # Enviar aviso por Telegram
        msg = "🧟‍♂️ ¡Nuevos códigos de Zombie Waves!\n\n" + "\n".join(new_codes)
        send_telegram(msg)

if __name__ == "__main__":
    main()
