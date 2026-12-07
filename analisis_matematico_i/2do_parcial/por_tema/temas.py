r"""Frecuencia de temas en las hojas del 2do parcial de AM1.

Lee las marcas `<!-- temas: COD COD -->` que tiene cada ejercicio de Parciales_2do_Parcial.md
y los códigos del título antes de la raya (`### R · Ej. 1a y E5 · Ej. 1b — …` cuenta para R
y E5; `### M · Ej. 2 (= E1 · Ej. 3) — …`, para M y E1).

Comprueba que las frecuencias coinciden con la tabla de la introducción y que cada tema tiene
su cantidad de ejercicios, y genera figuras/fig_frecuencia_temas.{pdf,png}.
Uso: python3 temas.py   (o `make` desde esta carpeta)
"""
import logging
import re
from pathlib import Path

import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
MD = AQUI / "Parciales_2do_Parcial.md"
OUT = AQUI / "figuras"

# Código -> nombre, en el orden del documento (el del cronograma).
TEMAS = {
    "TAY": "1. Taylor",
    "PRIM": "2. Primitivas",
    "EDO": "3. Ecuaciones diferenciales",
    "AREA": "4. Integral definida y área",
    "TFC": "5. TFC: funciones con integral",
    "IMP": "6. Integrales impropias",
    "SER": "7. Sucesiones y series",
    "POT": "8. Series de potencias",
}
# Lo que dice la tabla de la introducción (de 15 hojas).
ESPERADO = {"TAY": 11, "PRIM": 9, "EDO": 7, "AREA": 14, "TFC": 15, "IMP": 12, "SER": 12, "POT": 13}
HOJAS = ["R", "M"] + [f"E{i}" for i in range(1, 8)] + ["H", "P", "I", "V1", "V2", "V3"]
# Ejercicios (títulos ###) por tema, para que la versión corta no pierda ninguno.
EJERCICIOS = {1: 8, 2: 9, 3: 7, 4: 15, 5: 14, 6: 9, 7: 14, 8: 12}
COD = r"\b(R|M|E\d|H|P|I|V\d) · Ej"

texto = MD.read_text(encoding="utf-8")
apariciones = {c: set() for c in TEMAS}
por_tema = {}
tema = None
examenes = []
for linea in texto.splitlines():
    if m := re.match(r"## Tema (\d) ", linea):
        tema = int(m.group(1))
        por_tema[tema] = 0
    elif linea.startswith("## "):
        tema = None
    if re.match(r"### (R|M|E\d|H|P|I|V\d) · ", linea):
        examenes = re.findall(COD, linea.split(" — ")[0])
        por_tema[tema] += 1
    elif linea.startswith("### "):
        examenes = []  # «Lo que hay que saber»
    elif m := re.match(r"<!-- temas: (.+?) -->", linea):
        assert examenes, f"marca fuera de un ejercicio: {linea}"
        for c in m.group(1).split():
            assert c in TEMAS, f"código desconocido: {c}"
            apariciones[c].update(examenes)

assert por_tema == EJERCICIOS, f"ejercicios por tema {por_tema} ≠ {EJERCICIOS}"
frec = {c: len(apariciones[c] & set(HOJAS)) for c in TEMAS}
assert frec == ESPERADO, f"frecuencias {frec} ≠ tabla de la introducción {ESPERADO}"
for e in HOJAS:  # todas las hojas tienen ejercicios marcados
    assert any(e in s for s in apariciones.values()), e
# La tabla de la introducción dice lo mismo
for c, v in ESPERADO.items():
    fila = next(l for l in texto.splitlines() if l.startswith(f"| {TEMAS[c].split('.')[0]}. "))
    assert fila.rstrip().endswith(f"| {v} |"), (fila, v)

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
N = len(HOJAS)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ys = range(len(TEMAS))[::-1]
for yv, c in zip(ys, TEMAS):
    v = frec[c]
    ax.barh(yv, v, height=0.62, color="#1f4e9c" if v >= 13 else "#d98a00")
    ax.text(v + 0.15, yv, f"{v}", va="center", color="#333333")
ax.set_yticks(list(ys), list(TEMAS.values()))
ax.set_xlim(0, N + 0.8)
ax.set_xticks(range(0, N + 1, 3))
ax.set_xlabel(f"hojas en las que aparece (de {N})")
ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color="#dddddd", linewidth=0.6)
ax.set_axisbelow(True)
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=k) for k in ("#1f4e9c", "#d98a00")],
          labels=["en 13 o más de 15", "menos"], loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2,
          frameon=False)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig_frecuencia_temas.{ext}", dpi=200)
print("ok:", frec)
