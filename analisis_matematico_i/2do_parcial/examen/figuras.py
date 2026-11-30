r"""Figuras de la resolución del 2do parcial de AM1 (29/nov/2026).

Ej. 3: área entre f(x) = 2/(x+1), su tangente en x = 0 y la recta x = 1.
Ej. 4: intervalo de convergencia [-1/3; 5/3) en la recta real.
Ej. 5: solución particular y = 4 / (1 - 4 ln(x^2+1)) con y(0) = 4.

Cada resultado del documento se comprueba con assert antes de dibujar.
Genera en ./figuras/ el PDF vectorial (documento) y el PNG (vista previa del .md).
Uso: python3 figuras.py   (o `make` desde esta carpeta)
"""
import logging
from pathlib import Path

import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

logging.getLogger("fontTools").setLevel(logging.ERROR)

h = 1e-6

# --- Comprobaciones de los resultados del documento --------------------------
# Ej. 1a: primitiva -1/(2 ln^2 x) crece sin cota cuando x -> 1+
for a in (1.01, 1.001, 1.0001):
    assert -0.5 + 1 / (2 * np.log(a) ** 2) > 1e3

# Ej. 1b: suma desde n = 2 = 4/175 (y desde n = 0 sería 1/7)
assert np.isclose(sum((-2) ** n / 5 ** (n + 1) for n in range(2, 200)), 4 / 175)
assert np.isclose(sum((-2) ** n / 5 ** (n + 1) for n in range(0, 200)), 1 / 7)

# Ej. 2: f(1) = -1, f'(1) = -2; G(x) = int_1^{x^2-3} f, F = 5 + x G
f1, df1 = -1, -2
G2, dG2 = 0, 4 * f1                      # G'(x) = 2x f(x^2-3)
d2G2 = 2 * f1 + 4 * 4 * df1              # G''(x) = 2 f(x^2-3) + 4x^2 f'(x^2-3)
F2, dF2, d2F2 = 5 + 2 * G2, G2 + 2 * dG2, 2 * dG2 + 2 * d2G2
assert (F2, dF2, d2F2) == (5, -8, -76)
# control con una f concreta que cumple f(1) = -1, f'(1) = -2: f(t) = 1 - 2t
Fc = lambda x: 5 + x * ((x**2 - 3) - (x**2 - 3) ** 2)  # ∫_1^u (1-2t) dt = u - u²
assert np.isclose((Fc(2 + h) - Fc(2 - h)) / (2 * h), -8, rtol=1e-5)
assert np.isclose((Fc(2 + 1e-4) - 2 * Fc(2) + Fc(2 - 1e-4)) / 1e-8, -76, rtol=1e-4)


# Ej. 3
def f3(x):
    return 2 / (x + 1)


def t3(x):
    return 2 - 2 * x


xs = np.linspace(0, 1, 200001)
assert np.all(f3(xs) - t3(xs) >= -1e-12)            # f por encima de la tangente
assert np.isclose(np.trapezoid(f3(xs) - t3(xs), xs), 2 * np.log(2) - 1)

# Ej. 4: R = 1, centro 2/3; x = -1/3 converge (Leibniz), x = 5/3 diverge
assert np.isclose(3 * (-1 / 3) - 2, -3) and np.isclose(3 * (5 / 3) - 2, 3)
assert np.isclose(sum((-1) ** n / (2 * n + 1) for n in range(200000)), np.pi / 4,
                  atol=1e-5)


# Ej. 5
def y5(x):
    return 4 / (1 - 4 * np.log(x**2 + 1))


XL = np.sqrt(np.exp(0.25) - 1)                       # asíntotas verticales
assert np.isclose(y5(0), 4) and np.isclose(XL, 0.5329, atol=1e-4)
for x0 in (-0.4, 0.1, 0.45):                         # (x^2+1) y' = 2x y^2
    dy = (y5(x0 + h) - y5(x0 - h)) / (2 * h)
    assert np.isclose((x0**2 + 1) * dy, 2 * x0 * y5(x0) ** 2, rtol=1e-5)

# --- Estilo (mismo motor y fuentes que el documento) -------------------------
OUT = Path(__file__).parent / "figuras"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "pgf.texsystem": "xelatex",
    "pgf.rcfonts": False,
    "pgf.preamble": "\n".join([
        r"\usepackage{amsmath}",
        r"\usepackage{fontspec}",
        r"\usepackage{unicode-math}",
        r"\setmainfont{Latin Modern Roman}",
        r"\setmathfont{Latin Modern Math}",
    ]),
    "font.family": "serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

AZUL = "#1f4e9c"
NARANJA = "#d98a00"
VERDE = "#27ae60"
GRIS = "0.55"

coma = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))


def ejes(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(0, color="black", lw=0.8)
    ax.grid(True, color="0.9", lw=0.6)
    ax.xaxis.set_major_formatter(coma)
    ax.yaxis.set_major_formatter(coma)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$", rotation=0)


def guardar(fig, nombre):
    pdf = OUT / f"{nombre}.pdf"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(pdf.with_suffix(".png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("ok:", pdf, "(+ .png)")


# --- Ej. 3 -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(4.8, 3.1))
for tramo in (np.linspace(-3.5, -1.08, 300), np.linspace(-0.92, 3.5, 600)):
    ax.plot(tramo, f3(tramo), color=AZUL, lw=1.8)
ax.plot([], [], color=AZUL, lw=1.8, label=r"$f(x) = \frac{2}{x+1}$")
x = np.linspace(-1, 2, 100)
ax.plot(x, t3(x), color=NARANJA, lw=1.6, ls="--", label=r"tangente $y = 2 - 2x$")
ax.axvline(1, color=GRIS, lw=1.2, ls="-.", label=r"$x = 1$")
ax.axvline(-1, color=GRIS, lw=0.9, ls=":")
ax.text(-1.08, 4.4, r"$x = -1$", color=GRIS, ha="right", fontsize=9)
xa = np.linspace(0, 1, 200)
ax.fill_between(xa, t3(xa), f3(xa), color=VERDE, alpha=0.35, lw=0)
ax.plot(0, 2, "o", color="black", ms=5, zorder=5)
ax.annotate(r"$(0;\,2)$", (0, 2), xytext=(0.15, 2.35))
ax.annotate(r"$A = 2\ln 2 - 1 \approx 0{,}386$", (0.6, 0.9), xytext=(1.4, 2.4),
            color="#1b7a43", arrowprops=dict(arrowstyle="-", color="#1b7a43", lw=0.8))
ejes(ax, (-3.5, 3.5), (-4.5, 5))
ax.legend(loc="lower right", fontsize=8.5, frameon=True)
guardar(fig, "fig_ej3_area")

# --- Ej. 4 -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 1.5))
a, b = -1 / 3, 5 / 3
ax.axhline(0, color="black", lw=0.8)
ax.plot([a, b], [0, 0], color=VERDE, lw=4, solid_capstyle="butt")
ax.plot(a, 0, "o", color=VERDE, ms=9, zorder=5)
ax.plot(b, 0, "o", mfc="white", mec="#b03a2e", mew=1.8, ms=9, zorder=5)
for xp, t in [(a, r"$-\frac{1}{3}$"), (2 / 3, r"$\frac{2}{3}$"), (b, r"$\frac{5}{3}$")]:
    ax.plot([xp, xp], [-0.08, 0.08], color="black", lw=0.8)
    ax.text(xp, -0.45, t, ha="center")
ax.text(2 / 3, 0.3, r"CV absoluta: $|3x - 2| < 3$", ha="center", fontsize=8.5)
ax.text(a, -0.85, "CV (Leibniz)", ha="center", fontsize=8.5, color="#1b7a43")
ax.text(b, -0.85, r"DV ($\sim\sum\frac{1}{n}$)", ha="center", fontsize=8.5,
        color="#b03a2e")
for xp in (-1.4, 2.7):
    ax.text(xp, 0.3, "DV", ha="center", fontsize=8.5, color="#b03a2e")
ax.set_xlim(-2, 3.4)
ax.set_ylim(-1.05, 0.6)
ax.axis("off")
guardar(fig, "fig_ej4_intervalo")

# --- Ej. 5 -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(4.6, 2.6))
x = np.linspace(-XL + 0.012, XL - 0.012, 600)
ax.plot(x, y5(x), color=AZUL, lw=1.8,
        label=r"$y = \frac{4}{1 - 4\ln(x^2+1)}$")
for xp in (-XL, XL):
    ax.axvline(xp, color=GRIS, lw=0.9, ls=":")
ax.text(XL + 0.03, 28, r"$x = \sqrt{e^{1/4} - 1} \approx 0{,}533$", color=GRIS,
        fontsize=9)
ax.plot(0, 4, "o", color=VERDE, ms=7, zorder=5)
ax.annotate(r"$(0;\,4)$", (0, 4), xytext=(0.06, 8), color=VERDE)
ejes(ax, (-1, 1.3), (-2, 40))
ax.legend(loc="upper left", fontsize=9)
guardar(fig, "fig_ej5_solucion")
