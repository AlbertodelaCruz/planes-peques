"""Valida data/events.json y las ediciones. Sale con código 1 si hay errores."""
import re
import sys

from comun import CATEGORIAS, DATOS, ZONAS, cargar, d

OBLIGATORIOS = ["id", "titulo", "resumen", "descripcion", "categorias", "inicio", "fin",
                "horario", "lugar", "municipio", "zona", "precio", "gratis", "url", "anadido"]


def validar():
    errores = []
    eventos = cargar("events.json")
    ids = set()
    for i, ev in enumerate(eventos):
        donde = f"evento {i} ({ev.get('id', '?')})"
        for campo in OBLIGATORIOS:
            if campo not in ev or ev[campo] in ("", None):
                errores.append(f"{donde}: falta '{campo}'")
        if not re.fullmatch(r"[a-z0-9-]+", ev.get("id", "")):
            errores.append(f"{donde}: id debe ser [a-z0-9-]")
        if ev.get("id") in ids:
            errores.append(f"{donde}: id duplicado")
        ids.add(ev.get("id"))
        if ev.get("zona") not in ZONAS:
            errores.append(f"{donde}: zona inválida {ev.get('zona')}")
        for c in ev.get("categorias", []):
            if c not in CATEGORIAS:
                errores.append(f"{donde}: categoría desconocida '{c}'")
        try:
            if d(ev["inicio"]) > d(ev["fin"]):
                errores.append(f"{donde}: inicio posterior a fin")
            for x in ev.get("dias", []):
                if not d(ev["inicio"]) <= d(x) <= d(ev["fin"]):
                    errores.append(f"{donde}: día {x} fuera de rango")
        except (KeyError, ValueError) as e:
            errores.append(f"{donde}: fecha inválida ({e})")
        if not str(ev.get("url", "")).startswith("http"):
            errores.append(f"{donde}: url inválida")

    for f in sorted((DATOS / "ediciones").glob("*.json")):
        ed = cargar(f"ediciones/{f.name}")
        for campo in ("titulo", "eventos"):
            if not ed.get(campo):
                errores.append(f"{f.name}: falta '{campo}'")
        for eid in ed.get("eventos", []):
            if eid not in ids:
                errores.append(f"{f.name}: evento '{eid}' no existe en events.json")
    return errores


if __name__ == "__main__":
    errs = validar()
    for e in errs:
        print("ERROR:", e)
    print("OK" if not errs else f"{len(errs)} errores")
    sys.exit(1 if errs else 0)
