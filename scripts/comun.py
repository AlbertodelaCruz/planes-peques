"""Utilidades compartidas: carga de datos y formato de fechas en español."""
import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "data"

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

ZONAS = {"torrejon", "corredor", "madrid"}
CATEGORIAS = {
    "deporte": "⚽", "teatro": "🎭", "musica": "🎵", "ciencia": "🔬",
    "taller": "✂️", "navidad": "🎄", "naturaleza": "🌳", "cine": "🎬",
    "museo": "🏛️", "feria": "🎡", "lectura": "📚", "magia": "🪄",
}


def cargar(nombre):
    return json.loads((DATOS / nombre).read_text(encoding="utf-8"))


def d(s):
    return date.fromisoformat(s)


def fecha_corta(f):
    return f"{DIAS[f.weekday()][:3]} {f.day} {MESES[f.month - 1][:3]}"


def texto_fechas(ev):
    """'sáb 5 dic', 'sáb 5 y dom 6 dic', 'del 5 dic al 6 ene'..."""
    if ev.get("dias"):
        dias = [d(x) for x in ev["dias"]]
        if len(dias) <= 3:
            return ", ".join(fecha_corta(x) for x in dias)
        return f"{len(dias)} fechas, del {fecha_corta(dias[0])} al {fecha_corta(dias[-1])}"
    ini, fin = d(ev["inicio"]), d(ev["fin"])
    if ini == fin:
        return fecha_corta(ini)
    if ini <= date.today():
        return f"hasta el {fecha_corta(fin)}"
    return f"del {fecha_corta(ini)} al {fecha_corta(fin)}"


def emoji(ev):
    for c in ev.get("categorias", []):
        if c in CATEGORIAS:
            return CATEGORIAS[c]
    return "✨"
