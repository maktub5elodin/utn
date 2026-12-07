r"""Arma el .md de la versión corta a partir del documento completo.

intro.md (propio de esta versión) + las secciones de ../Parciales_2do_Parcial.md cuyos títulos
empiezan con SECCIONES, en ese orden. De los Temas 6 y 7 (el V o F) se toman solo «Lo que hay
que saber» y los ejercicios del parcial rendido (R). Las figuras se toman de ../figuras/ y el
apéndice de resultados pasa a ser el B (no hay apéndice de frecuencia).
Escribe .build/Prioritarios_2do_Parcial.md, que no se versiona.
Uso: python3 extraer.py   (o `make` desde esta carpeta)
"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COMPLETO = AQUI.parent / "Parciales_2do_Parcial.md"
SALIDA = AQUI / ".build" / "Prioritarios_2do_Parcial.md"

# Prefijo del título -> (título en esta versión o None, solo teoría + R).
SECCIONES = {
    "## Tema 3 ": (None, False),
    "## Tema 4 ": (None, False),
    "## Tema 5 ": (None, False),
    "## Tema 6 ": ("## Tema 6 — Integrales impropias: la teoría y tu V o F", True),
    "## Tema 7 ": ("## Tema 7 — Sucesiones y series numéricas: la teoría y tu V o F", True),
    "## Tema 8 ": (None, False),
    "## Apéndice A ": (None, False),
    "## Apéndice C ": ("## Apéndice B — Resultados por examen", False),
}
# Ejercicios esperados por tema (para no perder ninguno al cortar).
EJERCICIOS = {"## Tema 3 ": 7, "## Tema 4 ": 15, "## Tema 5 ": 14, "## Tema 6 ": 1, "## Tema 7 ": 1,
              "## Tema 8 ": 12}
EJ = re.compile(r"### (R|M|E\d|H|P|I|V\d) · ")

texto = COMPLETO.read_text(encoding="utf-8")
# Las fuentes (bloque solo-md del final) son del documento completo.
texto = re.sub(r"<!-- solo-md -->.*?<!-- /solo-md -->\n?", "", texto, flags=re.S)
lineas = texto.splitlines()

# Cada sección empieza en su «## …» o en el salto de página que la precede.
inicios = []
for i, linea in enumerate(lineas):
    if linea.startswith("## "):
        j = i
        while j > 0 and lineas[j - 1].strip() == "":
            j -= 1
        if j > 0 and lineas[j - 1].strip() == "<!-- salto-pagina -->":
            j -= 1
        inicios.append((j, i))
secciones = {}
for m, (j, i) in enumerate(inicios):
    fin = inicios[m + 1][0] if m + 1 < len(inicios) else len(lineas)
    secciones[lineas[i]] = lineas[j:fin]


def solo_teoria_y_r(bloque):
    """Deja la cabecera, «Lo que hay que saber» y los ejercicios cuyo título empieza con R."""
    salida, copiar = [], True
    for linea in bloque:
        if linea.startswith("### "):
            copiar = not EJ.match(linea) or linea.startswith("### R · ")
        if copiar:
            salida.append(linea)
    return salida


partes = [(AQUI / "intro.md").read_text(encoding="utf-8").rstrip() + "\n"]
for prefijo, (nuevo, recortar) in SECCIONES.items():
    titulos = [t for t in secciones if t.startswith(prefijo)]
    assert len(titulos) == 1, f"{prefijo!r}: {titulos}"
    bloque = secciones[titulos[0]]
    if recortar:
        bloque = solo_teoria_y_r(bloque)
    if nuevo:
        bloque = [nuevo if l == titulos[0] else l for l in bloque]
    if prefijo in EJERCICIOS:
        cant = sum(1 for l in bloque if EJ.match(l))
        assert cant == EJERCICIOS[prefijo], f"{prefijo}: {cant} ejercicios"
    partes.append("\n".join(bloque).rstrip() + "\n")

md = "\n".join(partes).replace("](figuras/", "](../figuras/")
for fig in re.findall(r"\]\(\.\./figuras/([^)]+)\.png\)", md):
    assert (AQUI.parent / "figuras" / f"{fig}.pdf").exists(), f"falta ../figuras/{fig}.pdf"
SALIDA.parent.mkdir(exist_ok=True)
SALIDA.write_text(md, encoding="utf-8")
print("ok:", SALIDA.relative_to(AQUI), f"({sum(EJERCICIOS.values())} ejercicios)")
