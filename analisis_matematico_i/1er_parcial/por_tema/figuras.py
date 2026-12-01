r"""Figuras del 1er parcial de AM1 por tema (una por ejercicio).

Tema 1 — Límites
  fig_lim_e1: E1 · 1b, los dos miembros cerca de x = 0 (valen 1 y 0).
  fig_lim_e6: E6 · 1b, el cociente con k = 24 tiende a 2.
  fig_lim_e7: E7 · 1b, los dos miembros con k = -4 tienden a -4.
  fig_lim_t1: T1 · 1b (y T2 · 1a), el 1^∞ tiende a 1 y la acotada por infinitésimo a 0.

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


def cerca(f, a, L, lados=(-1, 1), h=1e-5, tol=1e-3):
    """f(a ± h) ≈ L: comprobación numérica de un límite."""
    for s in lados:
        v = f(a + s * h)
        assert abs(v - L) < tol, f"lim en {a}: f({a + s * h}) = {v}, se esperaba {L}"


# =============================================================================
# Tema 1 — Límites
# =============================================================================

# E1 · 1b: primer miembro → 1, segundo → 0 (Falso)
def e1_izq(x):
    return (np.sqrt(1 + np.sin(x)) - np.sqrt(1 - np.sin(x))) / x


def e1_der(x):
    return x**2 * np.cos(1 / x) / np.tan(x)


cerca(e1_izq, 0, 1)
cerca(e1_der, 0, 0)
# forma simplificada por el conjugado = original
for x0 in (-0.7, 0.3, 1.1):
    simpl = 2 * np.sin(x0) / x0 / (np.sqrt(1 + np.sin(x0)) + np.sqrt(1 - np.sin(x0)))
    assert np.isclose(simpl, e1_izq(x0))

# E6 · 1b: (x + k) / (2(√(x²+kx+9) + 3)) → k/12 = 2  ⇒  k = 24
K6 = 24
assert K6 / 12 == 2


def e6(x, k=K6):
    return (np.sqrt(x**2 + k * x + 9) - 3) / (2 * x)


cerca(e6, 0, 2)
for k in (-5, 3, 10):  # el límite vale k/12 para cualquier k
    cerca(lambda x: e6(x, k), 0, k / 12)

# E7 · 1b: primer miembro → -4; segundo → k; k = -4
K7 = -4


def e7_izq(x):
    return (3 * np.sqrt(1 + 2 * x) - 9) / (2 - np.sqrt(x))


def e7_der(x, k=K7):
    return x + k - np.sqrt(x**2 + 1)


cerca(e7_izq, 4, -4)
for x0 in (1.0, 2.5, 7.0):  # simplificación por los dos conjugados
    assert np.isclose(-6 * (2 + np.sqrt(x0)) / (np.sqrt(1 + 2 * x0) + 3), e7_izq(x0))
assert abs(e7_der(1e6) - K7) < 1e-5


# T1 · 1b y T2 · 1a: 1^∞ → e^0 = 1; e^{-x} sen(cx) → 0 (Falso)
def t_pot(x, c):
    return ((x**2 + c) / (x**2 - c)) ** x


for c, cs in ((1, 2), (2, 3)):  # (T1), (T2)
    assert abs(t_pot(1e5, c) - 1) < 1e-4
    assert abs(np.exp(-50) * np.sin(cs * 50)) < 1e-20
    # g·(f − 1) = 2c·x/(x² − c) → 0
    assert abs(1e6 * 2 * c / (1e12 - c)) < 1e-5

# =============================================================================
# Estilo (mismo motor y fuentes que el documento)
# =============================================================================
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


def hueco(ax, x, y, color):
    """Punto vacío: el límite vale y, pero la función no está definida en x."""
    ax.plot(x, y, "o", ms=7, mfc="white", mec=color, mew=1.6, zorder=6)


def guardar(fig, nombre):
    pdf = OUT / f"{nombre}.pdf"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(pdf.with_suffix(".png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("ok:", pdf, "(+ .png)")


def sin_cero(a, b, n=4000, eps=1e-3, centro=0.0):
    x = np.linspace(a, b, n)
    return x[np.abs(x - centro) > eps]


# --- E1 · 1b -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 3.3))
x = sin_cero(-1.2, 1.2, 20001)
ax.plot(x, e1_izq(x), color=AZUL, lw=1.8,
        label=r"$\dfrac{\sqrt{1+\mathrm{sen}\,x}-\sqrt{1-\mathrm{sen}\,x}}{x}$")
ax.plot(x, e1_der(x), color=NARANJA, lw=1.3,
        label=r"$\dfrac{x^2\cos(1/x)}{\mathrm{tg}\,x}$")
hueco(ax, 0, 1, AZUL)
hueco(ax, 0, 0, NARANJA)
ax.annotate(r"tiende a $1$", (0, 1), xytext=(0.35, 1.25), color=AZUL,
            arrowprops=dict(arrowstyle="-", color=AZUL, lw=0.8))
ax.annotate(r"tiende a $0$", (0, 0), xytext=(0.35, -0.55), color=NARANJA,
            arrowprops=dict(arrowstyle="-", color=NARANJA, lw=0.8))
ejes(ax, (-1.2, 1.2), (-0.9, 1.6))
ax.legend(loc="lower left", fontsize=8.5, frameon=True)
guardar(fig, "fig_lim_e1")

# --- E6 · 1b -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.2, 3.1))
x0 = -12 + np.sqrt(135)  # raíz de x² + 24x + 9: el dominio empieza ahí
x = sin_cero(x0 + 1e-9, 3, 4000)
ax.plot(x, e6(x), color=AZUL, lw=1.8,
        label=r"$\dfrac{\sqrt{x^2+24x+9}-3}{2x}$")
ax.axhline(2, color=GRIS, ls=":", lw=1.1)
hueco(ax, 0, 2, AZUL)
ax.annotate(r"$(0;\,2)$: el límite pedido", (0, 2), xytext=(0.55, 3.0), color=VERDE,
            arrowprops=dict(arrowstyle="-", color=VERDE, lw=0.8))
ejes(ax, (-0.6, 3), (-0.3, 3.8))
ax.legend(loc="lower right", fontsize=9, frameon=True)
guardar(fig, "fig_lim_e6")

# --- E7 · 1b -----------------------------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.0))
x = sin_cero(0, 10, 4000, eps=1e-3, centro=4)
a1.plot(x, e7_izq(x), color=AZUL, lw=1.8)
hueco(a1, 4, -4, AZUL)
a1.annotate(r"$(4;\,-4)$", (4, -4), xytext=(5.3, -5.6), color=VERDE,
            arrowprops=dict(arrowstyle="-", color=VERDE, lw=0.8))
ejes(a1, (0, 10), (-7, 0.5))
a1.set_title(r"$\dfrac{3\sqrt{1+2x}-9}{2-\sqrt{x}}$ cerca de $x=4$", fontsize=9.5)
x = np.linspace(0, 20, 600)
a2.plot(x, e7_der(x), color=NARANJA, lw=1.8)
a2.axhline(-4, color=GRIS, ls=":", lw=1.1)
a2.text(11, -3.7, r"$y=-4$", color=GRIS)
ejes(a2, (0, 20), (-7, 0.5))
a2.set_title(r"$x-4-\sqrt{x^2+1}$ con $x\to+\infty$", fontsize=9.5)
fig.tight_layout()
guardar(fig, "fig_lim_e7")

# --- T1 · 1b -----------------------------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.0))
x = np.linspace(1.15, 30, 2000)
a1.plot(x, t_pot(x, 1), color=AZUL, lw=1.8)
a1.axhline(1, color=GRIS, ls=":", lw=1.1)
a1.text(20, 1.25, r"$y=1$", color=GRIS)
ejes(a1, (0, 30), (0, 6))
a1.set_title(r"$\left(\dfrac{x^2+1}{x^2-1}\right)^{x}$", fontsize=9.5)
x = np.linspace(0, 8, 1000)
a2.plot(x, np.exp(-x) * np.sin(2 * x), color=NARANJA, lw=1.8)
a2.plot(x, np.exp(-x), color=GRIS, lw=0.9, ls="--")
a2.plot(x, -np.exp(-x), color=GRIS, lw=0.9, ls="--")
a2.text(1.1, 0.42, r"$\pm e^{-x}$", color=GRIS)
ejes(a2, (0, 8), (-0.6, 0.7))
a2.set_title(r"$e^{-x}\,\mathrm{sen}(2x)$", fontsize=9.5)
fig.tight_layout()
guardar(fig, "fig_lim_t1")


# =============================================================================
# Herramientas para los temas 2 a 8
# =============================================================================
H = 1e-6
ROJO = "#c0392b"
VIOLETA = "#8e44ad"


def d1(f, x, h=H):
    """Derivada numérica centrada."""
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h**2


def misma_derivada(f, df, puntos, rtol=1e-4, atol=1e-6):
    """La derivada escrita en el documento coincide con la numérica."""
    for x0 in puntos:
        assert np.isclose(d1(f, x0), df(x0), rtol=rtol, atol=atol), (x0, d1(f, x0), df(x0))


def pendiente_implicita(F, x0, y0, h=H):
    """y' = -F_x / F_y en un punto de la curva F(x, y) = 0."""
    assert abs(F(x0, y0)) < 1e-9, f"({x0}; {y0}) no está en la curva"
    Fx = (F(x0 + h, y0) - F(x0 - h, y0)) / (2 * h)
    Fy = (F(x0, y0 + h) - F(x0, y0 - h)) / (2 * h)
    return -Fx / Fy


def optimo(f, a, b, n=400001, maximo=True):
    x = np.linspace(a, b, n)
    y = f(x)
    i = np.nanargmax(y) if maximo else np.nanargmin(y)
    return x[i], y[i]


def curva(ax, f, a, b, cortes=(), n=3000, tope=None, **kw):
    """Dibuja f en [a; b] cortando en los puntos de `cortes` (asíntotas, saltos)."""
    bordes = [a, *sorted(c for c in cortes if a < c < b), b]
    for i, (p, q) in enumerate(zip(bordes[:-1], bordes[1:])):
        eps = 1e-6 * (b - a)
        x = np.linspace(p + eps, q - eps, n)
        with np.errstate(all="ignore"):
            y = f(x)
        if tope is not None:
            y = np.where(np.abs(y) > tope, np.nan, y)
        ax.plot(x, y, **(kw if i == 0 else {k: v for k, v in kw.items() if k != "label"}))


def recta(ax, m, x0, y0, a, b, **kw):
    x = np.array([a, b])
    ax.plot(x, y0 + m * (x - x0), **kw)


def punto(ax, x, y, color=VERDE, texto=None, dx=0.0, dy=0.0, ms=6, **kw):
    ax.plot(x, y, "o", color=color, ms=ms, zorder=6)
    if texto:
        ax.annotate(texto, (x, y), xytext=(x + dx, y + dy), color=color, fontsize=9, **kw)


def implicita(ax, F, xlim, ylim, color=AZUL, n=600):
    X, Y = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    with np.errstate(all="ignore"):
        Z = F(X, Y)
    ax.contour(X, Y, Z, [0], colors=[color], linewidths=1.8)


def leyenda(ax, items, loc="best", fs=8.5):
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=c, lw=1.8, ls=ls) for c, ls, _ in items]
    ax.legend(h, [t for *_, t in items], loc=loc, fontsize=fs, frameon=True)


def vertical(ax, x, ylim, texto=None, dy=0.0):
    ax.axvline(x, color=GRIS, ls="--", lw=1)
    if texto:
        ax.text(x + 0.05 * (ax.get_xlim()[1] - ax.get_xlim()[0]) * 0.3, ylim + dy, texto, color=GRIS, fontsize=9)


# =============================================================================
# Tema 2 — Asíntotas
# =============================================================================
def asi_r(x):
    return (3 * x**2 - 10) / (9 * x - 54)


assert np.isclose(asi_r(1e7) / 1e7, 1 / 3) and abs(asi_r(1e7) - 1e7 / 3 - 2) < 1e-4
assert abs(asi_r(-1e7) + 1e7 / 3 - 2) < 1e-4


def asi_e1(x):
    return 2 * x**2 / np.sqrt(x**2 - 1)


assert np.isclose(asi_e1(1e7) / 1e7, 2) and np.isclose(asi_e1(-1e7) / -1e7, -2)
assert abs(asi_e1(1e6) - 2e6) < 1e-4 and abs(asi_e1(-1e6) - 2e6) < 1e-4
assert asi_e1(1 + 1e-9) > 1e4 and asi_e1(-1 - 1e-9) > 1e4


def asi_e2(x):
    return np.sqrt(1 + x**2) - x


assert abs(asi_e2(1e6)) < 1e-5 and abs(asi_e2(-1e6) - (-2 * -1e6)) < 1e-5


def asi_e5(x):
    return (3 - np.sqrt(x + 5)) / (x - 4)


cerca(asi_e5, 4, -1 / 6, h=1e-4, tol=1e-5)
assert abs(asi_e5(1e10)) < 1e-4 and np.isclose(asi_e5(-5), -1 / 3)


def asi_t(x, a, s):
    return x**2 / (a * x + s)


for a, s, xc, m, n in ((-4, 1, 0.5, -1 / 4, -1 / 16), (8, -1, 0.25, 1 / 8, 1 / 64)):
    assert abs(d1(lambda x: asi_t(x, a, s), xc)) < 1e-6          # punto crítico
    assert np.isclose(-2 * s / a, xc)                             # el no nulo
    assert abs(asi_t(1e7, a, s) - m * 1e7 - n) < 1e-5             # oblicua
    assert np.isclose(-s / a, 0.25 if a == -4 else 0.125)         # vertical

# =============================================================================
# Tema 3 — Bolzano
# =============================================================================
def bol_r(x):
    return 3 * x**2 + np.log(x)


assert bol_r(np.exp(-2)) < 0 < bol_r(1) and 3 * np.exp(-4) < 3 / 16


def bol_e2(x):
    return x**5 + x**3 + x - 8


assert bol_e2(1) == -5 and bol_e2(2) == 34
assert all(5 * x**4 + 3 * x**2 + 1 > 0 for x in np.linspace(-3, 3, 101))


def bol_e6(x):
    return 2 * x - 1 - np.cos(x)


assert np.isclose(bol_e6(0), -2) and np.isclose(bol_e6(np.pi / 2), np.pi - 1)


def bol_e7(x):
    return np.sin(x / 3 + np.pi / 2) - np.log(x / 2) - 1


assert bol_e7(2) < 0 < bol_e7(2 / np.e) and 2 / (3 * np.e) < np.pi / 2


def bol_t1(x):
    return 2**x - np.log(x) - 5


def bol_t2(x):
    return np.log(x) + 4 - 3**x


assert bol_t1(1) == -3 and bol_t1(3) > 0 and np.log(3) < 2
assert bol_t2(1) == 1 and bol_t2(2) < 0 and np.log(2) < 1

# =============================================================================
# Tema 4 — Continuidad y derivabilidad en un punto
# =============================================================================
def cont_r(x):
    return np.where(x < 0, np.log(1 + x**2) / x**2, np.sin(x) / x)


for h in (1e-3, -1e-3):
    assert abs(cont_r(np.array(h)) - 1) < 1e-5            # f(0) = 1
    assert abs((cont_r(np.array(h)) - 1) / h) < 1e-3      # f'(0) = 0


def cont_e2(x, a=-1, b=2):
    return np.where(x > 0, np.sin(2 * x) / (np.exp(x) - 1), x**2 + a * x + b)


assert abs(cont_e2(np.array(1e-7)) - 2) < 1e-5
assert abs((cont_e2(np.array(1e-5)) - 2) / 1e-5 - (-1)) < 1e-3


def cont_e4(x):
    return (np.log(1 + x) - np.log(1 - x)) / x


cerca(cont_e4, 0, 2)
assert abs((cont_e4(1e-4) - 2) / 1e-4) < 1e-3


def cont_e6(x, a=1 / 3, b=2):
    return np.where(x < 0, 2 + np.tan(x**2 + x) ** 2 / (a * x), 3 * x + b)


assert abs(cont_e6(np.array(-1e-7)) - 2) < 1e-5
assert abs((cont_e6(np.array(-1e-5)) - 2) / -1e-5 - 3) < 1e-3


def cont_e7(x, a=-9 / 4, b=3 / 2):
    return np.where(x <= 0, x**2 + a * x + b, np.log(3 * x + 1) / (2 * x))


assert abs(cont_e7(np.array(1e-7)) - 1.5) < 1e-5
assert abs((cont_e7(np.array(1e-5)) - 1.5) / 1e-5 - (-9 / 4)) < 1e-3


def cont_e8a(x):
    return np.where(x < 0, (np.sqrt(1 - 2 * x) - np.sqrt(1 - x)) / np.sin(x),
                    np.log((1 + 2 * x) ** (1 / x)))


assert abs(cont_e8a(np.array(-1e-6)) + 0.5) < 1e-4 and abs(cont_e8a(np.array(1e-6)) - 2) < 1e-4


def cont_e8(x, a=1 / 6, b=35 / 6):
    return np.where(x <= 1, a * x + b, (x - 1) / (np.sqrt(x + 8) - 3))


assert np.isclose(1 / 6 + 35 / 6, 6) and abs(cont_e8(np.array(1 + 1e-6)) - 6) < 1e-5
assert abs((cont_e8(np.array(1 + 1e-5)) - 6) / 1e-5 - 1 / 6) < 1e-4

# =============================================================================
# Tema 5 — Recta tangente
# =============================================================================
def tan_r(x):
    return x**3 - x


for a, (m, n) in ((0, (-1, 0)), (-3, (26, 54))):
    assert np.isclose(d1(tan_r, a), m) and np.isclose(tan_r(a), m * a + n)
    assert np.isclose(m * -2 + n, 2)  # pasa por (-2; 2)


def F_e1(x, y):
    return x**3 * y + x * y**3 - x * y - 8


assert np.isclose(pendiente_implicita(F_e1, 1, 2), -1)


def F_e2(x, y):
    return x**2 * y + np.cos(x) * np.log(y) - 3 * np.exp(x * y) + 3


assert np.isclose(pendiente_implicita(F_e2, 0, 1), 3)


def F_e4(x, y):
    return x**5 + y**5 + 2 * x * y


assert np.isclose(pendiente_implicita(F_e4, -1, -1), -1)
assert (-2) ** 3 - 3 * -2 + 2 == 0 and np.polyval([1, 0, -3, 2], 1) == 0
par_e4 = np.array([-1, 0, 4])  # a, b, c
assert np.polyval(par_e4, 1) == 3 and np.polyval(par_e4, 2) == 0 and 2 * -1 * 2 + 0 == -4


def tan_e5a(x):
    return (x + 1) ** np.sin(x) - 4 * x**2 + x + 1


def tan_e5(x):
    return 2.5 * x + 2 / (3 - x)


assert np.isclose(tan_e5a(0), 2) and np.isclose(d1(tan_e5a, 0), 1)
assert np.isclose(d1(tan_e5, 1), 3) and np.isclose(d1(tan_e5, 5), 3) and np.isclose(tan_e5(5), 11.5)


def tan_e6(x):
    return 4 * x - x**2


for a, m, n in ((1, 2, 1), (3, -2, 9)):
    assert np.isclose(d1(tan_e6, a), m) and np.isclose(tan_e6(a), m * a + n) and m * 2 + n == 5


def F_e7(x, y):
    return x**2 + y**2 - 25


assert np.isclose(pendiente_implicita(F_e7, -3, 4), 3 / 4)
assert np.isclose(pendiente_implicita(F_e7, -3, -4), -3 / 4)
assert np.isclose(4 + 0.75 * (-25 / 3 + 3), 0)  # (−25/3; 0) está en la primera tangente


def F_e8(x, y):
    return x**3 - 3 * x * y**2 + y**3 - 1


m_e8 = pendiente_implicita(F_e8, 2, -1)
assert np.isclose(m_e8, -3 / 5) and np.isclose(-1 + (-1 / m_e8) * (5 - 2), 4)


def tan_e8f(x):
    return 2 * x**3 + x**2 + 3 * x


def tan_e8g(x):
    return -2 * x**2 + 3 * x + 1


assert tan_e8f(-1) == tan_e8g(-1) == -4
assert np.isclose(d1(tan_e8f, -1), 7) and np.isclose(d1(tan_e8g, -1), 7)
assert tan_e8f(0) != tan_e8g(0)


def tan_t1(x):
    return x**3 - x + 3 * x ** (2 * x - 2)


def tan_t2(x):
    return 2 * x ** (3 * x - 3) - x**2 + 4 * x


def F_t(x, y):
    return x**2 - np.log(x * y) + y**2 / 4 - 5 / 4


assert np.isclose(tan_t1(1), 3) and np.isclose(d1(tan_t1, 1), 2)
assert np.isclose(tan_t2(1), 5) and np.isclose(d1(tan_t2, 1), 2)
assert np.isclose(pendiente_implicita(F_t, 1, 1), 2)

# =============================================================================
# Tema 6 — Rolle y Lagrange
# =============================================================================
def rol_e1(x):
    return np.where(x <= 0, 3 * x**2, np.log(3 * x**2 + 1) / (2 * x))


assert abs(rol_e1(np.array(1e-7))) < 1e-6                              # continua
assert abs(rol_e1(np.array(1e-5)) / 1e-5 - 1.5) < 1e-4                 # f'_+(0) = 3/2
assert abs(rol_e1(np.array(-1e-5)) / -1e-5) < 1e-4                     # f'_-(0) = 0
assert abs(-2) == abs(2)                                               # E5: |−2| = |2|

# =============================================================================
# Tema 7 — Estudio de funciones (derivadas del documento contra las numéricas)
# =============================================================================
def est_r(x):
    return np.log(x**2 + 4 * x - 5)


misma_derivada(est_r, lambda x: (2 * x + 4) / (x**2 + 4 * x - 5), (-8, -6, 2, 5))
misma_derivada(lambda x: (2 * x + 4) / (x**2 + 4 * x - 5),
               lambda x: -2 * (x**2 + 4 * x + 13) / (x**2 + 4 * x - 5) ** 2, (-8, -6, 2, 5))


def est_e1(x):
    return np.exp(x) / x


misma_derivada(est_e1, lambda x: np.exp(x) * (x - 1) / x**2, (-2, 0.5, 3))
misma_derivada(lambda x: np.exp(x) * (x - 1) / x**2,
               lambda x: np.exp(x) * (x**2 - 2 * x + 2) / x**3, (-2, 0.5, 3))


def est_e2(x):
    return 3 * x * np.cbrt(x**2) - 5 * x


misma_derivada(est_e2, lambda x: 5 * (np.cbrt(x) ** 2 - 1), (-2, -0.5, 0.5, 2))
assert np.isclose(est_e2(-1), 2) and np.isclose(est_e2(1), -2)


def est_e4(x):
    return np.log(x) / x


misma_derivada(est_e4, lambda x: (1 - np.log(x)) / x**2, (0.5, 2, 5))
misma_derivada(lambda x: (1 - np.log(x)) / x**2, lambda x: (2 * np.log(x) - 3) / x**3, (0.5, 2, 5))


def est_e5(x):
    return np.log(x) / np.sqrt(x)


misma_derivada(est_e5, lambda x: (2 - np.log(x)) / (2 * x**1.5), (0.5, 3, 20))
misma_derivada(lambda x: (2 - np.log(x)) / (2 * x**1.5),
               lambda x: (3 * np.log(x) - 8) / (4 * x**2.5), (0.5, 3, 20))
assert np.isclose(np.cbrt(np.exp(8)), np.exp(8 / 3))


def est_e6(x):
    return x**2 + np.sin(2 * x)


for xi in (np.pi / 12, 5 * np.pi / 12):
    assert abs(2 - 4 * np.sin(2 * xi)) < 1e-12 and abs(d2(est_e6, xi)) < 1e-4
assert d2(est_e6, np.pi / 2) > 1  # la errata de la cátedra: en π/2, f'' = 2 ≠ 0


def est_e7(x):
    return x * (np.cbrt(x) - 2)


assert abs(d1(est_e7, 27 / 8)) < 1e-8 and np.isclose(est_e7(27 / 8), -27 / 16)
assert all(d2(est_e7, x) > 0 for x in (-3, -0.5, 0.5, 3))


def est_t(x, n):
    return x**n * np.log(x)


for n, xc, xi in ((4, np.exp(-1 / 4), np.exp(-7 / 12)), (3, np.exp(-1 / 3), np.exp(-5 / 6))):
    assert abs(d1(lambda x: est_t(x, n), xc)) < 1e-8
    assert abs(d2(lambda x: est_t(x, n), xi)) < 1e-5

# =============================================================================
# Tema 8 — Optimización (óptimo buscado en una grilla fina)
# =============================================================================
def opt_r(y):
    return 2 * y**2 - 12 * y + 52


yr, Dr = optimo(opt_r, -5, 10, maximo=False)
assert np.isclose(yr, 3, atol=1e-4) and np.isclose(Dr, 34)
assert np.isclose(opt_r(3), 16 + 9 + 9)                   # 16 + y² + (y − 6)²


def opt_e1(x):
    return x**4 - 3 * x**2 + 4


x1, D1 = optimo(opt_e1, 0, 3, maximo=False)
assert np.isclose(x1, np.sqrt(1.5), atol=1e-4) and np.isclose(D1, 7 / 4)
assert np.isclose(opt_e1(1.3), 1.3**2 + (4 - 1.3**2 - 2) ** 2)


def opt_e2(x):
    return x * 5 * np.exp(-x) / 2


x2, A2 = optimo(opt_e2, 0, 6)
assert np.isclose(x2, 1, atol=1e-4) and np.isclose(A2, 5 / (2 * np.e))


def opt_e3(x):
    return (15 - x) * np.sqrt(30 * x - 225)


x3, _ = optimo(opt_e3, 7.5, 15)
assert np.isclose(x3, 10, atol=1e-4) and 30 - 2 * 10 == 10


def opt_e4(x):
    return 300 * x - x**3 / 4


x4, V4 = optimo(opt_e4, 0.01, np.sqrt(1200))
assert np.isclose(x4, 20, atol=1e-3) and np.isclose(V4, 4000) and (1200 - 400) / 80 == 10


def opt_e5(x):
    return x * (3 - 0.75 * x)


x5, A5 = optimo(opt_e5, 0, 4)
assert np.isclose(x5, 2, atol=1e-4) and np.isclose(A5, 3)


def opt_e6(r):
    return 2 * np.pi * r**2 + 1000 / r


r6, _ = optimo(opt_e6, 1, 10, maximo=False)
R6 = np.cbrt(250 / np.pi)
assert np.isclose(r6, R6, atol=1e-4) and np.isclose(500 / (np.pi * R6**2), 2 * R6)
assert np.isclose(R6, 4.30, atol=0.005)


def opt_e7(x):
    return 1.5 * (x - 5) / x**2


x7, A7 = optimo(opt_e7, 5, 40)
assert np.isclose(x7, 10, atol=1e-3) and np.isclose(A7, 3 / 40)


def opt_e8(x):
    return 4 * x * np.sqrt(16 - x**2)


x8, _ = optimo(opt_e8, 0, 4)
assert np.isclose(x8, 2 * np.sqrt(2), atol=1e-4) and np.isclose(2 * x8, np.sqrt(32), atol=1e-3)


def opt_t(h, S):
    return S / 2 * h - 2 * h**3


for S, hh, w in ((108, 3, 6), (48, 2, 4)):
    h_, V_ = optimo(lambda h: opt_t(h, S), 0, np.sqrt(S / 4))
    assert np.isclose(h_, hh, atol=1e-4) and np.isclose((S / 4 - hh**2) / hh, w)
    assert np.isclose(2 * hh * w + 4 * hh**2 + 2 * w * hh, S)  # base + 4 laterales
assert np.isclose(opt_t(3, 108), 108)


# =============================================================================
# Dibujos de los temas 2 a 8
# =============================================================================
def fig1(w=5.4, h=3.2):
    return plt.subplots(figsize=(w, h))


def fig2(w=6.6, h=3.0):
    return plt.subplots(1, 2, figsize=(w, h))


def asintota_obl(ax, m, n, a, b, texto, pos, **kw):
    recta(ax, m, 0, n, a, b, color=GRIS, ls="--", lw=1)
    ax.text(*pos, texto, color=GRIS, fontsize=9, **kw)


# --- Tema 2 ------------------------------------------------------------------
fig, ax = fig1()
curva(ax, asi_r, -10, 20, cortes=(6,), tope=40, color=AZUL, lw=1.8,
      label=r"$f(x)=\dfrac{3x^2-10}{9x-54}$")
asintota_obl(ax, 1 / 3, 2, -10, 20, r"$y=\frac{x}{3}+2$", (14, 4.0))
ax.axvline(6, color=GRIS, ls=":", lw=1)
ax.text(6.3, -12, r"$x=6$", color=GRIS)
ejes(ax, (-10, 20), (-15, 20))
ax.legend(loc="upper left", fontsize=8.5)
guardar(fig, "fig_asi_r")

fig, ax = fig1()
curva(ax, asi_e1, -6, -1, tope=30, color=AZUL, lw=1.8)
curva(ax, asi_e1, 1, 6, tope=30, color=AZUL, lw=1.8, label=r"$f(x)=\dfrac{2x^2}{\sqrt{x^2-1}}$")
asintota_obl(ax, 2, 0, 0, 6, r"$y=2x$", (4.4, 7.0))
asintota_obl(ax, -2, 0, -6, 0, r"$y=-2x$", (-5.6, 7.0))
for xv in (-1, 1):
    ax.axvline(xv, color=GRIS, ls=":", lw=1)
ejes(ax, (-6, 6), (-1, 16))
ax.legend(loc="upper center", fontsize=8.5)
guardar(fig, "fig_asi_e1")

fig, ax = fig1()
curva(ax, asi_e2, -5, 8, color=AZUL, lw=1.8, label=r"$f(x)=\sqrt{1+x^2}-x$")
asintota_obl(ax, -2, 0, -5, 0.2, r"$y=-2x$", (-4.6, 6.0))
ax.text(5, 0.35, r"$y=0$", color=GRIS)
ejes(ax, (-5, 8), (-1, 10.5))
ax.legend(loc="upper right", fontsize=8.5)
guardar(fig, "fig_asi_e2")

fig, ax = fig1()
curva(ax, asi_e5, -5, 40, cortes=(4,), color=AZUL, lw=1.8,
      label=r"$f(x)=\dfrac{3-\sqrt{x+5}}{x-4}$")
punto(ax, -5, -1 / 3, color=AZUL, texto=r"$(-5;\,-\frac{1}{3})$", dx=1.2, dy=-0.04)
hueco(ax, 4, -1 / 6, ROJO)
ax.annotate(r"evitable: $(4;\,-\frac{1}{6})$", (4, -1 / 6), xytext=(9, -0.32), color=ROJO,
            fontsize=9, arrowprops=dict(arrowstyle="-", color=ROJO, lw=0.8))
ax.text(30, 0.02, r"$y=0$", color=GRIS)
ejes(ax, (-6, 40), (-0.4, 0.15))
ax.legend(loc="upper right", fontsize=8.5)
guardar(fig, "fig_asi_e5")

fig, (a1, a2) = fig2()
for ax, a, s, m, n, xv, xc, tit in (
        (a1, -4, 1, -1 / 4, -1 / 16, 0.25, 0.5, r"T1: $\dfrac{x^2}{1-4x}$"),
        (a2, 8, -1, 1 / 8, 1 / 64, 0.125, 0.25, r"T2: $\dfrac{x^2}{8x-1}$")):
    curva(ax, lambda x: asi_t(x, a, s), -2, 2, cortes=(xv,), tope=8, color=AZUL, lw=1.8)
    recta(ax, m, 0, n, -2, 2, color=GRIS, ls="--", lw=1)
    ax.axvline(xv, color=GRIS, ls=":", lw=1)
    punto(ax, xc, asi_t(xc, a, s), color=VERDE)
    ejes(ax, (-2, 2), (-2, 2))
    ax.set_title(tit, fontsize=9.5)
a1.text(0.62, 1.4, "crítico\n" r"$x=\frac{1}{2}$", color=VERDE, fontsize=8.5)
a2.text(0.45, -1.2, "crítico " r"$x=\frac{1}{4}$", color=VERDE, fontsize=8.5)
fig.tight_layout()
guardar(fig, "fig_asi_t1")


# --- Tema 3 ------------------------------------------------------------------
def fig_bolzano(f, a, b, xlim, ylim, etiqueta, nombre, puntos, ax=None):
    nuevo = ax is None
    if nuevo:
        fig, ax = fig1(5.2, 3.0)
    curva(ax, f, *xlim, color=AZUL, lw=1.8, label=etiqueta)
    ax.axvspan(a, b, color=VERDE, alpha=0.12, lw=0)
    for x0, txt, dx, dy in puntos:
        punto(ax, x0, f(x0), color=ROJO if f(x0) < 0 else VERDE, texto=txt, dx=dx, dy=dy)
    ejes(ax, xlim, ylim)
    ax.legend(loc="upper left", fontsize=8.5)
    if nuevo:
        guardar(fig, nombre)


fig_bolzano(bol_r, np.exp(-2), 1, (0.01, 1.3), (-3.5, 5.5), r"$f(x)=3x^2+\ln x$", "fig_bol_r",
            [(np.exp(-2), r"$f(e^{-2})<0$", 0.05, -0.6), (1, r"$f(1)=3$", -0.35, 0.6)])
fig_bolzano(bol_e2, 1, 2, (0, 2.1), (-10, 36), r"$f(x)=x^5+x^3+x-8$", "fig_bol_e2",
            [(1, r"$f(1)=-5$", -0.45, 8), (2, r"$f(2)=34$", -0.55, -2)])
fig_bolzano(bol_e6, 0, np.pi / 2, (-0.5, 2.2), (-2.6, 3.2), r"$f(x)=2x-1-\cos x$", "fig_bol_e6",
            [(0, r"$f(0)=-2$", 0.1, -0.3), (np.pi / 2, r"$f(\frac{\pi}{2})=\pi-1$", -0.9, 0.5)])
fig_bolzano(bol_e7, 2 / np.e, 2, (0.1, 4), (-1.5, 2.2),
            r"$f(x)=\mathrm{sen}\left(\frac{x}{3}+\frac{\pi}{2}\right)-\ln\frac{x}{2}-1$", "fig_bol_e7",
            [(2 / np.e, r"$f(\frac{2}{e})>0$", 0.1, 0.25), (2, r"$f(2)<0$", -0.7, -0.6)])
fig, (a1, a2) = fig2()
fig_bolzano(bol_t1, 1, 3, (0.2, 3.4), (-4.5, 6), r"T1: $2^x-\ln x-5$", None,
            [(1, r"$-3$", 0.1, -0.9), (3, r"$3-\ln 3$", -1.2, 0.6)], ax=a1)
fig_bolzano(bol_t2, 1, 2, (0.05, 2.3), (-6, 3), r"T2: $\ln x+4-3^x$", None,
            [(1, r"$1$", 0.05, 0.4), (2, r"$\ln 2-5$", -0.75, -0.5)], ax=a2)
fig.tight_layout()
guardar(fig, "fig_bol_t1")


# --- Tema 4 ------------------------------------------------------------------
def fig_tramos(f, xlim, ylim, nombre, p, titulo, extra=None, ax=None, cortes=(0,)):
    nuevo = ax is None
    if nuevo:
        fig, ax = fig1(5.0, 3.0)
    curva(ax, f, *xlim, cortes=cortes, color=AZUL, lw=1.8)
    if p is not None:
        punto(ax, *p, color=VERDE)
    if extra:
        extra(ax)
    ejes(ax, xlim, ylim)
    ax.set_title(titulo, fontsize=9.5)
    if nuevo:
        guardar(fig, nombre)


fig_tramos(cont_r, (-6, 8), (-0.4, 1.3), "fig_cont_r", (0, 1),
           r"$f(0)=1$, $f'(0)=0$: tangente horizontal $y=1$",
           extra=lambda ax: recta(ax, 0, 0, 1, -2, 2, color=VERDE, ls="--", lw=1))
fig_tramos(lambda x: cont_e2(x), (-3, 3), (-1, 5.5), "fig_cont_e2", (0, 2),
           r"$a=-1$, $b=2$: misma tangente $y=2-x$ a los dos lados",
           extra=lambda ax: recta(ax, -1, 0, 2, -1.2, 1.2, color=VERDE, ls="--", lw=1))
fig_tramos(cont_e4, (-0.99, 0.99), (1.5, 5), "fig_cont_e4", None,
           r"$\dfrac{\ln(1+x)-\ln(1-x)}{x}$: se completa con $f(0)=2$",
           extra=lambda ax: (hueco(ax, 0, 2, VERDE),
                             recta(ax, 0, 0, 2, -0.5, 0.5, color=VERDE, ls="--", lw=1)))
fig_tramos(lambda x: cont_e6(x), (-1.0, 1), (-0.5, 5.5), "fig_cont_e6", (0, 2),
           r"$a=\frac{1}{3}$, $b=2$: pendiente 3 a los dos lados")
fig_tramos(lambda x: cont_e7(x), (-1, 3), (0, 4.5), "fig_cont_e7", (0, 1.5),
           r"$a=-\frac{9}{4}$, $b=\frac{3}{2}$: tangente $y=\frac{3}{2}-\frac{9}{4}x$",
           extra=lambda ax: recta(ax, -9 / 4, 0, 1.5, -0.4, 0.6, color=VERDE, ls="--", lw=1))
fig, (a1, a2) = fig2()
fig_tramos(cont_e8a, (-2, 2), (-1.2, 2.6), None, None, r"1a: salto finito en $0$", ax=a1,
           extra=lambda ax: (hueco(ax, 0, -0.5, ROJO), hueco(ax, 0, 2, ROJO)))
fig_tramos(lambda x: cont_e8(x), (-2, 6), (3.5, 7.5), None, (1, 6),
           r"5: $a=\frac{1}{6}$, $b=\frac{35}{6}$", ax=a2, cortes=(1,))
fig.tight_layout()
guardar(fig, "fig_cont_e8")


# --- Tema 5 ------------------------------------------------------------------
fig, ax = fig1()
curva(ax, tan_r, -3.6, 2.2, color=AZUL, lw=1.8, label=r"$f(x)=x^3-x$")
recta(ax, -1, 0, 0, -3.6, 2.2, color=NARANJA, lw=1.3, label=r"$y=-x$")
recta(ax, 26, 0, 54, -3.6, -1.3, color=VERDE, lw=1.3, label=r"$y=26x+54$")
punto(ax, -2, 2, color=ROJO, texto=r"$(-2;\,2)$", dx=0.15, dy=1.5)
punto(ax, 0, 0, color=NARANJA)
punto(ax, -3, -24, color=VERDE, texto=r"$(-3;\,-24)$", dx=0.2, dy=-1)
ejes(ax, (-3.6, 2.2), (-30, 8))
ax.legend(loc="lower right", fontsize=8.5)
guardar(fig, "fig_tan_r")

fig, ax = fig1(5.0, 3.4)
implicita(ax, F_e1, (-4, 4), (-4, 4))
recta(ax, -1, 1, 2, -1, 4, color=NARANJA, lw=1.3)
recta(ax, 2, 0, 1, -2, 1.4, color=GRIS, ls="--", lw=1)
punto(ax, 1, 2, texto=r"$(1;\,2)$, $y'=-1$", dx=0.2, dy=0.35)
ax.text(-1.9, -2.7, r"$y=1+2x$", color=GRIS)
ejes(ax, (-4, 4), (-4, 4))
leyenda(ax, [(AZUL, "-", r"$x^3y+xy^3-xy=8$"), (NARANJA, "-", "tangente")], loc="lower right")
guardar(fig, "fig_tan_e1")

fig, ax = fig1(5.0, 3.2)
implicita(ax, F_e2, (-1.5, 1.5), (0.05, 3))
recta(ax, 3, 0, 1, -0.4, 0.55, color=NARANJA, lw=1.3)
punto(ax, 0, 1, texto=r"$(0;\,1)$, $y'=3$", dx=0.15, dy=-0.25)
ejes(ax, (-1.5, 1.5), (0, 3))
leyenda(ax, [(AZUL, "-", r"$x^2y+\cos x\,\ln y-3e^{xy}+3=0$"), (NARANJA, "-", "tangente")],
        loc="upper left", fs=8)
guardar(fig, "fig_tan_e2")

fig, (a1, a2) = fig2(6.8, 3.1)
implicita(a1, F_e4, (-3, 3), (-3, 3))
recta(a1, -1, -1, -1, -3, 3, color=NARANJA, lw=1.3)
recta(a1, -1, 0, 3, -1, 3, color=GRIS, ls="--", lw=1)
punto(a1, -1, -1, texto=r"$(-1;\,-1)$", dx=0.25, dy=-0.9)
a1.text(1.2, 2.2, r"$x+y=3$", color=GRIS, fontsize=9)
ejes(a1, (-3, 3), (-3, 3))
a1.set_title("1a: tangente paralela a $x+y=3$", fontsize=9.5)
curva(a2, lambda x: x**3, -2.5, 1.8, color=AZUL, lw=1.8)
recta(a2, 3, 1, 1, -2.5, 1.8, color=NARANJA, lw=1.3)
curva(a2, lambda x: np.polyval(par_e4, x), -2.5, 3, color=VERDE, lw=1.5)
punto(a2, 1, 1, color=NARANJA)
punto(a2, -2, -8, color=ROJO, texto=r"$(-2;\,-8)$", dx=0.2, dy=-0.4)
a2.text(-1.1, 4.3, r"3: $y=-x^2+4$", color="#1b7a43", fontsize=9)
ejes(a2, (-2.5, 3), (-10, 6))
a2.set_title(r"1b: $y=x^3$ y su tangente en $x=1$", fontsize=9.5)
fig.tight_layout()
guardar(fig, "fig_tan_e4")

fig, (a1, a2) = fig2()
curva(a1, tan_e5a, -0.9, 1.5, color=AZUL, lw=1.8)
recta(a1, 1, 0, 2, -0.9, 1.5, color=NARANJA, lw=1.3)
punto(a1, 0, 2, texto=r"$(0;\,2)$, pendiente 1", dx=0.1, dy=1.0)
ejes(a1, (-0.9, 1.5), (-4, 4))
a1.set_title(r"1b: $(x+1)^{\mathrm{sen}\,x}-4x^2+x+1$", fontsize=9.5)
curva(a2, tan_e5, -2, 8, cortes=(3,), tope=40, color=AZUL, lw=1.8)
recta(a2, 3, 1, tan_e5(1), -2, 4, color=GRIS, ls="--", lw=1)
recta(a2, 3, 5, 11.5, 2.5, 8, color=NARANJA, lw=1.3)
punto(a2, 1, tan_e5(1), color=GRIS)
punto(a2, 5, 11.5, texto=r"$(5;\,\frac{23}{2})$", dx=0.3, dy=-3)
a2.axvline(3, color=GRIS, ls=":", lw=1)
ejes(a2, (-2, 8), (-10, 25))
a2.set_title(r"5: tangentes paralelas, pendiente 3", fontsize=9.5)
fig.tight_layout()
guardar(fig, "fig_tan_e5")

fig, ax = fig1()
curva(ax, tan_e6, -0.5, 4.5, color=AZUL, lw=1.8, label=r"$f(x)=4x-x^2$")
recta(ax, 2, 0, 1, -0.5, 2.8, color=NARANJA, lw=1.3, label=r"$y=2x+1$")
recta(ax, -2, 0, 9, 1.2, 4.5, color=VERDE, lw=1.3, label=r"$y=-2x+9$")
punto(ax, 2, 5, color=ROJO, texto=r"$(2;\,5)$", dx=0.15, dy=0.3)
punto(ax, 1, 3, color=NARANJA)
punto(ax, 3, 3, color=VERDE)
ejes(ax, (-0.5, 4.5), (-1, 6.5))
ax.legend(loc="lower center", fontsize=8.5)
guardar(fig, "fig_tan_e6")

fig, ax = fig1(5.4, 3.4)
implicita(ax, F_e7, (-10, 6), (-6, 6))
recta(ax, 0.75, -3, 4, -10, -1, color=NARANJA, lw=1.3)
recta(ax, -0.75, -3, -4, -10, -1, color=NARANJA, lw=1.3)
punto(ax, -3, 4, color=NARANJA)
punto(ax, -3, -4, color=NARANJA)
punto(ax, -25 / 3, 0, texto=r"$(-\frac{25}{3};\,0)$", dx=-1.6, dy=-2.6)
ejes(ax, (-10, 6), (-6, 6))
ax.set_aspect("equal")
leyenda(ax, [(AZUL, "-", r"$x^2+y^2=25$"), (NARANJA, "-", r"tangentes en $x_0=-3$")],
        loc="lower right")
guardar(fig, "fig_tan_e7")

fig, (a1, a2) = fig2()
implicita(a1, F_e8, (-3, 6), (-3, 6))
recta(a1, 5 / 3, 2, -1, 0.5, 6, color=NARANJA, lw=1.3)
punto(a1, 2, -1, texto=r"$(2;\,-1)$", dx=0.5, dy=-0.1)
punto(a1, 5, 4, color=ROJO, texto=r"$(5;\,4)$", dx=-1.9, dy=0.3)
ejes(a1, (-3, 6), (-3, 6))
a1.set_title(r"1b: normal a $x^3-3xy^2+y^3=1$", fontsize=9.5)
curva(a2, tan_e8f, -2, 1, color=AZUL, lw=1.8, label=r"$f$")
curva(a2, tan_e8g, -2, 1, color=NARANJA, lw=1.8, label=r"$g$")
recta(a2, 7, -1, -4, -2, 0.3, color=VERDE, lw=1.3, ls="--", label=r"$y=7x+3$")
punto(a2, -1, -4, texto=r"$(-1;\,-4)$", dx=0.15, dy=-2.5)
ejes(a2, (-2, 1), (-12, 6))
a2.legend(loc="upper left", fontsize=8.5)
a2.set_title("3: tangente común", fontsize=9.5)
fig.tight_layout()
guardar(fig, "fig_tan_e8")

fig, ax = fig1()
curva(ax, tan_t1, 0.3, 1.6, color=AZUL, lw=1.8, label=r"$f(x)=x^3-x+3x^{2x-2}$")
implicita(ax, F_t, (0.3, 1.6), (0.05, 4.5), color=NARANJA)
recta(ax, 2, 1, 3, 0.3, 1.6, color=AZUL, ls="--", lw=1)
recta(ax, 2, 1, 1, 0.3, 1.6, color=NARANJA, ls="--", lw=1)
punto(ax, 1, 3, texto=r"$(1;\,3)$", dx=-0.2, dy=0.3)
punto(ax, 1, 1, texto=r"$(1;\,1)$", dx=0.05, dy=-0.5)
ejes(ax, (0.3, 1.6), (0, 4.5))
leyenda(ax, [(AZUL, "-", r"$f$ y su tangente $y=2x+1$"),
             (NARANJA, "-", r"curva implícita y $y=2x-1$")], loc="upper left", fs=8)
guardar(fig, "fig_tan_t1")

# --- Tema 6 ------------------------------------------------------------------
fig, ax = fig1(5.0, 3.0)
curva(ax, rol_e1, -2, 1, color=AZUL, lw=1.8)
recta(ax, 0, 0, 0, -0.6, 0, color=NARANJA, lw=1.3, ls="--")
recta(ax, 1.5, 0, 0, 0, 0.6, color=VERDE, lw=1.3, ls="--")
punto(ax, 0, 0, color=ROJO, texto="pendientes $0$ y $\\frac{3}{2}$", dx=0.1, dy=2)
ejes(ax, (-2.1, 1.1), (-0.5, 12.5))
ax.set_title(r"$f$ en $[-2;\,1]$: punto anguloso en $x=0$", fontsize=9.5)
guardar(fig, "fig_rol_e1")

fig, ax = fig1(4.6, 2.8)
curva(ax, np.abs, -2, 2, color=AZUL, lw=1.8, label=r"$f(x)=|x|$")
recta(ax, 0, 0, 2, -2, 2, color=GRIS, ls="--", lw=1)
punto(ax, -2, 2, color=VERDE)
punto(ax, 2, 2, color=VERDE, texto=r"$f(-2)=f(2)$", dx=-1.3, dy=0.25)
punto(ax, 0, 0, color=ROJO, texto=r"sin derivada", dx=0.15, dy=0.1)
ejes(ax, (-2.3, 2.3), (-0.3, 2.7))
ax.legend(loc="lower left", fontsize=8.5)
guardar(fig, "fig_rol_e5")


# --- Tema 7 ------------------------------------------------------------------
def fig_estudio(f, xlim, ylim, nombre, etiqueta, criticos=(), inflexiones=(), cortes=(),
                ax=None, tope=None, loc="best"):
    nuevo = ax is None
    if nuevo:
        fig, ax = fig1(5.2, 3.1)
    curva(ax, f, *xlim, cortes=cortes, tope=tope, color=AZUL, lw=1.8, label=etiqueta)
    for x0, txt, dx, dy in criticos:
        punto(ax, x0, f(x0), color=VERDE, texto=txt, dx=dx, dy=dy)
    for x0, txt, dx, dy in inflexiones:
        punto(ax, x0, f(x0), color=VIOLETA, texto=txt, dx=dx, dy=dy)
    ejes(ax, xlim, ylim)
    ax.legend(loc=loc, fontsize=8.5)
    if nuevo:
        guardar(fig, nombre)


fig_estudio(est_r, (-12, 8), (-1, 5), "fig_est_r", r"$f(x)=\ln(x^2+4x-5)$", cortes=(-5, 1),
            loc="upper center")
fig_estudio(est_e1, (-4, 3.5), (-3, 10), "fig_est_e1", r"$f(x)=\dfrac{e^x}{x}$", cortes=(0,),
            tope=50, criticos=[(1, r"mín. $(1;\,e)$", 0.3, -1.8)], loc="upper left")
fig_estudio(est_e2, (-2.6, 2.6), (-4.5, 4.5), "fig_est_e2", r"$f(x)=3x\sqrt[3]{x^2}-5x$",
            criticos=[(-1, r"máx.", -0.3, 0.6), (1, r"mín.", 0, -1.1)],
            inflexiones=[(0, r"inflexión", 0.15, 0.5)], loc="upper left")
fig_estudio(est_e4, (0.4, 14), (-1, 0.5), "fig_est_e4", r"$f(x)=\dfrac{\ln x}{x}$",
            criticos=[(np.e, r"máx. $x=e$", 0.3, 0.06)],
            inflexiones=[(np.exp(1.5), r"inflexión $e^{3/2}$", 0.4, -0.2)], loc="lower right")
fig, (a1, a2) = fig2()
fig_estudio(est_e5, (0.3, 40), (-1.5, 1), None, r"E5: $\dfrac{\ln x}{\sqrt{x}}$", ax=a1,
            criticos=[(np.e**2, r"$e^2$", 1, 0.1)], inflexiones=[(np.exp(8 / 3), r"$e^{8/3}$", 2, -0.3)],
            loc="lower right")
fig_estudio(lambda x: est_e5(x - 1), (1.3, 41), (-1.5, 1), None,
            r"E8: $\dfrac{\ln(x-1)}{\sqrt{x-1}}$", ax=a2,
            criticos=[(1 + np.e**2, r"$1+e^2$", 1, 0.1)],
            inflexiones=[(1 + np.exp(8 / 3), r"$1+e^{8/3}$", 2, -0.3)], loc="lower right")
fig.tight_layout()
guardar(fig, "fig_est_e5")
fig_estudio(est_e6, (0, np.pi), (0, 10.5), "fig_est_e6", r"$f(x)=x^2+\mathrm{sen}(2x)$",
            inflexiones=[(np.pi / 12, r"$\frac{\pi}{12}$", -0.05, 0.8),
                         (5 * np.pi / 12, r"$\frac{5\pi}{12}$", 0.0, 0.8)], loc="upper left")
fig_estudio(est_e7, (-2, 8), (-2.5, 4), "fig_est_e7", r"$f(x)=x\,(\sqrt[3]{x}-2)$",
            criticos=[(27 / 8, r"mín. $(\frac{27}{8};\,-\frac{27}{16})$", -1.2, 0.8)], loc="upper left")
fig, (a1, a2) = fig2()
fig_estudio(lambda x: est_t(x, 4), (0.01, 1.25), (-0.22, 0.35), None, r"T1: $x^4\ln x$", ax=a1,
            criticos=[(np.exp(-1 / 4), r"$e^{-1/4}$", 0.0, -0.07)],
            inflexiones=[(np.exp(-7 / 12), r"$e^{-7/12}$", -0.42, -0.07)], loc="upper left")
fig_estudio(lambda x: est_t(x, 3), (0.01, 1.25), (-0.22, 0.35), None, r"T2: $x^3\ln x$", ax=a2,
            criticos=[(np.exp(-1 / 3), r"$e^{-1/3}$", 0.0, -0.07)],
            inflexiones=[(np.exp(-5 / 6), r"$e^{-5/6}$", -0.4, -0.07)], loc="upper left")
fig.tight_layout()
guardar(fig, "fig_est_t1")


# --- Tema 8 ------------------------------------------------------------------
def fig_objetivo(ax, f, xlim, ylim, xopt, etiqueta, txt, dx, dy, var="x"):
    curva(ax, f, *xlim, color=NARANJA, lw=1.8, label=etiqueta)
    punto(ax, xopt, f(xopt), color=VERDE, texto=txt, dx=dx, dy=dy)
    ejes(ax, xlim, ylim)
    ax.set_xlabel(f"${var}$")
    ax.set_ylabel("")
    ax.legend(loc="lower center", fontsize=8.5)


fig, (a1, a2) = fig2(6.8, 3.2)
for s in (1, -1):
    a1.plot(s * np.cosh(np.linspace(-1.2, 1.2, 300)) * 4, np.sinh(np.linspace(-1.2, 1.2, 300)) * 4,
            color=AZUL, lw=1.8)
    a1.plot([0, s * 5], [6, 3], color=VERDE, lw=1.4)
    punto(a1, s * 5, 3, color=VERDE)
punto(a1, 0, 6, color=ROJO, texto=r"$P(0;\,6)$", dx=0.4, dy=0.4)
a1.text(5.3, 2.3, r"$(5;\,3)$", color=VERDE, fontsize=9)
ejes(a1, (-9, 9), (-6, 8))
a1.set_aspect("equal")
a1.set_title(r"$x^2-y^2=16$", fontsize=9.5)
fig_objetivo(a2, opt_r, (-1, 7), (20, 70), 3, r"$D(y)=2y^2-12y+52$", r"mín. $D(3)=34$", -1.2, 5,
             var="y")
fig.tight_layout()
guardar(fig, "fig_opt_r")

fig, (a1, a2) = fig2()
curva(a1, lambda x: 4 - x**2, -2.5, 2.5, color=AZUL, lw=1.8)
xs = np.sqrt(1.5)
for s in (1, -1):
    a1.plot([0, s * xs], [2, 2.5], color=VERDE, lw=1.4)
    punto(a1, s * xs, 2.5, color=VERDE)
punto(a1, 0, 2, color=ROJO, texto=r"$(0;\,2)$", dx=-1.1, dy=-0.9)
a1.text(0.95, 1.2, r"$(\sqrt{\frac{3}{2}};\,\frac{5}{2})$", color=VERDE, fontsize=9)
ejes(a1, (-2.5, 2.5), (-1, 4.6))
a1.set_aspect("equal")
a1.set_title(r"$y=4-x^2$", fontsize=9.5)
fig_objetivo(a2, opt_e1, (-2, 2), (0, 6), xs, r"$D(x)=x^4-3x^2+4$", r"mín. $\frac{7}{4}$", -0.5, -1.2)
punto(a2, -xs, opt_e1(-xs), color=VERDE)
fig.tight_layout()
guardar(fig, "fig_opt_e1")


def fig_triangulo(f, xlim, ylim, base0, xopt, etiqueta, nombre, txt, dx, dy):
    fig, ax = fig1(5.2, 3.0)
    curva(ax, f, *xlim, color=AZUL, lw=1.8, label=etiqueta)
    ax.fill([base0, xopt, xopt], [0, 0, f(xopt)], color=VERDE, alpha=0.3, lw=0)
    ax.plot([base0, xopt, xopt, base0], [0, 0, f(xopt), 0], color=VERDE, lw=1.2)
    punto(ax, xopt, f(xopt), color=VERDE, texto=txt, dx=dx, dy=dy)
    ejes(ax, xlim, ylim)
    ax.legend(loc="upper right", fontsize=8.5)
    guardar(fig, nombre)


fig_triangulo(lambda x: 5 * np.exp(-x), (0, 4), (0, 5.5), 0, 1, r"$f(x)=5e^{-x}$", "fig_opt_e2",
              r"$(1;\,\frac{5}{e})$", 0.15, 0.3)
fig, ax = fig1(5.2, 3.0)
curva(ax, lambda x: 3 / x**2, 0.5, 16, color=AZUL, lw=1.8, label=r"$f(x)=\frac{3}{x^2}$")
ax.fill([5, 10, 10], [0, 0, 0.03], color=VERDE, alpha=0.35, lw=0)
ax.plot([5, 10, 10, 5], [0, 0, 0.03, 0], color=VERDE, lw=1.2)
punto(ax, 10, 0.03, color=VERDE, texto=r"$(10;\,\frac{3}{100})$", dx=0.5, dy=0.03)
punto(ax, 5, 0, color=ROJO, texto=r"$(5;\,0)$", dx=-1.5, dy=0.02)
ejes(ax, (0, 16), (0, 0.25))
ax.legend(loc="upper right", fontsize=8.5)
ax.set_title(r"zoom: el triángulo óptimo es muy bajo ($A=\frac{3}{40}$)", fontsize=9.5)
guardar(fig, "fig_opt_e7")

fig, ax = fig1(5.0, 3.0)
fig_objetivo(ax, opt_e3, (7.5, 15), (0, 50), 10, r"$A(x)=(15-x)\sqrt{30x-225}$",
             r"máx. en $x=10$", -1.2, 3)
ax.set_xlabel("$x$ (lado igual, cm)")
guardar(fig, "fig_opt_e3")

fig, ax = fig1(5.0, 3.0)
fig_objetivo(ax, opt_e4, (0, 34.6), (0, 4600), 20, r"$V(x)=300x-\frac{x^3}{4}$",
             r"$V(20)=4000$", -4, 250)
ax.set_xlabel("$x$ (lado de la base, cm)")
guardar(fig, "fig_opt_e4")

fig, (a1, a2) = fig2()
a1.fill([0, 4, 0], [0, 0, 3], color=AZUL, alpha=0.12, lw=0)
a1.plot([0, 4, 0, 0], [0, 0, 3, 0], color=AZUL, lw=1.6)
a1.fill([0, 2, 2, 0], [0, 0, 1.5, 1.5], color=VERDE, alpha=0.35, lw=0)
a1.plot([0, 2, 2, 0, 0], [0, 0, 1.5, 1.5, 0], color=VERDE, lw=1.2)
punto(a1, 2, 1.5, color=VERDE, texto=r"$(2;\,1{,}5)$", dx=0.15, dy=0.15)
ejes(a1, (-0.3, 4.3), (-0.3, 3.3))
a1.set_aspect("equal")
fig_objetivo(a2, opt_e5, (0, 4), (0, 3.6), 2, r"$A(x)=3x-\frac{3}{4}x^2$", r"$A(2)=3$", -0.4, 0.25)
fig.tight_layout()
guardar(fig, "fig_opt_e5")

fig, ax = fig1(5.0, 3.0)
fig_objetivo(ax, opt_e6, (1.5, 10), (200, 800), R6, r"$S(r)=2\pi r^2+\frac{1000}{r}$",
             r"mín. $r=\sqrt[3]{250/\pi}\approx 4{,}30$", -2.5, 80, var="r")
guardar(fig, "fig_opt_e6")

fig, (a1, a2) = fig2()
t = np.linspace(0, 2 * np.pi, 400)
a1.plot(4 * np.cos(t), 4 * np.sin(t), color=AZUL, lw=1.6)
q = 2 * np.sqrt(2)
a1.fill([q, -q, -q, q], [q, q, -q, -q], color=VERDE, alpha=0.3, lw=0)
a1.plot([q, -q, -q, q, q], [q, q, -q, -q, q], color=VERDE, lw=1.2)
punto(a1, q, q, color=VERDE, texto=r"$(2\sqrt{2};\,2\sqrt{2})$", dx=-1.0, dy=0.8)
ejes(a1, (-5, 5), (-5, 5))
a1.set_aspect("equal")
fig_objetivo(a2, opt_e8, (0, 4), (0, 36), q, r"$A(x)=4x\sqrt{16-x^2}$", r"$A=32$", -0.9, 2)
fig.tight_layout()
guardar(fig, "fig_opt_e8")

fig, ax = fig1(5.2, 3.0)
curva(ax, lambda h: opt_t(h, 108), 0, 5.2, color=NARANJA, lw=1.8, label=r"T1: $V=54h-2h^3$")
curva(ax, lambda h: opt_t(h, 48), 0, 3.46, color=AZUL, lw=1.8, label=r"T2: $V=24h-2h^3$")
punto(ax, 3, 108, color=VERDE, texto=r"$h=3$, $V=108$", dx=-1.7, dy=8)
punto(ax, 2, 32, color=VERDE, texto=r"$h=2$, $V=32$", dx=0.2, dy=6)
ejes(ax, (0, 5.4), (0, 150))
ax.set_xlabel("$h$ (altura, m)")
ax.set_ylabel("")
ax.legend(loc="upper right", fontsize=8.5)
guardar(fig, "fig_opt_t1")
