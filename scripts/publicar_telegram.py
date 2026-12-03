"""Publica una edición en el canal de Telegram.

Uso:  python scripts/publicar_telegram.py data/ediciones/2026-12-04.json [--dry-run]
Variables de entorno: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
"""
import html
import json
import os
import sys
import urllib.request
from pathlib import Path

from comun import cargar, emoji, texto_fechas

LIMITE = 4000  # Telegram admite 4096 caracteres por mensaje


def bloque_evento(ev, web):
    e = html.escape
    lineas = [
        f'{emoji(ev)} <b><a href="{web}#{ev["id"]}">{e(ev["titulo"])}</a></b>',
        f'📅 {e(texto_fechas(ev))} · 📍 {e(ev["municipio"])} · 💶 {e(ev["precio"])}',
        e(ev["resumen"]),
    ]
    ins = ev.get("inscripcion") or {}
    if ins.get("necesaria"):
        nota = f" ({e(ins['nota'])})" if ins.get("nota") else ""
        lineas.append(f"⚠️ Requiere inscripción{nota}")
    return "\n".join(lineas)


def construir_mensajes(edicion, eventos, web):
    por_id = {ev["id"]: ev for ev in eventos}
    cabecera = f"<b>{html.escape(edicion['titulo'])}</b>"
    if edicion.get("intro"):
        cabecera += "\n" + html.escape(edicion["intro"])
    pie = f'👉 <a href="{web}">Ver todos los planes y filtrar</a>'

    mensajes, actual = [], cabecera
    for eid in edicion["eventos"]:
        b = bloque_evento(por_id[eid], web)
        if len(actual) + len(b) + 2 > LIMITE:
            mensajes.append(actual)
            actual = b
        else:
            actual += "\n\n" + b
    if len(actual) + len(pie) + 2 > LIMITE:
        mensajes.append(actual)
        actual = pie
    else:
        actual += "\n\n" + pie
    mensajes.append(actual)
    return mensajes


def enviar(token, chat_id, texto):
    datos = json.dumps({
        "chat_id": chat_id, "text": texto, "parse_mode": "HTML",
        "link_preview_options": {"is_disabled": True},
    }).encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/sendMessage", data=datos,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        resp = json.load(r)
    if not resp.get("ok"):
        raise RuntimeError(resp)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    edicion = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    web = cargar("config.json")["web"]
    mensajes = construir_mensajes(edicion, cargar("events.json"), web)
    if "--dry-run" in sys.argv:
        print("\n\n----- mensaje -----\n".join(mensajes))
        return
    token, chat = os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"]
    for m in mensajes:
        enviar(token, chat, m)
    print(f"Publicados {len(mensajes)} mensaje(s)")


if __name__ == "__main__":
    main()
