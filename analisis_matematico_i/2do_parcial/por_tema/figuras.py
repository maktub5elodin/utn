r"""Figuras del 2do parcial de AM1 por tema (una por ejercicio, salvo los que no tienen nada que dibujar).

Primero se comprueba con assert cada resultado del documento (sympy para lo exacto, mpmath y
numpy para lo numérico); después se dibuja. Los nombres siguen el tema: fig_tay_*, fig_prim_*,
fig_edo_*, fig_area_*, fig_tfc_*, fig_imp_*, fig_ser_*, fig_pot_* y el código del examen.
Genera en ./figuras/ el PDF vectorial (documento) y el PNG (vista previa del .md).
Uso: python3 figuras.py   (o `make` desde esta carpeta)
"""
import logging
import math
from pathlib import Path

import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
import sympy as sp
from matplotlib.ticker import FuncFormatter

logging.getLogger("fontTools").setLevel(logging.ERROR)

x, t, n, k = sp.symbols("x t n k", real=True)
xp = sp.symbols("x", positive=True)
I_ = sp.Integral


def igual(a, b):
    """a == b exactamente (sympy)."""
    assert sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0, f"{a} ≠ {b}"


def cerca(a, b, tol=1e-9):
    assert abs(float(a) - float(b)) < tol, f"{float(a)} ≠ {float(b)}"


def derivadas(F, a, orden=2, var=x):
    return [sp.simplify(sp.diff(F, var, i).subs(var, a)) for i in range(orden + 1)]


def es_primitiva(F, f, var=x, puntos=(0.3, 0.7, 1.9)):
    d = sp.diff(F, var) - f
    for p in puntos:
        cerca(d.subs(var, p).evalf(), 0, 1e-9)


def quad(f, a, b):
    return float(mp.quad(f, [a, b]))


# =============================================================================
# Tema 1 — Taylor
# =============================================================================
# M · 1 y E1 · 1b: g(x) = f(x² − 14), g''(4) = 64 f''(2) + 2 f'(2)
for Pol, esperado in ((-3 + (x - 2) ** 2 - 6 * (x - 2) ** 3, 128),
                      (-37 * (x - 2) ** 2 - 6 * (x - 2) ** 3, -4736)):
    igual(sp.diff(Pol.subs(x, x**2 - 14), x, 2).subs(x, 4), esperado)

# E3 · 2: a = 6, b = 17/4
fE3 = x**2 * sp.exp(x - 1) - 1
gE3 = 6 * sp.sqrt(x) + sp.Rational(17, 4) * (x - 1) ** 2 - 6
assert derivadas(fE3, 1) == derivadas(gE3, 1) == [0, 3, 7]

# E7 · 1a: f'(1) = 1, f''(1) = -1 (es el polinomio de ln x)
PE7 = (x - 1) - (x - 1) ** 2 / 2 + (x - 1) ** 3 / 3
assert derivadas(PE7, 1)[1:] == [1, -1]
igual(sp.series(sp.log(x), x, 1, 4).removeO() - PE7, 0)

# H · 2: P4 de ln(1+x); ln 1,1 ≈ 0,095308, error < 2e-6
PH = x - x**2 / 2 + x**3 / 3 - x**4 / 4
igual(sp.series(sp.log(1 + x), x, 0, 5).removeO(), PH)
vH = float(PH.subs(x, sp.Rational(1, 10)))
cerca(vH, 0.0953083, 1e-7)
assert 0 < math.log(1.1) - vH < 2e-6

# P · 1: P3 de x ln x en 1; P3(1/2) = -17/48; error < 1/24
PP = (x - 1) + (x - 1) ** 2 / 2 - (x - 1) ** 3 / 6
igual(sp.series(x * sp.log(x), x, 1, 4).removeO(), PP)
igual(PP.subs(x, sp.Rational(1, 2)), sp.Rational(-17, 48))
errP = abs(0.5 * math.log(0.5) - (-17 / 48))
assert errP < 1 / 24 and abs(errP - 0.0076) < 1e-3

# I · 2: cos(π/6) con 1 − x²/2 + x⁴/24; |R5| ≤ (π/6)^6/720 < 0,53^6/720 ≈ 3,1e-5
PI2 = lambda v: 1 - v**2 / 2 + v**4 / 24
errI = abs(math.cos(math.pi / 6) - PI2(math.pi / 6))
assert errI <= (math.pi / 6) ** 6 / 720 < 0.53**6 / 720 < 3.1e-5
cerca(0.2809**3, 0.0222, 1e-4)
cerca(PI2(math.pi / 6), 0.866054, 1e-6)
assert (math.pi / 6) ** 5 / 120 / 2 < 1.7e-4

# V2 · 5: P3 = 1 − 2x + 4x³/3; |R3| ≤ 2/243 en [0; 1/3]; f(1/4) ≈ 0,52
fV2 = 1 - sp.sin(2 * x)
PV2 = 1 - 2 * x + sp.Rational(4, 3) * x**3
igual(sp.series(fV2, x, 0, 4).removeO(), PV2)
xs = np.linspace(0, 1 / 3, 2001)
assert np.max(np.abs(1 - np.sin(2 * xs) - (1 - 2 * xs + 4 / 3 * xs**3))) < 2 / 243
assert round(1 - math.sin(0.5), 2) == round(25 / 48, 2) == 0.52

# V3 · 2: e^(1/3) ≈ 113/81, error < 1/972
igual(sum(sp.Rational(1, 3) ** j / sp.factorial(j) for j in range(4)), sp.Rational(113, 81))
assert 0 < math.exp(1 / 3) - 113 / 81 < 1 / 972

# =============================================================================
# Tema 2 — Primitivas
# =============================================================================
# M · 3
gM = sp.exp(6 * x**2 - 24) * (6 * x**2 - 25) + 9
es_primitiva(gM, 12 * x * (6 * x**2 - 24) / sp.exp(24 - 6 * x**2))
igual(gM.subs(x, 2), 8)
assert sorted(sp.solve(sp.Eq(9 - sp.exp(6 * x**2 - 24), gM), x)) == [-2, 2]

# E1 · 4
FE1 = 2 * sp.sqrt(xp) - 4 * sp.atan(sp.sqrt(xp) / 2) + 2
es_primitiva(FE1, sp.sqrt(xp) / (xp + 4), var=xp)
igual(FE1.subs(xp, 0), 2)

# E3 · 5
es_primitiva(-sp.exp(2 * x) * sp.cos(sp.exp(x)) + 2 * sp.exp(x) * sp.sin(sp.exp(x))
             + 2 * sp.cos(sp.exp(x)), sp.exp(3 * x) * sp.sin(sp.exp(x)))

# E4 · 5
FE4 = x * sp.exp(x) - sp.exp(x) + sp.Rational(2, 3) * x - sp.Rational(7, 9) * sp.log(3 * x + 2) \
    + sp.Rational(7, 9) * sp.log(2)
es_primitiva(FE4, x * sp.exp(x) + (2 * x - 1) / (3 * x + 2))
igual(FE4.subs(x, 0), -1)

# E6 · 2
fE6 = x * sp.exp(3 * x) / 3 - sp.exp(3 * x) / 9 - sp.log(3 * x) ** 3 / 6 + 1
es_primitiva(fE6, x * sp.exp(3 * x) - sp.log(3 * x) ** 2 / (2 * x))
igual(fE6.subs(x, sp.Rational(1, 3)), 1)

# H · 1 (con a = 3 como ejemplo)
es_primitiva(sp.log(x**4 + 9) / 2, 2 * x * (x**2 / (x**4 + 9)))

# V1 · 2
es_primitiva(-sp.log(2 * x) * sp.cos(sp.log(2 * x)) + sp.sin(sp.log(2 * x)),
             sp.log(2 * x) * sp.sin(sp.log(2 * x)) / x)

# V2 · 3a: π/4 (van Os: π/2 − 4/3 ≈ 0,237)
cerca(quad(lambda v: mp.asin(mp.sqrt(v)), 0, 1), math.pi / 4, 1e-9)
cerca(quad(lambda v: mp.sqrt(1 - v**2), 0, 1), math.pi / 4, 1e-9)
assert abs(math.pi / 2 - 4 / 3 - math.pi / 4) > 0.5

# V3 · 1a: 2 ln((1 + 2√2)/2) ≈ 1,299 ≠ 3/2 ln(5/2)
vV3 = quad(lambda v: 1 / (v + mp.sqrt(v)), 1, 8)
cerca(vV3, 2 * math.log((1 + 2 * math.sqrt(2)) / 2), 1e-9)
assert abs(vV3 - 1.5 * math.log(2.5)) > 0.05

# =============================================================================
# Tema 3 — Ecuaciones diferenciales
# =============================================================================
yR = 4 / (1 - 4 * sp.log(x**2 + 1))
igual((x**2 + 1) * sp.diff(yR, x) - 2 * x * yR**2, 0)
igual(yR.subs(x, 0), 4)
XL = math.sqrt(math.exp(0.25) - 1)
cerca(XL, 0.5329, 1e-4)

yM = sp.Rational(1, 2) + sp.Rational(5, 2) * sp.exp(-2 * x)
igual(sp.diff(yM, x) + 2 * yM, 1)
igual(yM.subs(x, 0), 3)
igual(sp.integrate((3 * t * (sp.diff(yM, x) + 2 * yM)).subs(x, t), (t, 0, x)), sp.Rational(3, 2) * x**2)

fE2 = x * sp.log(1 + x**2) / 2 + sp.atan(x) + x / 2 + sp.Rational(5, 2)
igual(sp.diff(fE2, x, 2), x / (1 + x**2))
assert derivadas(fE2, 0, 1) == [sp.Rational(5, 2), sp.Rational(3, 2)]

fE5 = x * sp.log(x) ** 2 / 2 - x * sp.log(x) + x - 1
igual(sp.diff(fE5, x, 2), sp.log(x) / x)
assert derivadas(fE5, 1, 1) == [0, 0]

fE7 = sp.Rational(3, 5) * sp.sqrt(x**2 + 9)
igual((x**2 + 9) * sp.diff(fE7, x) - x * fE7, 0)
igual(fE7.subs(x, 4), 3)

yI = x**3 / 2 - x**2 / 2 + sp.Rational(3, 2) * x - sp.Rational(5, 2)
igual(sp.diff(yI, x, 2), 3 * x - 1)
assert derivadas(yI, 1, 1) == [-1, 2]

# V3 · 5: la respuesta esperada cumple la ED y f(π/2) = 0, pero no f(0) = 0
fV3 = sp.log(4 - sp.cos(x)) / 2 - sp.log(2)
igual(sp.diff(fV3, x) - sp.sin(x) / (2 * (4 - sp.cos(x))), 0)
igual(fV3.subs(x, sp.pi / 2), 0)
cerca(fV3.subs(x, 0).evalf(), math.log(math.sqrt(3) / 2), 1e-12)
assert abs(float(fV3.subs(x, 0))) > 0.1
f0V3 = lambda v: 0.5 * math.log((4 - math.cos(v)) / 3)  # la que cumple f(0) = 0
for v in (0.7, 2.0):  # f0² = ∫_0^x f0(t) sen t/(4 − cos t) dt
    cerca(f0V3(v) ** 2, quad(lambda s: f0V3(float(s)) * mp.sin(s) / (4 - mp.cos(s)), 0, v), 1e-9)
assert f0V3(math.pi / 2) > 0.1

# =============================================================================
# Tema 4 — Integral definida y área
# =============================================================================
igual(sp.integrate(2 / (x + 1) - (2 - 2 * x), (x, 0, 1)), 2 * sp.log(2) - 1)
igual(sp.factor(2 / (x + 1) - (2 - 2 * x)), 2 * x**2 / (x + 1))
igual(sp.integrate(x - x**2 - (-2 * x), (x, 0, 3)), sp.Rational(9, 2))
assert sp.solve(sp.Eq((1 - k) ** 3 / 6, sp.Rational(9, 2)), k) == [-2]

fE2a = (x + 3) / (2 * x - 3)
assert sorted(sp.solve(sp.Eq(fE2a, 7 - x), x)) == [2, 6]
igual(sp.integrate(7 - x - fE2a, (x, 2, 6)), 10 - sp.Rational(9, 4) * sp.log(9))
cerca(10 - 9 / 4 * math.log(9), 5.06, 0.01)

igual(sp.integrate(sp.log(x) - (1 - x), (x, 1, sp.E)), sp.E**2 / 2 - sp.E + sp.Rational(3, 2))
igual(sp.integrate(sp.log(x) - (1 - x), (x, 1, sp.E**2)), sp.E**4 / 2 + sp.Rational(3, 2))

igual(sp.integrate(x**3 - x**2 - 2 * x, (x, -1, 0)), sp.Rational(5, 12))
igual(sp.integrate(x**2 + 2 * x - x**3, (x, 0, 2)), sp.Rational(8, 3))

igual(2 * sp.integrate(x / (x**2 + 1) - x / 2, (x, 0, 1)), sp.log(2) - sp.Rational(1, 2))
for a in (1, 2.5, 7):
    cerca(quad(lambda v: 2 * v / (5 * v**2 + a), 0, math.sqrt(a)), math.log(6) / 5, 1e-10)

hE7 = sp.Rational(3, 2) / (x + 1) + sp.Rational(7, 2)
assert sp.solve(sp.Eq(hE7, 2 * x), x) == [sp.Rational(-5, 4), 2]
assert sp.solve(sp.Eq(hE7, 5 - 3 * x), x) == [sp.Rational(-1, 2), 0]
igual(sp.integrate(hE7 - (5 - 3 * x), (x, 0, 1)) + sp.integrate(hE7 - 2 * x, (x, 1, 2)),
      sp.Rational(3, 2) * sp.log(3) + sp.Rational(1, 2))

igual(2 * sp.integrate(2 * x / (x**2 + 1) ** 2, (x, 0, sp.oo)), 2)
igual(sp.integrate(1 - (x**2 - 1) / (x**2 + 1), (x, -sp.oo, sp.oo)), 2 * sp.pi)
igual(sp.integrate(-x**2 + 4 * x + 8 - (4 * x - 8), (x, -4, 4)), sp.Rational(256, 3))
igual(sp.diff(sp.log(x**2 - 3), x).subs(x, 2), 4)
AV2 = 2 * (sp.integrate(1 - x**2, (x, 0, 1)) - sp.integrate(1 - 4 * x**2, (x, 0, sp.Rational(1, 2))))
igual(AV2, sp.Rational(2, 3))

# =============================================================================
# Tema 5 — TFC
# =============================================================================
# R · 2 con una f concreta que cumple f(1) = -1, f'(1) = -2
FR = 5 + x * sp.integrate(1 - 2 * t, (t, 1, x**2 - 3))
assert derivadas(FR, 2) == [5, -8, -76]
# M · 2 con g(t) = -t/3 + 4 (la propia tangente)
FM = 2 * x**3 - x * sp.integrate(-t / 3 + 4, (t, 1, x)) + x**2
assert derivadas(FM, 1) == [3, sp.Rational(13, 3), 7]
# E2 · 2: f(2) = -11, f'(2) = 2 f(2) − 12
assert (-11, 2 * (-11) - 12) == (-11, -34)
# E3 · 1b
igual(sp.limit(sp.integrate(1 - sp.exp(t), (t, 0, 3 * x)) / (x * sp.sin(x)), x, 0), sp.Rational(-9, 2))
# E4 · 4
FE4b = sp.integrate(t**3 / (t**4 + 1), (t, -1, x))
assert derivadas(FE4b, 1, 1) == [0, sp.Rational(1, 2)]
# E5 · 4 con f(t) = 1/2 + t − 3t²
FE5 = 2 * x**3 + 1 - sp.integrate((sp.Rational(1, 2) + t - 3 * t**2).subs(t, t - 1), (t, 1, x))
assert derivadas(FE5, 1) == [3, sp.Rational(11, 2), 11]
# E6 · 4
FE6 = sp.integrate(1 / (t**2 + 2), (t, x**2, 4))
igual(sp.diff(FE6, x) + 2 * x / (x**4 + 2), 0)
igual(sp.diff(FE6, x, 2) - (6 * x**4 - 4) / (x**4 + 2) ** 2, 0)
# E7 · 5 con f(t) = 5t − 18
GE7 = sp.integrate(t * (5 * t - 18), (t, 4, x**2 + 3))
assert derivadas(GE7, 1) == [0, 16, 104]
# H · 5a
FH = x + sp.integrate(sp.exp(t - 1) + 3 * t, (t, x, x**2))
assert derivadas(FH, 1) == [1, 5, 20]
# P · 5c
igual(sp.limit(sp.diff(sp.integrate(sp.sqrt(1 + t**2), (t, 0, sp.log(1 + x**2))), x)
               / sp.diff(sp.exp(x**2) - 1, x), x, 0), 1)
# P · 5d: P3 = 9/2 (x−1)² + 9/2 (x−1)³
GP = sp.integrate(sp.log(t), (t, 1, x**3))
igual(sp.series(GP, x, 1, 4).removeO(), sp.Rational(9, 2) * (x - 1) ** 2 + sp.Rational(9, 2) * (x - 1) ** 3)
# I · 1a: F'' = −2x e^{−x²}
FI = 3 - sp.Integral(sp.exp(-t**2), (t, x, 0))
igual(sp.diff(FI, x, 2).doit(), -2 * x * sp.exp(-x**2))
# V1 · 1a con f = sen (cualquier f continua): G' ≥ 4/5
xs = np.linspace(-3, 3, 2001)
assert np.min(-0.2 + np.sqrt(1 + np.sin(xs**3 + xs) ** 2) * (3 * xs**2 + 1)) >= 0.8 - 1e-12


# V2 · 1b: límite −1
def qV2(v):
    return quad(lambda s: mp.exp(-s**3), v**2, v**2 - v) / math.sin(v)


cerca(qV2(1e-4), -1, 1e-3)
cerca(qV2(-1e-4), -1, 1e-3)

# =============================================================================
# Tema 6 — Impropias
# =============================================================================
a_ = sp.symbols("a", positive=True)
assert sp.limit(sp.integrate(1 / (x * sp.log(x) ** 3), (x, a_, sp.E)), a_, 1, "+") == sp.oo
assert sp.limit(sp.integrate(1 / (x * sp.log(x) ** 2), (x, a_, sp.E)), a_, 1, "+") == sp.oo
assert sp.limit(sp.integrate(x / (x**2 - 1) ** 2, (x, a_, 2)), a_, 1, "+") == sp.oo
assert sp.limit(sp.integrate(sp.log(x) / x, (x, a_, 1)), a_, 0, "+") == -sp.oo
igual(sp.integrate(1 / sp.sqrt(5 - x), (x, 0, 5)), 2 * sp.sqrt(5))
igual(sp.limit(((n + 2) / sp.exp(n + 1)) / ((n + 1) / sp.exp(n)), n, sp.oo), 1 / sp.E)
igual(sp.integrate(sp.log(x), (x, 0, sp.E)), 0)
igual(sp.integrate(x * sp.exp(-x), (x, 0, sp.oo)), 1)
igual(sp.integrate(sp.exp(x) * sp.sin(2 * x), (x, -sp.oo, 0)), sp.Rational(-2, 5))
igual(sp.integrate(1 / (3 + x**2), (x, 0, sp.oo)), sp.sqrt(3) * sp.pi / 6)
igual(sp.integrate(1 / sp.sqrt(1 - x**2), (x, 0, 1)), sp.pi / 2)

# =============================================================================
# Tema 7 — Sucesiones y series
# =============================================================================
igual(sp.summation((-2) ** n / 5 ** (n + 1), (n, 2, sp.oo)), sp.Rational(4, 175))
igual(sp.summation((-2) ** n / 5 ** (n + 1), (n, 0, sp.oo)), sp.Rational(1, 7))
igual(sp.summation(sp.integrate(x**-5, (x, n, n + 1)), (n, 1, sp.oo)), sp.Rational(1, 4))
igual(sp.limit(5 * n / (3 + 2 * n) - (2 + n) / (2 * n), n, sp.oo), 2)
igual(sp.limit(sp.sqrt(n * (n + 4)) - n, n, sp.oo), 2)
igual(2 * sp.summation(sp.Rational(3, 4) ** n, (n, 2, sp.oo)), sp.Rational(9, 2))
igual(sp.limit((n**3 + 3 * n**2 * sp.sqrt(n**6)) / (3 + 2 * n**5), n, sp.oo), sp.Rational(3, 2))
igual(sp.limit(3 * (sp.exp(n) * n) ** (1 / n) / (2 * sp.E), n, sp.oo), sp.Rational(3, 2))
igual(sp.limit(sp.factorial(2 * n + 1) / sp.factorial(2 * n + 3), n, sp.oo), 0)
igual(sp.summation((2 ** (n + 1) + 3 ** (n - 1)) / 5**n, (n, 0, sp.oo)), sp.Rational(25, 6))
igual(sp.summation(n / 3 ** (n - 1), (n, 1, sp.oo)), sp.Rational(9, 4))
SP = lambda m: ((3 * m**2 + m - 6) / (2 * m**2 - 2 * m + 1)) ** 2
igual(sp.limit(SP(n), n, sp.oo), sp.Rational(9, 4))
# Detalle del enunciado P · 3: con esa S_n, a_n = S_n − S_{n−1} < 0 desde n = 4
assert SP(4) - SP(3) < 0 and all(SP(m) - SP(m - 1) < 0 for m in range(4, 200))
assert all(2**m / math.factorial(m) <= 2 * (2 / 3) ** (m - 2) for m in range(2, 60))
igual(sp.limit(sp.sqrt(n / (n + 2)), n, sp.oo), 1)
igual(sp.summation(2 ** (n + 2) / 5 ** (n - 2), (n, 3, sp.oo)), sp.Rational(32, 3))
igual(sp.limit((1 + 2 * n**3) / (4 * n**3 - 1), n, sp.oo), sp.Rational(1, 2))
igual(sp.limit((3 + n**2) / (n**2 + 1) - sp.Rational(1, 2), n, sp.oo), sp.Rational(1, 2))
assert all((3 + m**2) / (m**2 + 1) - 0.5 <= 1.5 for m in range(1, 100))


# =============================================================================
# Tema 8 — Series de potencias (límite del cociente |a_{n+1}/a_n| sin la parte en x)
# =============================================================================
n_ = sp.symbols("n", positive=True, integer=True)


def razon(c):
    return sp.limit(sp.Abs(sp.simplify(c.subs(n_, n_ + 1) / c)), n_, sp.oo)


igual(razon(1 / ((2 * n_ + 1) * 3**n_)) * 3, 1)                 # R: |3x−2|/3
igual(razon(1 / ((n_ + 1) * 3**n_)) * 3, 1)                     # E3
igual(razon(1 / (n_ * 4**n_)), sp.Rational(1, 4))               # M con k = 4: x²/4
igual(razon(4 ** (n_ + 1) / (2 * n_ + 3)), 4)                   # E1: 4x²
kp = sp.symbols("k", positive=True)
igual(razon(2**n_ / (kp ** (2 * n_) * (n_ + 1) ** 2)), 2 / kp**2)  # E2: 2|x−4|/k²
igual(razon((sp.sqrt(n_) + 1) / (2 * n_**3 + 3)), 1)            # E4
igual(razon(2**n_ * (n_ - 1) / (n_**3 + n_)), 2)                # E5
igual(sp.limit((n_ - 1) / (n_**3 + n_) * n_**2, n_, sp.oo), 1)
igual(razon((sp.sqrt(n_) + 1) / (9**n_ * (n_ + 1))), sp.Rational(1, 9))  # E6
igual(razon(1 / (5**n_ * sp.cbrt(n_ + 1))), sp.Rational(1, 5))  # H
igual(razon(2**n_ / (7**n_ * sp.sqrt(n_ + 1))), sp.Rational(2, 7))  # V1
igual(razon(2**n_ / (n_ * 3**n_)), sp.Rational(2, 3))           # V3
igual(sp.limit(sp.cos(x) ** 2 / 2 / (-sp.cos(x)), x, sp.pi / 2), 0)  # E5: a = 0
# P · 4 y V1 · 5: los coeficientes
sP = sp.series(1 / (2 - 3 * x), x, 0, 6).removeO()
assert all(sP.coeff(x, j) == sp.Rational(3**j, 2 ** (j + 1)) for j in range(6))
sV = sp.series(1 / (4 + (2 * x) ** 2), x, 0, 10).removeO()
assert all(sV.coeff(x, 2 * j) == sp.Rational((-1) ** j, 4) for j in range(5))
igual(sp.Rational(1, 4 + 16), sp.Rational(1, 20))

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
VERDE_T = "#1b7a43"
ROJO = "#b03a2e"
GRIS = "0.55"
coma = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))


def ejes(ax, xlim, ylim, xlabel="$x$", ylabel="$y$"):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axhline(0, color="black", lw=0.8)
    if xlim[0] < 0 < xlim[1]:
        ax.axvline(0, color="black", lw=0.8)
    ax.grid(True, color="0.9", lw=0.6)
    ax.xaxis.set_major_formatter(coma)
    ax.yaxis.set_major_formatter(coma)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel, rotation=0)


def guardar(fig, nombre):
    pdf = OUT / f"{nombre}.pdf"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(pdf.with_suffix(".png"), bbox_inches="tight", dpi=150)
    plt.close(fig)
    print("ok:", pdf.name, "(+ .png)")


def fig1(w=5.4, h=3.2):
    return plt.subplots(figsize=(w, h))


def curva(ax, f, a, b, num=1500, **kw):
    xv = np.linspace(a, b, num)
    kw.setdefault("lw", 1.8)
    ax.plot(xv, f(xv), **kw)


def region(ax, techo, piso, a, b, color=VERDE, alpha=0.28, num=800):
    xv = np.linspace(a, b, num)
    top = techo(xv) if callable(techo) else np.full_like(xv, techo)
    bot = piso(xv) if callable(piso) else np.full_like(xv, piso)
    ax.fill_between(xv, bot, top, color=color, alpha=alpha, lw=0)


def punto(ax, px, py, texto=None, dx=0.0, dy=0.0, color="black", ms=5, fs=9):
    ax.plot(px, py, "o", color=color, ms=ms, zorder=6)
    if texto:
        ax.annotate(texto, (px, py), xytext=(px + dx, py + dy), fontsize=fs, color=color)


def vertical(ax, xv, texto=None, y=0.0, color=GRIS):
    ax.axvline(xv, color=color, ls=":", lw=1.1)
    if texto:
        ax.text(xv, y, texto, color=color, fontsize=8.5, ha="center",
                bbox=dict(fc="white", ec="none", pad=0.5))


def leyenda(ax, loc="best", fs=8.5):
    ax.legend(loc=loc, fontsize=fs, frameon=True, framealpha=0.9)


def taylor(nombre, f, P, lim, ylim, lf, lP, marcas=(), extra=None, size=(5.4, 3.2), loc="best"):
    fig, ax = fig1(*size)
    curva(ax, f, *lim, color=AZUL, label=lf)
    curva(ax, P, *lim, color=NARANJA, ls="--", label=lP)
    for (px, py, txt, dx, dy) in marcas:
        punto(ax, px, py, txt, dx, dy, color=VERDE_T)
    if extra:
        extra(ax)
    ejes(ax, lim, ylim)
    leyenda(ax, loc)
    guardar(fig, nombre)


def recta_num(nombre, a, b, cerr_a, cerr_b, etiquetas, notas, arriba, centro=None):
    """Intervalo de convergencia sobre la recta real; etiquetas: [(x, texto)]."""
    fig, ax = plt.subplots(figsize=(5.8, 1.55))
    L = b - a
    lo, hi = a - 0.45 * L, b + 0.45 * L
    ax.annotate("", xy=(hi, 0), xytext=(lo, 0), arrowprops=dict(arrowstyle="->", color="black", lw=0.8))
    ax.plot([a, b], [0, 0], color=VERDE, lw=4, solid_capstyle="butt")
    for xv, c in ((a, cerr_a), (b, cerr_b)):
        if c:
            ax.plot(xv, 0, "o", color=VERDE, ms=9, zorder=5)
        else:
            ax.plot(xv, 0, "o", mfc="white", mec=ROJO, mew=1.8, ms=9, zorder=5)
    for xv, txt in etiquetas:
        ax.plot([xv, xv], [-0.08, 0.08], color="black", lw=0.8)
        ax.text(xv, -0.42, txt, ha="center", fontsize=9.5)
    for xv, txt, ok in notas:
        ax.text(xv, -0.95, txt, ha="center", fontsize=8.3, color=VERDE_T if ok else ROJO)
    ax.text((a + b) / 2 if centro is None else centro, 0.32, arriba, ha="center", fontsize=8.5)
    for xv in (lo + 0.12 * L, hi - 0.12 * L):
        ax.text(xv, 0.32, "diverge", ha="center", fontsize=8.3, color=ROJO)
    ax.set_xlim(lo, hi)
    ax.set_ylim(-1.2, 0.7)
    ax.axis("off")
    guardar(fig, nombre)


def sumas(nombre, puntos_series, S, ylim, N, xlabel="$n$", size=(5.2, 2.8), loc="best"):
    fig, ax = fig1(*size)
    for (ns, vals, color, lab, mk) in puntos_series:
        ax.plot(ns, vals, mk, color=color, ms=4, lw=1.0, label=lab)
    for (sv, txt) in S:
        ax.axhline(sv, color=GRIS, ls=":", lw=1.2)
        ax.text(N * 0.98, sv, txt, color="0.3", fontsize=9, ha="right", va="bottom")
    ejes(ax, (0, N + 0.5), ylim, xlabel=xlabel, ylabel="")
    leyenda(ax, loc)
    guardar(fig, nombre)


# =============================================================================
# Figuras — Tema 1
# =============================================================================
taylor("fig_tay_e3", lambda v: v**2 * np.exp(v - 1) - 1, lambda v: 3 * (v - 1) + 3.5 * (v - 1) ** 2,
       (0.2, 1.8), (-1.5, 4.5), r"$f(x)=x^2e^{x-1}-1$", r"$P_2=3(x-1)+\frac{7}{2}(x-1)^2$",
       marcas=[(1, 0, r"$(1;\,0)$", 0.05, -0.6)],
       extra=lambda ax: curva(ax, lambda v: 6 * np.sqrt(v) + 4.25 * (v - 1) ** 2 - 6, 0.2, 1.8,
                              color=VERDE, lw=1.4, label=r"$g(x)=6\sqrt{x}+\frac{17}{4}(x-1)^2-6$"),
       loc="upper left")

taylor("fig_tay_e7", np.log, lambda v: (v - 1) - (v - 1) ** 2 / 2 + (v - 1) ** 3 / 3, (0.3, 2.3), (-1.4, 1.2),
       r"$\ln x$ (una $f$ con ese polinomio)", r"$P_3$ del enunciado",
       marcas=[(1, 0, "crece y es cóncava negativa", 0.1, -0.5)],
       extra=lambda ax: curva(ax, lambda v: v - 1, 0.3, 2.3, color=GRIS, lw=1.0, ls=":", label="tangente $y=x-1$"),
       loc="lower right")

taylor("fig_tay_h", lambda v: np.log(1 + v), lambda v: v - v**2 / 2 + v**3 / 3 - v**4 / 4, (-0.7, 1.4),
       (-1.4, 1.0), r"$\ln(1+x)$", r"$P_4(x)$", marcas=[(0.1, math.log(1.1), r"$x=0{,}1$: error $<2\cdot10^{-6}$", 0.1, -0.45)],
       loc="lower right")

taylor("fig_tay_p", lambda v: v * np.log(v), lambda v: (v - 1) + (v - 1) ** 2 / 2 - (v - 1) ** 3 / 6,
       (0.15, 2.0), (-0.6, 1.5), r"$x\ln x$", r"$P_3(x)$",
       marcas=[(0.5, 0.5 * math.log(0.5), r"$f(\frac{1}{2})\approx-0{,}347$", -0.3, 0.35),
               (0.5, -17 / 48, r"$P_3(\frac{1}{2})=-\frac{17}{48}$", 0.08, -0.25)], loc="upper left")

taylor("fig_tay_i", np.cos, lambda v: 1 - v**2 / 2 + v**4 / 24, (-3.2, 3.2), (-1.3, 1.6), r"$\cos x$",
       r"$1-\frac{x^2}{2}+\frac{x^4}{24}$",
       marcas=[(math.pi / 6, math.cos(math.pi / 6), r"$x=\frac{\pi}{6}$: error $<3{,}1\cdot10^{-5}$", 0.15, 0.25)],
       loc="lower center")


def _v2(ax):
    ax.axvspan(0, 1 / 3, color=VERDE, alpha=0.12, lw=0)
    ax.text(1 / 6, -0.35, r"$[0;\frac{1}{3}]$", ha="center", fontsize=9, color=VERDE_T)


taylor("fig_tay_v2", lambda v: 1 - np.sin(2 * v), lambda v: 1 - 2 * v + 4 / 3 * v**3, (-0.4, 1.2), (-0.6, 2.0),
       r"$1-\mathrm{sen}(2x)$", r"$1-2x+\frac{4}{3}x^3$",
       marcas=[(0.25, 25 / 48, r"$f(\frac{1}{4})\approx0{,}52$", 0.07, 0.25)], extra=_v2, loc="upper right")

taylor("fig_tay_v3", np.exp, lambda v: 1 + v + v**2 / 2 + v**3 / 6, (-1.5, 1.5), (-0.3, 4.6), r"$e^x$",
       r"$1+x+\frac{x^2}{2}+\frac{x^3}{6}$",
       marcas=[(1 / 3, math.exp(1 / 3), r"$\sqrt[3]{e}\approx1{,}395$", -0.9, 0.6)], loc="upper left")

# =============================================================================
# Figuras — Tema 2
# =============================================================================
fig, ax = fig1(5.6, 3.4)
curva(ax, lambda v: 9 - np.exp(6 * v**2 - 24), -2.25, 2.25, color=AZUL, label=r"$f(x)=9-e^{6x^2-24}$")
curva(ax, lambda v: np.exp(6 * v**2 - 24) * (6 * v**2 - 25) + 9, -2.25, 2.25, color=NARANJA, ls="--",
      label=r"$g(x)=e^{6x^2-24}(6x^2-25)+9$")
punto(ax, -2, 8, r"$(-2;\,8)$", 0.15, -2.5, color=VERDE_T)
punto(ax, 2, 8, r"$(2;\,8)$", -0.75, -2.5, color=VERDE_T)
ejes(ax, (-2.4, 2.4), (-2, 14))
leyenda(ax, "lower center")
guardar(fig, "fig_prim_m")

fig, ax = fig1(5.2, 3.0)
curva(ax, lambda v: 2 * np.sqrt(v) - 4 * np.arctan(np.sqrt(v) / 2) + 2, 0, 40, color=AZUL,
      label=r"$F(x)=2\sqrt{x}-4\,\mathrm{arctg}\frac{\sqrt{x}}{2}+2$")
punto(ax, 0, 2, r"$(0;\,2)$", 1.0, 0.5, color=VERDE_T)
ejes(ax, (-1, 40), (0, 10))
leyenda(ax, "upper left")
guardar(fig, "fig_prim_e1")

fig, ax = fig1(5.2, 3.0)
FE4n = sp.lambdify(x, FE4, "numpy")
curva(ax, FE4n, -0.66, 1.6, color=AZUL, label=r"$F(x)$, rama $x>-\frac{2}{3}$")
vertical(ax, -2 / 3, r"$x=-\frac{2}{3}$", 2.0)
punto(ax, 0, -1, r"$(0;\,-1)$", 0.1, -0.9, color=VERDE_T)
ejes(ax, (-0.9, 1.6), (-3, 3))
leyenda(ax, "upper left")
guardar(fig, "fig_prim_e4")

fig, ax = fig1(5.2, 3.0)
fE6n = sp.lambdify(x, fE6, "numpy")
curva(ax, fE6n, 0.03, 1.0, color=AZUL, label=r"$f(x)$, $x>0$")
punto(ax, 1 / 3, 1, r"$(\frac{1}{3};\,1)$", 0.04, 0.6, color=VERDE_T)
ejes(ax, (0, 1.0), (-1, 8))
leyenda(ax, "upper right")
guardar(fig, "fig_prim_e6")

fig, ax = fig1(5.0, 3.0)
region(ax, lambda v: np.arcsin(np.sqrt(v)), 0, 0, 1)
curva(ax, lambda v: np.arcsin(np.sqrt(v)), 0, 1, color=AZUL, label=r"$\mathrm{arcsen}\sqrt{x}$")
ax.text(0.62, 0.45, r"$A=\frac{\pi}{4}\approx0{,}785$", color=VERDE_T, fontsize=11)
ejes(ax, (-0.05, 1.1), (0, 1.75))
leyenda(ax, "upper left")
guardar(fig, "fig_prim_v2")

fig, ax = fig1(5.0, 2.8)
region(ax, lambda v: 1 / (v + np.sqrt(v)), 0, 1, 8)
curva(ax, lambda v: 1 / (v + np.sqrt(v)), 0.4, 9, color=AZUL, label=r"$\frac{1}{x+\sqrt{x}}$")
ax.text(3.2, 0.25, r"$2\ln\frac{1+2\sqrt{2}}{2}\approx1{,}30$", color=VERDE_T, fontsize=10)
ejes(ax, (0, 9), (0, 0.8))
leyenda(ax, "upper right")
guardar(fig, "fig_prim_v3")

# =============================================================================
# Figuras — Tema 3
# =============================================================================
fig, ax = fig1(5.2, 3.2)
xv = np.linspace(-XL + 0.004, XL - 0.004, 1200)
ax.plot(xv, 4 / (1 - 4 * np.log(xv**2 + 1)), color=AZUL, lw=1.8, label=r"$y=\frac{4}{1-4\ln(x^2+1)}$")
for s in (-1, 1):
    vertical(ax, s * XL, r"$\pm0{,}533$" if s > 0 else None, 35)
punto(ax, 0, 4, r"$(0;\,4)$", 0.04, 2.5, color=VERDE_T)
ejes(ax, (-0.75, 0.75), (0, 40))
leyenda(ax, "upper left")
guardar(fig, "fig_edo_r")

fig, ax = fig1(5.2, 3.0)
curva(ax, lambda v: 0.5 + 2.5 * np.exp(-2 * v), -0.6, 3, color=AZUL, label=r"$f(x)=\frac{1}{2}+\frac{5}{2}e^{-2x}$")
ax.axhline(0.5, color=GRIS, ls=":", lw=1.2)
ax.text(2.3, 0.62, r"$y=\frac{1}{2}$", color=GRIS)
punto(ax, 0, 3, r"$(0;\,3)$", 0.25, 0.3, color=VERDE_T)
ejes(ax, (-0.6, 3), (-0.3, 4.5))
leyenda(ax, "upper right")
guardar(fig, "fig_edo_m")

fig, ax = fig1(5.2, 3.0)
fE2n = sp.lambdify(x, fE2, "numpy")
curva(ax, fE2n, -4, 4, color=AZUL, label=r"$f(x)$")
curva(ax, lambda v: 1.5 * v + 2.5, -2.5, 2.5, color=NARANJA, lw=1.2, ls="--", label=r"$2y-3x=5$")
punto(ax, 0, 2.5, r"$(0;\,\frac{5}{2})$", 0.25, -1.4, color=VERDE_T)
ejes(ax, (-4, 4), (-4, 11))
leyenda(ax, "upper left")
guardar(fig, "fig_edo_e2")

fig, ax = fig1(5.2, 3.0)
fE5n = sp.lambdify(x, fE5, "numpy")
curva(ax, fE5n, 0.02, 5, color=AZUL, label=r"$f(x)=\frac{1}{2}x\ln^2x-x\ln x+x-1$")
ax.plot([0.4, 1.6], [0, 0], color=NARANJA, lw=2.0, label="tangente horizontal")
punto(ax, 1, 0, r"$(1;\,0)$", -0.2, 0.25, color=VERDE_T)
ejes(ax, (0, 5), (-1.2, 2.5))
leyenda(ax, "upper left")
guardar(fig, "fig_edo_e5")

fig, ax = fig1(5.2, 3.0)
for K, al in ((-0.6, 0.35), (0.3, 0.35), (1.0, 0.35)):
    curva(ax, lambda v, K=K: K * np.sqrt(v**2 + 9), -6, 6, color=GRIS, lw=0.9, alpha=al)
curva(ax, lambda v: 0.6 * np.sqrt(v**2 + 9), -6, 6, color=AZUL, label=r"$f(x)=\frac{3}{5}\sqrt{x^2+9}$ ($K=\frac{3}{5}$)")
punto(ax, 4, 3, r"$(4;\,3)$", 0.2, -0.9, color=VERDE_T)
ax.text(-5.8, -3.2, r"en gris, otras $y=K\sqrt{x^2+9}$", color=GRIS, fontsize=8.5)
ejes(ax, (-6, 6), (-4.5, 7.5))
leyenda(ax, "upper center")
guardar(fig, "fig_edo_e7")

fig, ax = fig1(5.2, 3.0)
yIn = sp.lambdify(x, yI, "numpy")
curva(ax, yIn, -1, 2.4, color=AZUL, label=r"$y=\frac{1}{2}x^3-\frac{1}{2}x^2+\frac{3}{2}x-\frac{5}{2}$")
curva(ax, lambda v: -1 + 2 * (v - 1), 0.3, 1.7, color=NARANJA, lw=1.2, ls="--", label="pendiente 2")
punto(ax, 1, -1, r"$(1;\,-1)$", 0.1, -1.0, color=VERDE_T)
ejes(ax, (-1, 2.4), (-6, 5))
leyenda(ax, "upper left")
guardar(fig, "fig_edo_i")

fig, ax = fig1(5.4, 3.0)
curva(ax, lambda v: 0.5 * np.log(4 - np.cos(v)) - np.log(2), -math.pi, math.pi, color=AZUL,
      label=r"esperada: $\ln\frac{\sqrt{4-\cos x}}{2}$")
curva(ax, lambda v: 0.5 * np.log((4 - np.cos(v)) / 3), -math.pi, math.pi, color=NARANJA, ls="--",
      label=r"con $f(0)=0$: $\frac{1}{2}\ln\frac{4-\cos x}{3}$")
punto(ax, math.pi / 2, 0, r"$f(\frac{\pi}{2})=0$", -0.3, -0.09, color=AZUL)
punto(ax, 0, math.log(math.sqrt(3) / 2), r"$f(0)\neq0$", 0.1, -0.05, color=ROJO)
ejes(ax, (-math.pi, math.pi), (-0.25, 0.35))
leyenda(ax, "upper center", fs=8)
guardar(fig, "fig_edo_v3")

# =============================================================================
# Figuras — Tema 4
# =============================================================================
fig, ax = fig1(5.2, 3.2)
region(ax, lambda v: 2 / (v + 1), lambda v: 2 - 2 * v, 0, 1)
curva(ax, lambda v: 2 / (v + 1), -0.6, 2.6, color=AZUL, label=r"$f(x)=\frac{2}{x+1}$")
curva(ax, lambda v: 2 - 2 * v, -0.6, 1.6, color=NARANJA, label=r"tangente $y=2-2x$")
vertical(ax, 1, r"$x=1$", 4.2)
punto(ax, 0, 2, r"$(0;\,2)$", -0.55, 0.3)
ax.text(0.55, 1.15, r"$2\ln2-1$", color=VERDE_T, fontsize=9.5)
ejes(ax, (-0.7, 2.6), (-1.5, 5))
leyenda(ax, "upper right")
guardar(fig, "fig_area_r")

fig, ax = fig1(4.8, 3.4)
region(ax, lambda v: v - v**2, lambda v: -2 * v, 0, 3)
curva(ax, lambda v: v - v**2, -0.6, 3.6, color=AZUL, label=r"$f(x)=x-x^2$")
curva(ax, lambda v: -2 * v, -0.6, 3.6, color=NARANJA, label=r"$g(x)=-2x$")
punto(ax, 3, -6, r"$(3;\,-6)$", 0.1, 0.6)
ax.text(1.0, -0.9, r"$A=\frac{9}{2}$", color=VERDE_T, fontsize=12, ha="center")
ejes(ax, (-0.6, 3.8), (-7.5, 1.5))
leyenda(ax, "lower left")
guardar(fig, "fig_area_m")

fig, ax = fig1(5.4, 3.2)
region(ax, lambda v: 7 - v, lambda v: (v + 3) / (2 * v - 3), 2, 6)
curva(ax, lambda v: (v + 3) / (2 * v - 3), 1.56, 9, color=AZUL, label=r"$f(x)=\frac{x+3}{2x-3}$")
curva(ax, lambda v: (v + 3) / (2 * v - 3), -3, 1.44, color=AZUL)
curva(ax, lambda v: 7 - v, -1, 8.5, color=NARANJA, label=r"$y=-x+7$")
vertical(ax, 1.5, r"$x=\frac{3}{2}$", -2.3)
punto(ax, 2, 5, r"$(2;\,5)$", 0.2, 0.3)
punto(ax, 6, 1, r"$(6;\,1)$", 0.2, 0.3)
ax.text(3.6, 2.4, r"$10-\frac{9}{4}\ln9$", color=VERDE_T, fontsize=9.5)
ejes(ax, (-1, 9), (-3, 8))
leyenda(ax, "upper right")
guardar(fig, "fig_area_e2")


def ln_normal(nombre, b, lab_b, ylim, txt, txt_xy):
    fig, ax = fig1(5.2, 3.2)
    region(ax, np.log, lambda v: 1 - v, 1, b)
    curva(ax, np.log, 0.05, b + 0.6, color=AZUL, label=r"$f(x)=\ln x$")
    curva(ax, lambda v: 1 - v, -0.5, b + 0.6, color=NARANJA, label=r"normal $y=1-x$")
    vertical(ax, b, lab_b, ylim[1] * 0.85)
    punto(ax, 1, 0, r"$(1;\,0)$", -0.6, 0.35 * ylim[1] / 3)
    ax.text(*txt_xy, txt, color=VERDE_T, fontsize=9.5)
    ejes(ax, (-0.5, b + 0.6), ylim)
    leyenda(ax, "lower left")
    guardar(fig, nombre)


ln_normal("fig_area_e3", math.e, r"$x=e$", (-2.5, 2.5), r"$\frac{e^2}{2}-e+\frac{3}{2}$", (1.75, 0.15))
ln_normal("fig_area_p", math.e**2, r"$x=e^2$", (-7.5, 3.2), r"$\frac{e^4}{2}+\frac{3}{2}$", (4.5, -1.6))

fig, ax = fig1(5.0, 3.4)
region(ax, lambda v: v**3, lambda v: v**2 + 2 * v, -1, 0, color=NARANJA)
region(ax, lambda v: v**2 + 2 * v, lambda v: v**3, 0, 2)
curva(ax, lambda v: v**3, -1.6, 2.3, color=AZUL, label=r"$f(x)=x^3$")
curva(ax, lambda v: v**2 + 2 * v, -2.4, 2.3, color=NARANJA, label=r"$g(x)=x^2+2x$")
ax.text(-1.45, 1.0, r"$\frac{5}{12}$", color="#8a5a00", fontsize=10)
ax.text(1.05, 3.6, r"$\frac{8}{3}$", color=VERDE_T, fontsize=10)
for px, py in ((-1, -1), (0, 0), (2, 8)):
    punto(ax, px, py)
ejes(ax, (-2.4, 2.4), (-2, 10))
leyenda(ax, "upper left")
guardar(fig, "fig_area_e4")

fig, ax = fig1(5.4, 3.0)
region(ax, lambda v: v / (v**2 + 1), lambda v: v / 2, 0, 1)
region(ax, lambda v: v / 2, lambda v: v / (v**2 + 1), -1, 0)
curva(ax, lambda v: v / (v**2 + 1), -3.2, 3.2, color=AZUL, label=r"$f(x)=\frac{x}{x^2+1}$")
curva(ax, lambda v: v / 2, -2, 2, color=NARANJA, label=r"$y=\frac{x}{2}$")
punto(ax, 1, 0.5, r"máx. $(1;\,\frac{1}{2})$", 0.15, 0.05)
punto(ax, -1, -0.5, r"mín. $(-1;\,-\frac{1}{2})$", -1.6, -0.25)
ax.text(1.4, -0.45, r"$A=\ln2-\frac{1}{2}$", color=VERDE_T, fontsize=10)
ejes(ax, (-3.2, 3.2), (-0.9, 0.9))
leyenda(ax, "upper left")
guardar(fig, "fig_area_e5")

fig, ax = fig1(5.0, 3.0)
region(ax, lambda v: 2 * v / (5 * v**2 + 1), 0, 0, 1)
curva(ax, lambda v: 2 * v / (5 * v**2 + 1), -0.3, 2.5, color=AZUL, label=r"$f(x)=\frac{2x}{5x^2+a}$, con $a=1$")
vertical(ax, 1, r"$x=\sqrt{a}$", 0.5)
ax.text(1.35, 0.32, r"$A=\frac{1}{5}\ln6$ para todo $a>0$", color=VERDE_T, fontsize=9.5)
ejes(ax, (-0.3, 2.5), (-0.1, 0.6))
leyenda(ax, "upper right")
guardar(fig, "fig_area_e6")

fig, ax = fig1(5.2, 3.4)
hn = lambda v: 1.5 / (v + 1) + 3.5
region(ax, hn, lambda v: 5 - 3 * v, 0, 1)
region(ax, hn, lambda v: 2 * v, 1, 2)
curva(ax, lambda v: np.exp(2 * (v - 1)) + 1, -0.5, 1.6, color=AZUL, lw=1.1, alpha=0.6, label=r"$f=e^{2(x-1)}+1$")
curva(ax, lambda v: np.exp(-3 * (v - 1)) + 1, 0.4, 2.8, color=AZUL, lw=1.1, ls="-.", alpha=0.6, label=r"$g=e^{-3(x-1)}+1$")
curva(ax, hn, -0.3, 2.8, color="black", lw=1.6, label=r"$y=\frac{3}{2(x+1)}+\frac{7}{2}$")
curva(ax, lambda v: 2 * v, -0.2, 2.8, color=NARANJA, lw=1.4, label=r"$y=2x$")
curva(ax, lambda v: 5 - 3 * v, -0.2, 2.0, color=NARANJA, lw=1.4, ls="--", label=r"$y=5-3x$")
for px, py, tx, dx, dy in ((1, 2, r"$P(1;\,2)$", 0.1, -0.6), (0, 5, r"$(0;\,5)$", 0.08, 0.25), (2, 4, r"$(2;\,4)$", 0.1, -0.5)):
    punto(ax, px, py, tx, dx, dy)
ax.text(0.85, 3.6, r"$\frac{3}{2}\ln3+\frac{1}{2}$", color=VERDE_T, fontsize=9.5)
ejes(ax, (-0.3, 2.8), (0, 7))
leyenda(ax, "upper right", fs=7.5)
guardar(fig, "fig_area_e7")

fig, ax = fig1(5.6, 2.8)
fh = lambda v: 2 * v / (v**2 + 1) ** 2
region(ax, fh, 0, -7, 7)
curva(ax, fh, -7, 7, color=AZUL, label=r"$y=\frac{2x}{(x^2+1)^2}$")
ax.text(1.4, 0.45, r"$A=2\cdot1=2$ (impropia)", color=VERDE_T, fontsize=9.5)
ejes(ax, (-7, 7), (-0.8, 0.8))
leyenda(ax, "upper left")
guardar(fig, "fig_area_h")

fig, ax = fig1(5.6, 2.9)
fi = lambda v: (v**2 - 1) / (v**2 + 1)
region(ax, 1, fi, -9, 9)
curva(ax, fi, -9, 9, color=AZUL, label=r"$g(x)=\frac{x^2-1}{x^2+1}$")
ax.axhline(1, color=NARANJA, lw=1.4, ls="--", label=r"asíntota $y=1$")
ax.text(2.0, 0.3, r"$A=2\pi$", color=VERDE_T, fontsize=11)
ejes(ax, (-9, 9), (-1.3, 1.5))
leyenda(ax, "lower left")
guardar(fig, "fig_area_i")

fig, ax = fig1(5.2, 3.4)
region(ax, lambda v: -v**2 + 4 * v + 8, lambda v: 4 * v - 8, -4, 4)
curva(ax, lambda v: -v**2 + 4 * v + 8, -5, 6, color=AZUL, label=r"$f(x)=-x^2+4x+8$")
curva(ax, lambda v: 4 * v - 8, -5, 6, color=NARANJA, label=r"$y=4x-8$")
curva(ax, lambda v: np.log(v**2 - 3), 1.75, 6, color=GRIS, lw=1.0, label=r"$\ln(x^2-3)$")
punto(ax, -4, -24, r"$(-4;\,-24)$", 0.3, -1)
punto(ax, 4, 8, r"$(4;\,8)$", 0.3, 1)
punto(ax, 2, 0, r"$(2;\,0)$", 0.3, -3)
ax.text(-1.6, 2, r"$A=\frac{256}{3}$", color=VERDE_T, fontsize=10)
ejes(ax, (-5, 6), (-30, 16))
leyenda(ax, "lower right")
guardar(fig, "fig_area_v1")

fig, ax = fig1(5.0, 3.0)
region(ax, lambda v: 1 - v**2, lambda v: np.maximum(1 - 4 * v**2, 0), -1, 1)
curva(ax, lambda v: 1 - v**2, -1.3, 1.3, color=AZUL, label=r"$C_1: y=1-x^2$")
curva(ax, lambda v: 1 - 4 * v**2, -0.7, 0.7, color=NARANJA, label=r"$C_2: y=1-4x^2$")
ax.text(0.55, 0.62, r"$A=\frac{2}{3}$", color=VERDE_T, fontsize=10)
ejes(ax, (-1.3, 1.3), (-0.6, 1.3))
leyenda(ax, "lower center")
guardar(fig, "fig_area_v2")

# =============================================================================
# Figuras — Tema 5
# =============================================================================


def cociente(nombre, q, lim, L, lq, lL, ylim, eps=1e-3):
    fig, ax = fig1(5.0, 2.8)
    xv = np.linspace(*lim, 801)
    xv = xv[np.abs(xv) > eps]
    ax.plot(xv, [q(v) for v in xv], color=AZUL, lw=1.8, label=lq)
    ax.axhline(L, color=GRIS, ls=":", lw=1.2)
    ax.plot(0, L, "o", mfc="white", mec=VERDE_T, mew=1.6, ms=7, zorder=6)
    ax.text(lim[1] * 0.95, L, lL, ha="right", va="bottom", color=VERDE_T, fontsize=9.5)
    ejes(ax, lim, ylim)
    leyenda(ax, "lower left" if L < 0 else "upper left")
    guardar(fig, nombre)


cociente("fig_tfc_e3", lambda v: (3 * v - np.exp(3 * v) + 1) / (v * np.sin(v)), (-0.6, 0.6), -4.5,
         r"$\frac{\int_0^{3x}(1-e^t)\,dt}{x\,\mathrm{sen}\,x}$", r"límite $-\frac{9}{2}$", (-9, 0))


def _int_sqrt(u):
    return 0.5 * (u * np.sqrt(1 + u**2) + np.arcsinh(u))


cociente("fig_tfc_p", lambda v: _int_sqrt(np.log(1 + v**2)) / (np.exp(v**2) - 1), (-1.5, 1.5), 1,
         r"$\frac{\int_0^{\ln(1+x^2)}\sqrt{1+t^2}\,dt}{e^{x^2}-1}$", "límite 1", (0, 1.4))
cociente("fig_tfc_v2", lambda v: qV2(float(v)), (-0.5, 0.5), -1,
         r"$\frac{1}{\mathrm{sen}\,x}\int_{x^2}^{x^2-x}e^{-t^3}\,dt$", r"límite $-1$", (-1.6, 0), eps=5e-3)

fig, ax = fig1(5.0, 3.0)
curva(ax, lambda v: 0.25 * np.log((v**4 + 1) / 2), -2, 2.2, color=AZUL,
      label=r"$F(x)=\int_{-1}^x\frac{t^3}{t^4+1}\,dt$")
curva(ax, lambda v: 0.5 * (v - 1), 0, 2.2, color=NARANJA, ls="--", label=r"$y=\frac{1}{2}(x-1)$")
punto(ax, 1, 0, r"$(1;\,0)$", 0.1, -0.35)
ejes(ax, (-2, 2.2), (-0.4, 0.8))
leyenda(ax, "upper center")
guardar(fig, "fig_tfc_e4")

fig, ax = fig1(5.2, 3.0)
c6 = 1 / math.sqrt(2)
FE6n = lambda v: c6 * (math.atan(4 / math.sqrt(2)) - np.arctan(v**2 / math.sqrt(2)))
curva(ax, FE6n, -3, 3, color=AZUL, label=r"$F(x)=\int_{x^2}^4\frac{dt}{t^2+2}$")
r4 = (2 / 3) ** 0.25
punto(ax, 0, float(FE6n(0)), "máx.", 0.1, 0.05, color=VERDE_T)
for s in (-1, 1):
    punto(ax, s * r4, float(FE6n(r4)), r"infl." if s > 0 else None, 0.12, 0.03, color=NARANJA)
ax.text(-2.9, -0.45, r"inflexiones en $\pm\sqrt[4]{2/3}\approx\pm0{,}90$", color=NARANJA, fontsize=8.5)
ejes(ax, (-3, 3), (-0.6, 1.0))
leyenda(ax, "upper right")
guardar(fig, "fig_tfc_e6")

taylor("fig_tfc_h", lambda v: v + np.exp(v**2 - 1) - np.exp(v - 1) + 1.5 * (v**4 - v**2),
       lambda v: 1 + 5 * (v - 1) + 10 * (v - 1) ** 2, (0.4, 1.5), (-1.5, 7),
       r"$F(x)=x+\int_x^{x^2}(e^{t-1}+3t)\,dt$", r"$1+5(x-1)+10(x-1)^2$",
       marcas=[(1, 1, r"$(1;\,1)$", -0.15, 0.6)], loc="upper left")

taylor("fig_tfc_p5d", lambda v: 3 * v**3 * np.log(v) - v**3 + 1,
       lambda v: 4.5 * (v - 1) ** 2 + 4.5 * (v - 1) ** 3, (0.4, 1.8), (-0.4, 4),
       r"$G(x)=\int_1^{x^3}\ln t\,dt$", r"$P_3=\frac{9}{2}(x-1)^2+\frac{9}{2}(x-1)^3$",
       extra=lambda ax: curva(ax, lambda v: 4.5 * (v - 1) ** 2 + 6 * (v - 1) ** 3, 0.4, 1.8, color=ROJO,
                              lw=1.2, ls=":", label=r"enunciado: $\ldots+6(x-1)^3$"),
       loc="upper left")

fig, ax = fig1(5.2, 3.0)
FIn = np.vectorize(lambda v: 3 + math.sqrt(math.pi) / 2 * math.erf(v))
curva(ax, FIn, -3, 3, color=AZUL, label=r"$F(x)=3-\int_x^0e^{-t^2}\,dt$")
punto(ax, 0, 3, r"inflexión $(0;\,3)$", 0.2, -0.35, color=VERDE_T)
ax.text(-2.8, 3.55, r"$F''>0$", color=GRIS)
ax.text(1.6, 2.35, r"$F''<0$", color=GRIS)
ejes(ax, (-3, 3), (1.8, 4.2))
leyenda(ax, "upper left")
guardar(fig, "fig_tfc_i")

# =============================================================================
# Figuras — Tema 6
# =============================================================================


def impropia(nombre, f, a, b, lim, ylim, lf, txt, txt_xy, color=VERDE, extra=None, loc="upper right"):
    fig, ax = fig1(5.0, 2.9)
    region(ax, f, 0, a, b, color=color)
    curva(ax, f, *lim, color=AZUL, label=lf)
    ax.text(*txt_xy, txt, color=VERDE_T if color == VERDE else "#8a5a00", fontsize=9.5)
    if extra:
        extra(ax)
    ejes(ax, (min(lim[0], a) - 0.02 * abs(lim[1] - lim[0]), lim[1]), ylim)
    leyenda(ax, loc)
    guardar(fig, nombre)


fig, ax = fig1(5.0, 2.9)
for p, col, lab in ((3, AZUL, r"$\frac{1}{x\ln^3x}$ (R)"), (2, NARANJA, r"$\frac{1}{x\ln^2x}$ (E5)")):
    curva(ax, lambda v, p=p: 1 / (v * np.log(v) ** p), 1.03, math.e, color=col, label=lab)
region(ax, lambda v: 1 / (v * np.log(v) ** 2), 0, 1.03, math.e, alpha=0.18)
vertical(ax, 1, r"$x=1$", 25)
vertical(ax, math.e, r"$x=e$", 25)
ax.text(1.6, 12, "las dos divergen", color=ROJO, fontsize=9.5)
ejes(ax, (0.9, 2.9), (0, 30))
leyenda(ax)
guardar(fig, "fig_imp_r")

impropia("fig_imp_e2", lambda v: v / (v**2 - 1) ** 2, 1.04, 2, (1.04, 2.5), (0, 30), r"$\frac{x}{(x^2-1)^2}$",
         "diverge", (1.5, 12), extra=lambda ax: vertical(ax, 1, r"$x=1$", 25))
impropia("fig_imp_e4", lambda v: np.log(v) / v, 0.02, 1, (0.02, 2.2), (-12, 1.5), r"$\frac{\ln x}{x}$",
         r"diverge ($-\infty$)", (0.4, -6), color=NARANJA, loc="lower right")
impropia("fig_imp_e6", lambda v: 1 / np.sqrt(5 - v), 0, 4.995, (0, 4.995), (0, 6), r"$\frac{1}{\sqrt{5-x}}$",
         r"$2\sqrt5\approx4{,}47$", (1.5, 1.4), extra=lambda ax: vertical(ax, 5, r"$x=5$", 5), loc="upper left")

fig, ax = fig1(5.0, 2.9)
region(ax, 0, np.log, 0.01, 1, color=NARANJA)
region(ax, np.log, 0, 1, math.e)
curva(ax, np.log, 0.01, 3.3, color=AZUL, label=r"$\ln x$")
vertical(ax, math.e, r"$x=r=e$", -2.5)
ax.text(0.2, -0.75, r"$-1$", color="#8a5a00", fontsize=10)
ax.text(2.0, 0.3, r"$+1$", color=VERDE_T, fontsize=10)
ejes(ax, (-0.1, 3.3), (-3.2, 1.5))
leyenda(ax, "upper left")
guardar(fig, "fig_imp_e7")

impropia("fig_imp_p", lambda v: v * np.exp(-v), 0, 12, (0, 12), (0, 0.45), r"$x\,e^{-x}$", r"$k=1$", (3, 0.2))
impropia("fig_imp_v1", lambda v: np.exp(v) * np.sin(2 * v), -9, 0, (-9, 1.2), (-0.6, 0.5),
         r"$e^x\,\mathrm{sen}(2x)$", r"$-\frac{2}{5}$", (-4.5, 0.2), loc="lower left")
impropia("fig_imp_v2", lambda v: 1 / (3 + v**2), 0, 14, (0, 14), (0, 0.4), r"$\frac{1}{3+x^2}$",
         r"$\frac{\sqrt3\,\pi}{6}\approx0{,}91$", (3, 0.15))
impropia("fig_imp_v3", lambda v: 1 / np.sqrt(1 - v**2), 0, 0.9995, (0, 0.9995), (0, 6), r"$\frac{1}{\sqrt{1-x^2}}$",
         r"$\frac{\pi}{2}$", (0.35, 0.5), extra=lambda ax: vertical(ax, 1, r"$x=1$", 5), loc="upper left")

# =============================================================================
# Figuras — Tema 7
# =============================================================================
N = 12
ns = np.arange(2, N + 1)
SR2 = np.cumsum([(-2) ** j / 5 ** (j + 1) for j in range(2, N + 1)])
SR0 = np.cumsum([(-2) ** j / 5 ** (j + 1) for j in range(0, N + 1)])[2:]
sumas("fig_ser_r", [(ns, SR2, AZUL, r"$S_N$ desde $n=2$", "o-"), (ns, SR0, NARANJA, r"$S_N$ desde $n=0$", "s--")],
      [(4 / 175, r"$\frac{4}{175}$"), (1 / 7, r"$\frac{1}{7}$")], (-0.01, 0.2), N, xlabel="$N$", loc="center right")

fig, ax = fig1(5.4, 3.0)
curva(ax, lambda v: v**-5.0, 0.85, 6, color=AZUL, label=r"$y=1/x^5$")
for j in range(1, 6):
    xj = np.linspace(j, j + 1, 100)
    ax.fill_between(xj, 0, xj**-5.0, color=(VERDE, NARANJA)[j % 2], alpha=0.35, lw=0)
    ax.text(j + 0.5, 0.06, f"$n={j}$", ha="center", fontsize=8.5)
ax.text(3.5, 0.55, r"$\sum_{n\ge1}\int_n^{n+1}=\int_1^\infty=\frac{1}{4}$", ha="center", fontsize=11)
ejes(ax, (0.8, 6), (0, 1.1))
leyenda(ax, "upper right")
guardar(fig, "fig_ser_m")

N = 30
ns = np.arange(1, N + 1)
sumas("fig_ser_e1", [(ns, 5 * ns / (3 + 2 * ns) - (2 + ns) / (2 * ns), AZUL, "cota inferior", "o-"),
                     (ns, np.sqrt(ns * (ns + 4)) - ns, NARANJA, "cota superior", "s-")],
      [(2, r"$a_n\to2\neq0$")], (0, 2.5), N, loc="lower right")
sumas("fig_ser_e5", [(ns, (ns**3 + 3 * ns**5) / (3 + 2 * ns**5.0), AZUL, "cota inferior", "o-"),
                     (ns, 1.5 * ns ** (1 / ns), NARANJA, "cota superior", "s-")],
      [(1.5, r"$\frac{a_{n+1}}{a_n}\to\frac{3}{2}>1$"), (1, "")], (0.6, 2.4), N, loc="upper right")
N = 15
ns = np.arange(0, N + 1)
sumas("fig_ser_e7", [(ns, np.cumsum((2.0 ** (ns + 1) + 3.0 ** (ns - 1)) / 5.0**ns), AZUL, "$S_N$", "o-")],
      [(25 / 6, r"$\frac{25}{6}$")], (0, 4.6), N, xlabel="$N$", loc="lower right")
ns = np.arange(1, N + 1)
sumas("fig_ser_h", [(ns, np.cumsum(ns / 3.0 ** (ns - 1)), AZUL, "$S_N$", "o-")],
      [(9 / 4, r"$\frac{9}{4}$")], (0, 2.6), N, xlabel="$N$", loc="lower right")
N = 25
ns = np.arange(1, N + 1)
Sn = np.array([float(SP(sp.Integer(m))) for m in ns])
an = np.diff(np.concatenate([[0.0], Sn]))
sumas("fig_ser_p", [(ns, Sn, AZUL, "$S_n$", "o-"), (ns, an, NARANJA, r"$a_n=S_n-S_{n-1}$", "s-")],
      [(9 / 4, r"$\frac{9}{4}$")], (-1.6, 4.3), N, loc="center right")
N = 20
ns = np.arange(1, N + 1)
sumas("fig_ser_i1", [(ns, [2**m / math.factorial(m) for m in ns], AZUL, r"$\frac{2^n}{n!}$", "o-"),
                     (ns[1:], 2 * (2 / 3) ** (ns[1:] - 2.0), NARANJA, r"$2\left(\frac{2}{3}\right)^{n-2}$", "s--")],
      [(0, "")], (-0.1, 2.6), N, loc="upper right")
N = 40
ns = np.arange(1, N + 1)
sumas("fig_ser_i4", [(ns, np.cumsum((-1.0) ** ns / np.sqrt(ns + 2)), AZUL, r"$\sum\frac{(-1)^n}{\sqrt{n+2}}$ (converge)", "o-"),
                     (ns, np.cumsum(1 / np.sqrt(ns + 2)), NARANJA, r"$\sum\frac{1}{\sqrt{n+2}}$ (diverge)", "s-")],
      [], (-1, 10), N, xlabel="$N$", loc="upper left")
N = 25
ns = np.arange(1, N + 1)
sumas("fig_ser_v2", [(ns, (1 + 2 * ns**3.0) / (4 * ns**3.0 - 1), AZUL, "cota inferior", "o-"),
                     (ns, (3 + ns**2.0) / (ns**2.0 + 1) - 0.5, NARANJA, "cota superior", "s-")],
      [(0.5, r"$s_n\to\frac{1}{2}$")], (0.3, 1.6), N, loc="upper right")

# =============================================================================
# Figuras — Tema 8
# =============================================================================
recta_num("fig_pot_r", -1 / 3, 5 / 3, True, False,
          [(-1 / 3, r"$-\frac{1}{3}$"), (2 / 3, r"$\frac{2}{3}$"), (5 / 3, r"$\frac{5}{3}$")],
          [(-1 / 3, "Leibniz: converge", True), (5 / 3, "armónica: diverge", False)], r"absoluta: $|3x-2|<3$")
recta_num("fig_pot_m", -2, 2, True, True, [(-2, "$-2$"), (0, "$0$"), (2, "$2$")],
          [(-2, "Leibniz", True), (2, "Leibniz", True)], r"absoluta: $|x|<2$")
recta_num("fig_pot_e1", -0.5, 0.5, True, True, [(-0.5, r"$-\frac{1}{2}$"), (0, "$0$"), (0.5, r"$\frac{1}{2}$")],
          [(-0.5, "Leibniz", True), (0.5, "Leibniz", True)], r"absoluta: $4x^2<1$")
recta_num("fig_pot_e2", 2, 6, True, True, [(2, "$2$"), (4, "$4$"), (6, "$6$")],
          [(2, r"$\sum\frac{1}{(n+1)^2}$", True), (6, "absoluta", True)], r"$|x-4|<2$")
recta_num("fig_pot_e4", 0, 2, True, True, [(0, "$0$"), (1, "$1$"), (2, "$2$")],
          [(0, r"como $\frac{1}{n^{5/2}}$", True), (2, "absoluta", True)], r"$|x-1|<1$")
recta_num("fig_pot_e5", -0.5, 0.5, True, True, [(-0.5, r"$-\frac{1}{2}$"), (0, "$a=0$"), (0.5, r"$\frac{1}{2}$")],
          [(-0.5, "absoluta", True), (0.5, r"como $\frac{1}{n^2}$ (clave: abierto)", True)], r"$2|x|<1$")
recta_num("fig_pot_e6", -3, 3, False, False, [(-3, "$-3$"), (0, "$0$"), (3, "$3$")],
          [(-3, r"como $\frac{1}{\sqrt n}$", False), (3, r"como $\frac{1}{\sqrt n}$", False)], r"$x^2<9$")
recta_num("fig_pot_h", -3, 7, True, False, [(-3, "$-3$"), (2, "$2$"), (7, "$7$")],
          [(-3, "Leibniz", True), (7, r"$p=\frac{1}{3}$: diverge", False)], r"$|x-2|<5$")
recta_num("fig_pot_v1", -4.5, 2.5, False, True, [(-4.5, r"$-\frac{9}{2}$"), (-1, "$-1$"), (2.5, r"$\frac{5}{2}$")],
          [(-4.5, r"$\sum\frac{1}{\sqrt{n+1}}$: diverge", False), (2.5, "condicional", True)], r"absoluta: $|x+1|<\frac{7}{2}$")
recta_num("fig_pot_v3", -0.5, 2.5, False, True, [(-0.5, r"$-\frac{1}{2}$"), (1, "$1$"), (2.5, r"$\frac{5}{2}$")],
          [(-0.5, r"$-\sum\frac{1}{n}$: diverge", False), (2.5, "condicional", True)], r"absoluta: $|x-1|<\frac{3}{2}$")

fig, ax = fig1(5.2, 3.0)
ax.axvspan(-2 / 3, 2 / 3, color=VERDE, alpha=0.12, lw=0)
curva(ax, lambda v: 1 / (2 - 3 * v), -1.2, 0.64, color=AZUL, label=r"$\frac{1}{2-3x}$")
for m, col, ls in ((3, NARANJA, "--"), (8, ROJO, ":")):
    curva(ax, lambda v, m=m: sum(3**j / 2 ** (j + 1) * v**j for j in range(m + 1)), -1.2, 0.95, color=col,
          lw=1.2, ls=ls, label=f"suma hasta $n={m}$")
for s in (-1, 1):
    vertical(ax, s * 2 / 3, r"$\pm\frac{2}{3}$" if s > 0 else None, 3.4)
ejes(ax, (-1.2, 0.95), (-1.5, 4))
leyenda(ax, "upper left")
guardar(fig, "fig_pot_p")

fig, ax = fig1(5.2, 3.0)
ax.axvspan(-1, 1, color=VERDE, alpha=0.12, lw=0)
curva(ax, lambda v: 1 / (4 + 4 * v**2), -2.5, 2.5, color=AZUL, label=r"$g(x)=\frac{1}{4+(2x)^2}$")
for m, col, ls in ((2, NARANJA, "--"), (5, ROJO, ":")):
    curva(ax, lambda v, m=m: sum((-1) ** j * v ** (2 * j) / 4 for j in range(m + 1)), -2.5, 2.5, color=col,
          lw=1.2, ls=ls, label=f"suma hasta $n={m}$")
punto(ax, 2, 1 / 20, r"$g(2)=\frac{1}{20}$", 0.05, 0.12, color=VERDE_T)
ejes(ax, (-2.5, 2.5), (-0.4, 0.6))
leyenda(ax, "upper left", fs=8)
guardar(fig, "fig_pot_v1b")
