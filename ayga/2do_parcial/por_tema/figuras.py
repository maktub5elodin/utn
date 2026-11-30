r"""Figuras del documento por tema del 2do parcial de AyGA.

Cónicas y lugares geométricos en el plano complejo (2D) y cuádricas (3D). Cada
figura comprueba con assert que lo que dibuja cumple la ecuación del documento:
si algo no cierra, no se genera.

Genera en ./figuras/ el PDF vectorial (para el documento) y el PNG (vista
previa del .md).

Uso: python3 figuras.py            (todas; o `make` desde esta carpeta)
     python3 figuras.py p3_e5      (solo las que contienen ese texto)
"""
import logging
import sys
from pathlib import Path

import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from matplotlib.ticker import MaxNLocator

logging.getLogger("fontTools").setLevel(logging.ERROR)
OUT = Path(__file__).resolve().parent / "figuras"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    # Mismo motor y fuentes que el documento (ver pipeline_pdf/base.yaml)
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
    "font.size": 9,
})

# Colores (los del 1er parcial): azul y ámbar para datos y sistemas auxiliares,
# verde (el del recuadro de respuesta) para lo que se pide, gris para lo demás.
AZUL, AMBAR, VIOLETA = "#1f4e9c", "#d98a00", "#7b3fa0"
VERDE, ROJO, GRIS = "#27ae60", "#c0392b", "#444444"
VERDE_CLARO = "#bfe8cf"

T = np.linspace(0, 2 * np.pi, 400)
R2 = np.sqrt(2)


def cerca(a, b, tol=1e-9):
    return np.allclose(a, b, atol=tol)


# ================================================================ 2D: utilidades
def plano2d(ax, lim, ticks=1):
    (x0, x1), (y0, y1) = lim
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axhline(0, color=GRIS, lw=0.8, zorder=1)
    ax.axvline(0, color=GRIS, lw=0.8, zorder=1)
    ax.grid(color="#e6e6e6", lw=0.5, zorder=0)
    ax.xaxis.set_major_locator(plt.MultipleLocator(ticks))
    ax.yaxis.set_major_locator(plt.MultipleLocator(ticks))
    ax.tick_params(labelsize=7)
    for s in ax.spines.values():
        s.set_color("#cccccc")


def punto2d(ax, P, texto="", color="black", dx=0.12, dy=0.12, ha="left", va="bottom"):
    ax.plot(*P, "o", color=color, ms=3.5, zorder=6)
    if texto:
        ax.text(P[0] + dx, P[1] + dy, texto, fontsize=8, color=color, ha=ha, va=va, zorder=7,
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


def arco(c, r, a0, a1, n=200):
    t = np.linspace(a0, a1, n)
    return np.column_stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)])


def region(ax, vertices, borde=VERDE):
    ax.add_patch(Polygon(vertices, closed=True, facecolor=VERDE_CLARO, edgecolor=borde,
                         lw=1.6, zorder=3))


def figura2d(ancho=4.2, alto=3.4, n=1):
    fig, axs = plt.subplots(1, n, figsize=(ancho, alto))
    return fig, (axs if n > 1 else [axs])


# ================================================================ 3D: utilidades
def ejes3d(ax, lim, vista=(20, -60)):
    (x0, x1), (y0, y1), (z0, z1) = lim
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_zlim(z0, z1)
    ax.set_box_aspect((x1 - x0, y1 - y0, z1 - z0))
    ax.set_xlabel("$x$", labelpad=-6); ax.set_ylabel("$y$", labelpad=-6)
    ax.set_zlabel("$z$", labelpad=-7)
    ax.tick_params(labelsize=6, pad=-2)
    for eje in (ax.xaxis, ax.yaxis, ax.zaxis):
        eje.set_major_locator(MaxNLocator(nbins=4, integer=True))
        eje.pane.set_facecolor((1, 1, 1, 0))
        eje.pane.set_edgecolor("#cccccc")
        eje._axinfo["grid"]["color"] = "#e6e6e6"
    ax.view_init(*vista)


def orientar(U, Vv, W, eje, centro):
    """(U, V) son las coordenadas transversales y W la del eje; eje = 0, 1 o 2."""
    orden = {2: (U, Vv, W), 0: (W, U, Vv), 1: (U, W, Vv)}[eje]
    return [orden[i] + centro[i] for i in range(3)]


def hiperboloide1(a, b, c, eje, centro, s=1.6):
    u, th = np.meshgrid(np.linspace(-s, s, 40), np.linspace(0, 2 * np.pi, 60))
    r = np.sqrt(1 + u ** 2)
    return orientar(a * r * np.cos(th), b * r * np.sin(th), c * u, eje, centro)


def elipsoide(a, b, c, centro):
    ph, th = np.meshgrid(np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 60))
    return [a * np.sin(ph) * np.cos(th) + centro[0], b * np.sin(ph) * np.sin(th) + centro[1],
            c * np.cos(ph) + centro[2]]


def cilindro(a, b, eje, centro, h):
    w, th = np.meshgrid(np.linspace(-h, h, 20), np.linspace(0, 2 * np.pi, 60))
    return orientar(a * np.cos(th), b * np.sin(th), w, eje, centro)


def sobre(F, X, Y, Z):
    assert np.allclose(F(X, Y, Z), 0, atol=1e-8), "la superficie dibujada no cumple la ecuación"


def superficie(ax, XYZ, color=AZUL, alpha=0.28):
    # Superficie rasterizada (dentro del PDF vectorial): con miles de polígonos
    # en pgf, xelatex se queda sin memoria.
    ax.plot_surface(*XYZ, color=color, alpha=alpha, linewidth=0, shade=True, zorder=1,
                    rasterized=True)
    ax.plot_wireframe(*XYZ, color=color, lw=0.25, alpha=0.5, rstride=6, cstride=4, zorder=2)


def figura3d(ancho=4.4, alto=3.8, filas=1, cols=1):
    fig = plt.figure(figsize=(ancho, alto))
    axs = [fig.add_subplot(filas, cols, i + 1, projection="3d", computed_zorder=False)
           for i in range(filas * cols)]
    return fig, axs


FIGURAS = {}


def registrar(f):
    FIGURAS[f.__name__] = f
    return f


# ================================================================ Tema 3: cónicas
@registrar
def fig_conicas_elementos():
    fig, (a1, a2, a3) = figura2d(7.2, 2.6, 3)
    # Elipse a = 3, b = 2, c = sqrt(5)
    a, b = 3, 2; c = np.sqrt(a * a - b * b)
    plano2d(a1, ((-3.8, 3.8), (-2.8, 2.8)))
    a1.plot(a * np.cos(T), b * np.sin(T), color=AZUL, lw=1.6)
    for x in (-c, c):
        assert cerca((x / a) ** 2, 1 - b * b / a ** 2)   # c² = a² − b²
        punto2d(a1, (x, 0), "", ROJO)
    a1.text(c, -0.45, "$F_2$", fontsize=8, color=ROJO, ha="center", va="top")
    a1.text(-c, -0.45, "$F_1$", fontsize=8, color=ROJO, ha="center", va="top")
    a1.annotate("", (a, 0), (0, 0), arrowprops=dict(arrowstyle="<->", color=VERDE, lw=1))
    a1.text(1.5, 0.12, "$a$", color=VERDE, ha="center", fontsize=8)
    a1.annotate("", (0, b), (0, 0), arrowprops=dict(arrowstyle="<->", color=AMBAR, lw=1))
    a1.text(0.12, 1.0, "$b$", color=AMBAR, fontsize=8)
    a1.set_title(r"Elipse: $c^2 = a^2 - b^2$", fontsize=9)
    # Hipérbola a = 2, b = 1.5, c = 2.5
    a, b = 2, 1.5; c = np.hypot(a, b)
    plano2d(a2, ((-5, 5), (-3.6, 3.6)), ticks=2)
    t = np.linspace(-1.25, 1.25, 200)
    for sg in (1, -1):
        X, Y = sg * a * np.cosh(t), b * np.sinh(t)
        assert cerca(X ** 2 / a ** 2 - Y ** 2 / b ** 2, 1)
        a2.plot(X, Y, color=AZUL, lw=1.6)
        a2.plot([-5, 5], [sg * b / a * -5, sg * b / a * 5], color=GRIS, ls="--", lw=0.8)
        punto2d(a2, (sg * c, 0), "", ROJO)
        punto2d(a2, (sg * a, 0), "", VERDE)
    a2.text(c, -0.5, "$F_2$", fontsize=8, color=ROJO, ha="center", va="top")
    a2.text(-c, -0.5, "$F_1$", fontsize=8, color=ROJO, ha="center", va="top")
    a2.text(4.9, 3.2, r"$y = \frac{b}{a}x$", fontsize=7, color=GRIS, ha="right")
    a2.set_title(r"Hipérbola: $c^2 = a^2 + b^2$", fontsize=9)
    # Parábola y² = 4px, p = 1
    p = 1
    plano2d(a3, ((-1.8, 4.2), (-3.4, 3.4)))
    y = np.linspace(-3.4, 3.4, 200)
    a3.plot(y ** 2 / (4 * p), y, color=AZUL, lw=1.6)
    a3.axvline(-p, color=AMBAR, ls="--", lw=1)
    a3.text(-p - 0.1, 2.6, "directriz", fontsize=7, color=AMBAR, rotation=90, ha="right")
    punto2d(a3, (p, 0), "$F$", ROJO, dx=0.1, dy=0.15)
    punto2d(a3, (0, 0), "$V$", VERDE, dx=-0.15, dy=0.15, ha="right")
    a3.set_title(r"Parábola: $y^2 = 4px$", fontsize=9)
    fig.tight_layout(w_pad=0.8)
    return fig


@registrar
def fig_r_e3():
    """xy − y = 1: hipérbola equilátera x''²/2 − y''²/2 = 1, centro (1, 0), rotación 45°."""
    fig, (ax,) = figura2d(4.6, 4.2)
    plano2d(ax, ((-2.6, 4.6), (-3.1, 3.6)))
    P = np.array([[1, -1], [1, 1]]) / R2
    O2 = np.array([1.0, 0.0])
    # Rama por rama, desde la canónica en x''y'' (comprueba la ecuación original)
    t = np.linspace(-1.5, 1.5, 300)
    for sg in (1, -1):
        xpp, ypp = sg * R2 * np.cosh(t), R2 * np.sinh(t)
        assert cerca(xpp ** 2 / 2 - ypp ** 2 / 2, 1)
        xy = (P @ np.vstack([xpp, ypp])).T + O2
        assert cerca(xy[:, 0] * xy[:, 1] - xy[:, 1], 1)
        ax.plot(xy[:, 0], xy[:, 1], color=VERDE, lw=1.8, zorder=4)
    # Sistemas: x'y' rotado en el origen; x''y'' en O''
    L = 2.6
    for O, col, et in (((0, 0), AZUL, "'"), (O2, AMBAR, "''")):
        for u, nom in ((P[:, 0], "x"), (P[:, 1], "y")):
            ax.annotate("", O + L * u, O - 0.9 * L * u,
                        arrowprops=dict(arrowstyle="->", color=col, lw=1.1, ls="--"), zorder=3)
            ax.text(*(O + (L + 0.15) * u), f"${nom}{et}$", color=col, fontsize=9,
                    ha="center", va="center")
    ax.text(4.45, -0.25, "$x$", fontsize=9, ha="right", va="top")
    ax.text(0.12, 3.45, "$y$", fontsize=9, va="top")
    for V in ((2, 1), (0, -1)):
        assert cerca(V[0] * V[1] - V[1], 1)
    punto2d(ax, (2, 1), "$(2,1)$", VERDE, dx=0.18, dy=0.1)
    punto2d(ax, (0, -1), "$(0,-1)$", VERDE, dx=-0.2, dy=-0.1, ha="right", va="top")
    punto2d(ax, O2, "$O''=(1,0)$", AMBAR, dx=0.25, dy=-0.15, va="top")
    return fig


# ================================================================ Tema 4: cuádricas
@registrar
def fig_cuadricas_galeria():
    fig, axs = figura3d(7.0, 4.8, 2, 3)
    lim = ((-2.2, 2.2), (-2.2, 2.2), (-2.2, 2.2))
    th = np.linspace(0, 2 * np.pi, 50)
    # Elipsoide
    XYZ = elipsoide(2, 1.4, 1.1, (0, 0, 0))
    sobre(lambda x, y, z: x ** 2 / 4 + y ** 2 / 1.96 + z ** 2 / 1.21 - 1, *XYZ)
    superficie(axs[0], XYZ)
    axs[0].set_title(r"Elipsoide" "\n" r"$\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$", fontsize=8)
    # Hiperboloide de una hoja
    XYZ = hiperboloide1(0.9, 0.9, 1.2, 2, (0, 0, 0), s=1.7)
    sobre(lambda x, y, z: x ** 2 / 0.81 + y ** 2 / 0.81 - z ** 2 / 1.44 - 1, *XYZ)
    superficie(axs[1], XYZ)
    axs[1].set_title(r"Hiperboloide de una hoja" "\n" r"$\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=1$", fontsize=8)
    # Hiperboloide de dos hojas (eje z)
    u, t = np.meshgrid(np.linspace(0, 1.3, 25), th)
    for sg in (1, -1):
        XYZ = [0.8 * np.sinh(u) * np.cos(t), 0.8 * np.sinh(u) * np.sin(t), sg * 0.7 * np.cosh(u)]
        sobre(lambda x, y, z: -x ** 2 / 0.64 - y ** 2 / 0.64 + z ** 2 / 0.49 - 1, *XYZ)
        superficie(axs[2], XYZ)
    axs[2].set_title(r"Hiperboloide de dos hojas" "\n" r"$-\frac{x^2}{a^2}-\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$", fontsize=8)
    # Cono
    w, t = np.meshgrid(np.linspace(-2, 2, 25), th)
    XYZ = [w * np.cos(t), w * np.sin(t), w]
    sobre(lambda x, y, z: x ** 2 + y ** 2 - z ** 2, *XYZ)
    superficie(axs[3], XYZ)
    axs[3].set_title(r"Cono" "\n" r"$\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=0$", fontsize=8)
    # Paraboloide elíptico
    r, t = np.meshgrid(np.linspace(0, 1.45, 20), th)
    XYZ = [r * np.cos(t), r * np.sin(t), r ** 2]
    sobre(lambda x, y, z: x ** 2 + y ** 2 - z, *XYZ)
    superficie(axs[4], XYZ)
    axs[4].set_title(r"Paraboloide elíptico" "\n" r"$z=\frac{x^2}{a^2}+\frac{y^2}{b^2}$", fontsize=8)
    # Paraboloide hiperbólico
    X, Y = np.meshgrid(np.linspace(-1.6, 1.6, 25), np.linspace(-1.6, 1.6, 25))
    XYZ = [X, Y, (X ** 2 - Y ** 2) * 0.8]
    sobre(lambda x, y, z: 0.8 * (x ** 2 - y ** 2) - z, *XYZ)
    superficie(axs[5], XYZ)
    axs[5].set_title(r"Paraboloide hiperbólico" "\n" r"$z=\frac{x^2}{a^2}-\frac{y^2}{b^2}$", fontsize=8)
    for ax in axs:
        ejes3d(ax, lim, vista=(18, -55))
        ax.set_xticklabels([]); ax.set_yticklabels([]); ax.set_zticklabels([])
    fig.subplots_adjust(left=0, right=1, top=0.92, bottom=0.02, wspace=0.0, hspace=0.25)
    return fig


@registrar
def fig_r_e4():
    """x²/34 − y²/68 + z²/34 = 1, con la circunferencia de radio 6 en y = 2."""
    fig, (ax,) = figura3d(4.6, 4.2)
    F = lambda x, y, z: -2 * x ** 2 + y ** 2 - 2 * z ** 2 + 68
    XYZ = hiperboloide1(np.sqrt(34), np.sqrt(34), np.sqrt(68), 1, (0, 0, 0), s=1.05)
    sobre(F, *XYZ)
    superficie(ax, XYZ)
    C = [6 * np.cos(T), 2 + 0 * T, 6 * np.sin(T)]
    sobre(F, *C)
    ax.plot(*C, color=VERDE, lw=2.2, zorder=6)
    ax.text2D(0.02, 0.93, r"traza con $y=2$: circunferencia de radio 6", color=VERDE,
              fontsize=8, transform=ax.transAxes)
    ax.plot([0, 0], [-9.5, 9.5], [0, 0], color=GRIS, lw=1, ls="--", zorder=5)
    ejes3d(ax, ((-10, 10), (-10, 10), (-10, 10)), vista=(18, -35))
    return fig


@registrar
def fig_p1_e4():
    """y² + (z − 2)² = 5: cilindro circular de eje paralelo a x."""
    fig, (ax,) = figura3d()
    XYZ = cilindro(np.sqrt(5), np.sqrt(5), 0, (0, 0, 2), 3)
    sobre(lambda x, y, z: y ** 2 + (z - 2) ** 2 - 5, *XYZ)
    superficie(ax, XYZ, color=VERDE)
    ax.plot([-3.5, 3.5], [0, 0], [2, 2], color=GRIS, ls="--", lw=1, zorder=5)
    ax.text2D(0.02, 0.93, "eje: $y=0,\\ z=2$ (paralelo a $x$)", fontsize=8, color=GRIS,
              transform=ax.transAxes)
    ejes3d(ax, ((-3.5, 3.5), (-3, 3), (-1, 5)), vista=(18, -60))
    return fig


@registrar
def fig_p3_e4():
    """(x − 2)²/4 + (y + 1)²/4 − z² = 1: hiperboloide de una hoja, eje ∥ z."""
    fig, (ax,) = figura3d()
    XYZ = hiperboloide1(2, 2, 1, 2, (2, -1, 0), s=2.0)
    sobre(lambda x, y, z: (x - 2) ** 2 / 4 + (y + 1) ** 2 / 4 - z ** 2 - 1, *XYZ)
    superficie(ax, XYZ, color=VERDE)
    C = [2 + 2 * np.cos(T), -1 + 2 * np.sin(T), 0 * T]
    ax.plot(*C, color=AZUL, lw=1.8, zorder=6)
    ax.plot([2, 2], [-1, -1], [-2.2, 2.2], color=GRIS, ls="--", lw=1, zorder=5)
    ax.text2D(0.02, 0.93, "eje: $x=2,\\ y=-1$ (paralelo a $z$)", fontsize=8, color=GRIS,
              transform=ax.transAxes)
    ejes3d(ax, ((-2.5, 6.5), (-5.5, 3.5), (-2.2, 2.2)), vista=(22, -55))
    ax.set_box_aspect((1, 1, 0.75))
    return fig


@registrar
def fig_p4_e4():
    """(x − 1)² + y² = 4: cilindro circular de eje paralelo a z."""
    fig, (ax,) = figura3d()
    XYZ = cilindro(2, 2, 2, (1, 0, 0), 2.5)
    sobre(lambda x, y, z: (x - 1) ** 2 + y ** 2 - 4, *XYZ)
    superficie(ax, XYZ, color=VERDE)
    ax.plot([1, 1], [0, 0], [-3, 3], color=GRIS, ls="--", lw=1, zorder=5)
    ax.text2D(0.02, 0.93, "eje: $x=1,\\ y=0$ (paralelo a $z$)", fontsize=8, color=GRIS,
              transform=ax.transAxes)
    ejes3d(ax, ((-1.5, 3.5), (-2.5, 2.5), (-3, 3)), vista=(20, -55))
    return fig


@registrar
def fig_p5_e4():
    """(x − 1)²/4 + y² + (z − 3)² = 1: elipsoide de revolución, eje ∥ x."""
    fig, (ax,) = figura3d()
    XYZ = elipsoide(2, 1, 1, (1, 0, 3))
    sobre(lambda x, y, z: (x - 1) ** 2 / 4 + y ** 2 + (z - 3) ** 2 - 1, *XYZ)
    superficie(ax, XYZ, color=VERDE)
    ax.plot([-1.5, 3.5], [0, 0], [3, 3], color=GRIS, ls="--", lw=1, zorder=5)
    ax.scatter([1], [0], [3], color="black", s=10, zorder=8)
    ax.text2D(0.02, 0.93, "centro $(1,0,3)$; eje paralelo a $x$", fontsize=8,
              transform=ax.transAxes)
    ejes3d(ax, ((-1.5, 3.5), (-1.5, 1.5), (1.5, 4.5)), vista=(22, -60))
    return fig


@registrar
def fig_p7_e4():
    """Traza z = 0: (y − 1)² − 2(x + 2)² = 1, hipérbola de eje focal vertical."""
    fig, (ax,) = figura2d(4.0, 4.0)
    plano2d(ax, ((-5.5, 1.5), (-3.5, 5.5)))
    t = np.linspace(-2.15, 2.15, 300)
    for sg in (1, -1):
        x, y = -2 + np.sinh(t) / R2, 1 + sg * np.cosh(t)
        assert cerca(-2 * (x + 2) ** 2 + (y - 1) ** 2, 1)
        ax.plot(x, y, color=VERDE, lw=1.8, zorder=4)
    # La parametrización del documento con sec y tg (un punto de control)
    t0 = 0.6
    x0, y0 = -2 + np.tan(t0) / R2, 1 + 1 / np.cos(t0)
    assert cerca(-2 * (x0 + 2) ** 2 + (y0 - 1) ** 2, 1)
    xs = np.array([-5.5, 1.5])
    for sg in (1, -1):
        ax.plot(xs, 1 + sg * R2 * (xs + 2), color=GRIS, ls="--", lw=0.8, zorder=2)
    punto2d(ax, (-2, 1), "centro $(-2,1)$", AMBAR, dx=0.35, dy=0.0, va="center")
    punto2d(ax, (-2, 2), "$(-2,2)$", VERDE, dx=-0.3, dy=0.0, ha="right", va="center")
    punto2d(ax, (-2, 0), "$(-2,0)$", VERDE, dx=-0.3, dy=0.0, ha="right", va="center")
    return fig


# ================================================================ Tema 5: complejos
@registrar
def fig_r_e5():
    """|z − 1 − i| = 1, Im z ≤ 1, recorrida en sentido horario."""
    fig, (ax,) = figura2d(4.0, 3.0)
    plano2d(ax, ((-0.8, 2.8), (-0.8, 2.3)))
    ax.plot(1 + np.cos(T), 1 + np.sin(T), color=GRIS, ls=":", lw=0.9)
    ax.axhline(1, color=AMBAR, ls="--", lw=0.9)
    ax.text(2.75, 1.05, r"$\mathrm{Im}(z)=1$", color=AMBAR, fontsize=7, ha="right", va="bottom")
    t = np.linspace(0, np.pi, 200)
    x, y = 1 + np.cos(t), 1 - np.sin(t)
    assert cerca((x - 1) ** 2 + (y - 1) ** 2, 1) and np.all(y <= 1 + 1e-12)
    ax.plot(x, y, color=VERDE, lw=2.2, zorder=4)
    for i in (60, 140):   # flechas en el sentido de t creciente
        ax.annotate("", (x[i + 1], y[i + 1]), (x[i], y[i]),
                    arrowprops=dict(arrowstyle="-|>", color=VERDE, lw=1.5, mutation_scale=12), zorder=5)
    punto2d(ax, (2, 1), "$t=0$", VERDE, dx=0.05, dy=-0.08, va="top")
    punto2d(ax, (1, 0), r"$t=\frac{\pi}{2}$", VERDE, dx=0.0, dy=-0.12, ha="center", va="top")
    punto2d(ax, (0, 1), r"$t=\pi$", VERDE, dx=-0.05, dy=-0.08, ha="right", va="top")
    punto2d(ax, (1, 1), "$1+i$", GRIS, dx=0.05, dy=0.06)
    return fig


@registrar
def fig_p1_e5():
    """Primer cuadrante de (x − 1)² + (y + 1)² ≤ 4."""
    fig, (ax,) = figura2d(4.0, 3.6)
    plano2d(ax, ((-1.6, 3.6), (-3.4, 1.6)))
    c, r = (1, -1), 2
    ax.plot(c[0] + r * np.cos(T), c[1] + r * np.sin(T), color=GRIS, ls=":", lw=0.9)
    A, B = np.array([1 + np.sqrt(3), 0]), np.array([0, np.sqrt(3) - 1])
    for P in (A, B):
        assert cerca((P[0] - 1) ** 2 + (P[1] + 1) ** 2, 4)
    arc = arco(c, r, np.pi / 6, 2 * np.pi / 3)
    assert cerca(arc[0], A) and cerca(arc[-1], B)
    region(ax, np.vstack([[0, 0], arc, [0, 0]]))
    ax.plot(0, 0, "o", mfc="white", mec=VERDE, ms=4, zorder=6)   # el origen no va
    punto2d(ax, c, "$1-i$", GRIS, dx=0.08, dy=0.06)
    punto2d(ax, A, r"$1+\sqrt{3}$", VERDE, dx=0.12, dy=0.12)
    punto2d(ax, B, r"$i(\sqrt{3}-1)$", VERDE, dx=-0.1, dy=0.1, ha="right")
    return fig


@registrar
def fig_p3_e5():
    """Elipse (x − 1)² + (y − 3)²/4 = 1."""
    fig, (ax,) = figura2d(3.2, 3.8)
    plano2d(ax, ((-1, 3), (-0.5, 5.5)))
    x, y = 1 + np.cos(T), 3 + 2 * np.sin(T)
    zx = x + 1j * y
    lhs = 4 * abs(zx - 1) ** 2 + abs(zx - 3j) ** 2
    rhs = 4 + zx.real ** 2 - 4 * zx.imag * np.conj(zx).imag
    assert cerca(lhs, rhs)          # la ecuación original del enunciado
    ax.plot(x, y, color=VERDE, lw=1.8, zorder=4)
    punto2d(ax, (1, 3), "$1+3i$", GRIS, dx=0.08, dy=0.06)
    return fig


@registrar
def fig_p4_e5():
    """Mitad x ≥ 3 de (x − 3)² + (y + 1)² ≤ 1."""
    fig, (ax,) = figura2d(3.4, 3.0)
    plano2d(ax, ((-0.5, 4.6), (-2.5, 1)))
    c = (3, -1)
    ax.plot(3 + np.cos(T), -1 + np.sin(T), color=GRIS, ls=":", lw=0.9)
    arc = arco(c, 1, -np.pi / 2, np.pi / 2)
    zz = arc[:, 0] + 1j * arc[:, 1]
    assert cerca(abs(zz - 3) ** 2 - 2 * (1j * zz).real, 0) and np.all(arc[:, 0] >= 3 - 1e-12)
    region(ax, arc)
    ax.axvline(3, color=AMBAR, ls="--", lw=0.9, zorder=2)
    ax.text(3.05, 0.85, r"$\mathrm{Re}(z)=3$", color=AMBAR, fontsize=7, va="top")
    punto2d(ax, c, "$3-i$", GRIS, dx=-0.08, dy=0.06, ha="right")
    return fig


@registrar
def fig_p5_e5():
    """(x − 2)² + (y − 3)² ≥ 4 con y ≥ 0."""
    fig, (ax,) = figura2d(4.0, 3.6)
    lim = ((-2.5, 6.5), (-1, 6.5))
    plano2d(ax, lim)
    X, Y = np.meshgrid(np.linspace(*lim[0], 700), np.linspace(*lim[1], 700))
    Z = X + 1j * Y
    dentro = (abs(3j - Z) ** 2 - 4 * (1j * Z).imag >= 0) & (Y >= 0)
    assert np.array_equal(dentro, ((X - 2) ** 2 + (Y - 3) ** 2 >= 4) & (Y >= 0))
    ax.contourf(X, Y, dentro.astype(float), levels=[0.5, 1.5], colors=[VERDE_CLARO], zorder=0.5)
    ax.plot(2 + 2 * np.cos(T), 3 + 2 * np.sin(T), color=VERDE, lw=1.6, zorder=4)
    ax.plot([lim[0][0], lim[0][1]], [0, 0], color=VERDE, lw=1.6, zorder=4)
    ax.plot(0, 0, "o", mfc="white", mec=VERDE, ms=4, zorder=6)
    punto2d(ax, (2, 3), "$2+3i$", GRIS, dx=0.1, dy=0.08)
    punto2d(ax, (0, 3), "$3i$", AZUL, dx=-0.12, dy=0.08, ha="right")
    return fig


@registrar
def fig_p6_e5():
    """Raíces cuartas de −1 + i; las de arg en [π, 2π) en verde."""
    fig, (ax,) = figura2d(3.6, 3.6)
    plano2d(ax, ((-1.6, 1.6), (-1.6, 1.6)), ticks=0.5)
    r = 2 ** (1 / 8)
    ax.fill_between([-1.6, 1.6], -1.6, 0, color="#f3f3f3", zorder=0.4)
    ax.plot(r * np.cos(T), r * np.sin(T), color=GRIS, ls=":", lw=0.9)
    nombres = ("3", "11", "19", "27")
    for k in range(4):
        arg = 3 * np.pi / 16 + k * np.pi / 2
        z = r * np.exp(1j * arg)
        assert cerca(z ** 4, -1 + 1j)
        sirve = np.pi <= arg < 2 * np.pi
        assert sirve == (k >= 2)
        col = VERDE if sirve else GRIS
        ax.plot([0, z.real], [0, z.imag], color=col, lw=0.8, ls="-" if sirve else "--")
        ax.plot(z.real, z.imag, "o", color=col, ms=5 if sirve else 3.5, zorder=6)
        ax.text(1.22 * z.real, 1.22 * z.imag, rf"$\frac{{{nombres[k]}\pi}}{{16}}$",
                color=col, fontsize=8, ha="center", va="center")
    ax.text(1.55, -1.5, r"$\pi\le\arg z<2\pi$", fontsize=7, color=GRIS, ha="right")
    return fig


@registrar
def fig_p7_e5():
    """Franja −1 ≤ y ≤ 1 de (x + 1)² + y² ≤ 4."""
    fig, (ax,) = figura2d(4.0, 3.0)
    plano2d(ax, ((-3.6, 1.6), (-2.3, 2.3)))
    ax.plot(-1 + 2 * np.cos(T), 2 * np.sin(T), color=GRIS, ls=":", lw=0.9)
    der = arco((-1, 0), 2, -np.pi / 6, np.pi / 6)
    izq = arco((-1, 0), 2, 5 * np.pi / 6, 7 * np.pi / 6)
    for P in (der[0], der[-1], izq[0], izq[-1]):
        z = P[0] + 1j * P[1]
        assert cerca((z * np.conj(z) + z + np.conj(z)).real, abs(3 * np.exp(1j * np.pi)))
        assert cerca(abs(P[1]), 1)
    region(ax, np.vstack([der, izq]))
    for yy in (1, -1):
        ax.axhline(yy, color=AMBAR, ls="--", lw=0.8, zorder=2)
    punto2d(ax, (-1, 0), "$-1$", GRIS, dx=0.06, dy=0.06)
    return fig


if __name__ == "__main__":
    filtro = sys.argv[1] if len(sys.argv) > 1 else ""
    for nombre, f in FIGURAS.items():
        if filtro not in nombre:
            continue
        fig = f()
        for ext in ("pdf", "png"):
            fig.savefig(OUT / f"{nombre}.{ext}", dpi=170, bbox_inches="tight", pad_inches=0.04)
        plt.close(fig)
        print("ok", nombre)
