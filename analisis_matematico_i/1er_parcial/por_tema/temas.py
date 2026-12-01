r"""Frecuencia de temas en los modelos del 1er parcial de AM1.

Lee las marcas `<!-- temas: COD COD -->` que tiene cada ejercicio de
Parciales_1er_Parcial.md y el código del título (`### E6 · Ej. 1b — …`; el rendido
`### R · Ej. 1b (= E3 · Ej. 1b)` cuenta también para el E3 y `### E5 · Ej. 3 y E8 · Ej. 4`, para los dos; los T2 van abreviados
dentro de los T1, así que el parcial de 2023 cuenta una vez).

Comprueba que las frecuencias coinciden con la tabla de la introducción y genera
figuras/fig_frecuencia_temas.{pdf,png}.
Uso: python3 temas.py   (o `make` desde esta carpeta)
"""
import logging
import re
from pathlib import Path

import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
MD = AQUI / "Parciales_1er_Parcial.md"
OUT = AQUI / "figuras"

# Código -> nombre, en el orden del documento (el del cronograma).
TEMAS = {
    "LIM": "1. Límites",
    "ASI": "2. Asíntotas",
    "BOL": "3. Bolzano",
    "CONT": "4. Continuidad y derivabilidad",
    "TAN": "5. Recta tangente",
    "ROL": "6. Rolle y Lagrange",
    "EST": "7. Estudio de funciones",
    "OPT": "8. Optimización",
}
# Lo que dice la tabla de la introducción (de 9 modelos).
ESPERADO = {"LIM": 4, "ASI": 5, "BOL": 5, "CONT": 8, "TAN": 9, "ROL": 2, "EST": 9, "OPT": 9}
MODELOS = [f"E{i}" for i in range(1, 9)] + ["T1"]

apariciones = {c: set() for c in TEMAS}
examenes = []
for linea in MD.read_text(encoding="utf-8").splitlines():
    if re.match(r"### (R|E\d|T1) · ", linea):
        # todos los códigos del título antes de la raya: «E5 · Ej. 3 y E8 · Ej. 4», «(= E3 · …)»
        examenes = re.findall(r"\b(R|E\d|T1) · Ej", linea.split(" — ")[0])
    elif linea.startswith("### "):
        examenes = []  # «Lo que hay que saber»
    elif m := re.match(r"<!-- temas: (.+?) -->", linea):
        assert examenes, f"marca fuera de un ejercicio: {linea}"
        for c in m.group(1).split():
            assert c in TEMAS, f"código desconocido: {c}"
            apariciones[c].update(examenes)

frec = {c: len(apariciones[c] & set(MODELOS)) for c in TEMAS}
assert frec == ESPERADO, f"frecuencias {frec} ≠ tabla de la introducción {ESPERADO}"
for e in MODELOS:  # todos los modelos tienen ejercicios marcados
    assert any(e in s for s in apariciones.values()), e

logging.getLogger("fontTools").setLevel(logging.ERROR)
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "pgf.texsystem": "xelatex",
    "pgf.rcfonts": False,
    "pgf.preamble": "\n".join([r"\usepackage{fontspec}", r"\setmainfont{Latin Modern Roman}"]),
    "font.family": "serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})
N = len(MODELOS)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ys = range(len(TEMAS))[::-1]
for yv, c in zip(ys, TEMAS):
    v = frec[c]
    ax.barh(yv, v, height=0.62, color="#1f4e9c" if v >= 8 else "#d98a00")
    ax.text(v + 0.12, yv, f"{v}", va="center", color="#333333")
ax.set_yticks(list(ys), list(TEMAS.values()))
ax.set_xlim(0, N + 0.6)
ax.set_xticks(range(N + 1))
ax.set_xlabel(f"modelos en los que aparece (de {N})")
ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color="#dddddd", linewidth=0.6)
ax.set_axisbelow(True)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=k) for k in ("#1f4e9c", "#d98a00")],
          labels=["en 8 o 9 de 9: cae siempre", "a veces"], loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2, frameon=False)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig_frecuencia_temas.{ext}", dpi=200)
print("ok:", frec)
