"""Muestra el chat_id del canal. Antes: añade el bot como admin del canal y publica
cualquier mensaje en él. Uso: TELEGRAM_BOT_TOKEN=... python scripts/obtener_chat_id.py"""
import json
import os
import urllib.request

token = os.environ["TELEGRAM_BOT_TOKEN"]
with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/getUpdates", timeout=30) as r:
    datos = json.load(r)
vistos = set()
for u in datos.get("result", []):
    chat = (u.get("channel_post") or u.get("my_chat_member") or {}).get("chat")
    if chat and chat["id"] not in vistos:
        vistos.add(chat["id"])
        print(chat["id"], chat.get("type"), chat.get("title"))
if not vistos:
    print("No hay mensajes de canal. Publica algo en el canal y vuelve a ejecutar.")
