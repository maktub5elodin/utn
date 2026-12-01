r"""Arma el .md de la versión corta a partir del documento completo.

intro.md (propio de esta versión) + las secciones de ../Parciales_1er_Parcial.md
cuyos títulos empiezan con SECCIONES, en ese orden. Las figuras se toman de
../figuras/ y el apéndice de resultados pasa a ser el B (no hay apéndice de frecuencia).
Escribe .build/Prioritarios_1er_Parcial.md, que no se versiona.
Uso: python3 extraer.py   (o `make` desde esta carpeta)
"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COMPLETO = AQUI.parent / "Parciales_1er_Parcial.md"
SALIDA = AQUI / ".build" / "Prioritarios_1er_Parcial.md"

# Prefijo del título -> título en esta versión (None: igual).
SECCIONES = {
    "## Tema 4 ": None,
    "## Tema 5 ": None,
    "## Tema 7 ": None,
    "## Tema 8 ": None,
    "## Apéndice A ": None,
    "## Apéndice C ": "## Apéndice B — Resultados por parcial",
}
# Ejercicios esperados por tema (para no perder ninguno al cortar).
EJERCICIOS = {"## Tema 4 ": 6, "## Tema 5 ": 9, "## Tema 7 ": 8, "## Tema 8 ": 10}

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
for k, (j, i) in enumerate(inicios):
    fin = inicios[k + 1][0] if k + 1 < len(inicios) else len(lineas)
    secciones[lineas[i]] = lineas[j:fin]

partes = [(AQUI / "intro.md").read_text(encoding="utf-8").rstrip() + "\n"]
for prefijo, nuevo in SECCIONES.items():
    titulos = [t for t in secciones if t.startswith(prefijo)]
    assert len(titulos) == 1, f"{prefijo!r}: {titulos}"
    bloque = secciones[titulos[0]]
    if nuevo:
        bloque = [nuevo if l == titulos[0] else l for l in bloque]
    if prefijo in EJERCICIOS:
        n = sum(1 for l in bloque if re.match(r"### (R|E\d|T1) · ", l))
        assert n == EJERCICIOS[prefijo], f"{prefijo}: {n} ejercicios"
    partes.append("\n".join(bloque).rstrip() + "\n")

md = "\n".join(partes).replace("](figuras/", "](../figuras/")
for fig in re.findall(r"\]\(\.\./figuras/([^)]+)\.png\)", md):
    assert (AQUI.parent / "figuras" / f"{fig}.pdf").exists(), f"falta ../figuras/{fig}.pdf"
SALIDA.parent.mkdir(exist_ok=True)
SALIDA.write_text(md, encoding="utf-8")
print("ok:", SALIDA.relative_to(AQUI), f"({sum(EJERCICIOS.values())} ejercicios)")
