# 🎈 Planes peques Torrejón

Planes semanales para peques nacidos en 2018 en Torrejón de Ardoz, el Corredor del Henares y Madrid.

- **Web**: https://albertodelacruz.github.io/planes-peques/
- **Telegram**: canal privado (pide el enlace de invitación)

Cada jueves una tarea programada busca planes, actualiza `data/events.json` y crea una edición en
`data/ediciones/`. Al hacer push, la GitHub Action `telegram.yml` la publica en el canal.
Ver `CLAUDE.md` para el detalle.

## Configurar Telegram

1. En Telegram, habla con @BotFather → `/newbot` → guarda el token.
2. Crea el canal privado y añade el bot como administrador (permiso para publicar).
3. Publica cualquier mensaje en el canal y ejecuta:
   `TELEGRAM_BOT_TOKEN=xxx python3 scripts/obtener_chat_id.py` → apunta el id (empieza por -100).
4. Guarda los secretos en el repo:
   `gh secret set TELEGRAM_BOT_TOKEN` y `gh secret set TELEGRAM_CHAT_ID`
5. Prueba: `gh workflow run telegram.yml -f edicion=data/ediciones/AAAA-MM-DD.json`
