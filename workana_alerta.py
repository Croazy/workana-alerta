import requests
from bs4 import BeautifulSoup
import time

TOKEN = "8289463771:AAHqZIOVnqUl0hO1CF-vNidu4Ks06LsjpJo"
CHAT_ID = "984004967"

URL = "https://www.workana.com/jobs?category=design-multimedia"

KEYWORDS = [
    "youtube",
    "miniatura",
    "miniaturas",
    "thumbnail",
    "thumbnails",
    "canal"
]

vistos = set()

def enviar_telegram(mensaje):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": mensaje}
    )

def revisar_workana():
    r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")

    proyectos = soup.select("article")

    for p in proyectos:
        titulo = p.get_text(" ").lower()

        if any(k in titulo for k in KEYWORDS):
            link = p.find("a", href=True)
            if not link:
                continue

            url_proyecto = "https://www.workana.com" + link["href"]

            if url_proyecto not in vistos:
                vistos.add(url_proyecto)
                enviar_telegram(
                    f"🟢 Nuevo llamado en Workana\n{url_proyecto}"
                )

print("🤖 Vigilando Workana...")
while True:
    revisar_workana()
    time.sleep(600)  # cada 10 minutos
