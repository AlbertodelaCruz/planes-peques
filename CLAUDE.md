# Planes peques Torrejón

Recopilación semanal de planes para peques **nacidos en 2018** (calcula su edad en la fecha del plan:
8 años en 2026, 9 en 2027…; vale cualquier plan apto para esa edad ±2 años)
en Torrejón de Ardoz y alrededores. Se publica en una web (GitHub Pages, este repo) y en un
canal privado de Telegram (lo publica una GitHub Action al hacer push de una edición nueva).

## Tarea semanal (la ejecuta una tarea programada cada jueves)

Hoy es el día de ejecución. **Ventana** = desde el viernes siguiente (o de hoy, si hoy es viernes) hasta el jueves de la semana siguiente.

1. Lee `data/events.json` (planes ya publicados) y `data/config.json` (festivos).
2. Busca en la web planes dentro de la ventana. Reglas de zona:
   - **Sábados, domingos y festivos** (`festivos` en config.json): Torrejón, Corredor del Henares **y Madrid capital**.
   - **Lunes a viernes no festivos**: **solo Torrejón y alrededores cercanos** (Torrejón, Alcalá de Henares,
     Coslada, San Fernando de Henares, Mejorada del Campo, Ajalvir, Daganzo, Paracuellos de Jarama, Loeches).
     Nada de Madrid capital entre semana.
3. Fuentes recomendadas (no son las únicas):
   - Ayuntamiento de Torrejón (agenda, Teatro José María Rodero, Casa de la Cultura, bibliotecas, Parque Europa, Mágicas Navidades)
   - Agendas municipales de Alcalá de Henares, Coslada, San Fernando, Mejorada, Paracuellos
   - Madrid: agenda del Ayuntamiento/esmadrid, Matadero, Conde Duque, CaixaForum, Museo Nacional de Ciencias Naturales,
     Planetario, Museo del Prado/Thyssen/Reina Sofía (actividades familiares), Teatros del Canal, Comunidad de Madrid
   - Webs de planes con niños en Madrid, y clubes/federaciones deportivas (jornadas de puertas abiertas, carreras infantiles, partidos asequibles)
4. Criterios:
   - Apto para peques nacidos en 2018 (su edad en la fecha del plan). Descarta lo pensado solo para edades
     claramente menores (bebés, infantil) o solo para adolescentes/adultos.
   - **Verifica cada plan en su página oficial o de venta**: fechas del año correcto, horario, precio y lugar.
     Si no puedes confirmar fechas y lugar, **no lo incluyas**. Nunca inventes datos.
   - Variedad: intenta incluir algún plan de deporte, alguno gratis y alguno bajo techo.
   - No repitas planes que ya estén en `events.json` (compara también por título y lugar, no solo por id).
     Un plan largo ya publicado (p. ej. una feria de Navidad) puede volver a mencionarse en la edición si sigue vigente, sin duplicarlo.
5. Añade los planes nuevos al final de `data/events.json` con el esquema de abajo. Apunta a 8–15 planes nuevos por semana.
6. Crea `data/ediciones/AAAA-MM-DD.json` (fecha de hoy) con los **6–8 planes destacados** para Telegram, ordenados por fecha.
   Incluye primero los del finde. Si un plan requiere inscripción y abre plazo pronto, destácalo.
7. Ejecuta `python3 scripts/validar.py` y corrige hasta que diga OK.
   Revisa el mensaje con `python3 scripts/publicar_telegram.py data/ediciones/AAAA-MM-DD.json --dry-run`.
8. `git add data && git commit -m "Planes semana AAAA-MM-DD" && git push origin main`.
   El push de la edición nueva dispara la publicación en Telegram. **No vuelvas a hacer push de una edición ya existente.**

## Esquema de un plan (`data/events.json` es una lista)

```json
{
  "id": "slug-corto-aaaa-mm-dd",
  "titulo": "Nombre del plan",
  "resumen": "Una frase (máx. ~120 caracteres) para Telegram",
  "descripcion": "2–4 frases: qué es, por qué les puede gustar a peques nacidos en 2018, detalles prácticos",
  "categorias": ["deporte"],
  "inicio": "2026-12-05",
  "fin": "2026-12-05",
  "dias": ["2026-12-05"],
  "horario": "12:00 y 17:00",
  "lugar": "Teatro José María Rodero",
  "municipio": "Torrejón de Ardoz",
  "zona": "torrejon",
  "precio": "5 €",
  "gratis": false,
  "interior": true,
  "edad": "A partir de 6 años",
  "inscripcion": {"necesaria": true, "url": "https://...", "abre": "2026-12-01", "nota": "plazas limitadas"},
  "url": "https://pagina-oficial",
  "anadido": "2026-12-03"
}
```

- `categorias`: deporte, teatro, musica, ciencia, taller, navidad, naturaleza, cine, museo, feria, lectura, magia.
- `zona`: `torrejon` (Torrejón), `corredor` (resto del Corredor/alrededores), `madrid` (Madrid capital y resto).
- `dias`: opcional; úsalo cuando el plan es solo en días concretos dentro de inicio–fin. Si es diario, omítelo.
- `interior`: true / false / null (desconocido). `edad`, `inscripcion`: opcionales.
- `anadido`: fecha de hoy.

## Edición (`data/ediciones/AAAA-MM-DD.json`)

```json
{
  "titulo": "🎈 Planes del finde 5–8 dic",
  "intro": "Una o dos frases cercanas presentando la semana (puente, tiempo previsto, etc.)",
  "eventos": ["id-1", "id-2"]
}
```
