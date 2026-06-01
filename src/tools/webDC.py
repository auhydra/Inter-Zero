import requests
import os
from dotenv import load_dotenv

load_dotenv()

def notify_discord(url_webhook: str = None):
    if not url_webhook:
        url_webhook = os.getenv('DISCORD_WEBHOOK')
    if not url_webhook:
        return

    payload = {
        "embeds": [
            {
                "title": "AuHydra - InterZero",
                "description": "**Добро пожаловать в InterZero!**\nПользователь успешно добавлен (+1)\nИспользуйте функцию панели logger для входа вручную с токеном.",
                "color": 8388736
            }
        ]
    }
    
    try:
        requests.post(url_webhook, json=payload)
    except Exception as e:
        print(f"{e}")