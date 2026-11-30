r"""Figuras de la práctica a medida para el 2do parcial de Física I.

Ocho ejercicios, dos por tema del examen anunciado (cuatro ejercicios):
choque con resorte (1, 2), dinámica del cuerpo rígido (3, 4), movimiento
oscilatorio armónico (5, 6) e hidrostática (7, 8).

Cada resultado del documento se verifica con assert antes de dibujar.
Genera en ./figuras/ el PDF vectorial (documento) y el PNG (vista previa del .md).
Uso: python3 figuras_practica.py   (o `make` desde esta carpeta)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from figuras_comun import *  # noqa: E402,F403

OUT = salida(__file__)
G = 10.0
S37, C37 = 0.6, 0.8

# --- Ej. 1: choque plástico y compresión del resorte ------------------------
m1, v0, M1, k1, d1, mu1 = 0.2, 15.0, 1.3, 600.0, 0.25, 0.2
vp1 = m1 * v0 / (m1 + M1)
K_antes1 = 0.5 * m1 * v0 ** 2
K_desp1 = 0.5 * (m1 + M1) * vp1 ** 2
x1a = np.sqrt((m1 + M1) / k1) * vp1
f1 = mu1 * (m1 + M1) * G
x1b = max(np.roots([0.5 * k1, f1, f1 * d1 - K_desp1]).real)
assert np.isclose(vp1, 2) and np.isclose(K_antes1, 22.5) and np.isclose(K_desp1, 3)
assert np.isclose(x1a, 0.1) and np.isclose(f1, 3)
assert np.isclose(x1b, 0.0817, atol=1e-4)
assert np.isclose(f1 * (d1 + x1b) + 0.5 * k1 * x1b ** 2, K_desp1)

# --- Ej. 2: rampa y choque contra un bloque con resorte ----------------------
mA, mB, h2, k2 = 2.0, 4.0, 0.45, 1200.0
vA = np.sqrt(2 * G * h2)
vc2 = mA * vA / (mA + mB)
U2 = 0.5 * mA * vA ** 2 - 0.5 * (mA + mB) * vc2 ** 2
x2 = np.sqrt(2 * U2 / k2)
vA_f = (mA - mB) / (mA + mB) * vA            # al separarse (elástico)
vB_f = 2 * mA / (mA + mB) * vA
assert np.isclose(vA, 3) and np.isclose(vc2, 1) and np.isclose(U2, 6) and np.isclose(x2, 0.1)
assert np.isclose(vA_f, -1) and np.isclose(vB_f, 2)
assert np.isclose(mA * vA_f + mB * vB_f, mA * vA)
assert np.isclose(0.5 * mA * vA_f ** 2 + 0.5 * mB * vB_f ** 2, 0.5 * mA * vA ** 2)

# --- Ej. 3: polea maciza con eje fijo y bloque colgante ----------------------
M3, R3, m3, h3 = 4.0, 0.2, 2.0, 1.6
I3 = 0.5 * M3 * R3 ** 2
a3 = m3 * G / (m3 + I3 / R3 ** 2)
T3 = m3 * (G - a3)
gam3 = a3 / R3
v3 = np.sqrt(2 * a3 * h3)
w3 = v3 / R3
Feje3 = M3 * G + T3
assert np.isclose(I3, 0.08) and np.isclose(a3, 5) and np.isclose(T3, 10)
assert np.isclose(gam3, 25) and np.isclose(T3 * R3, I3 * gam3)
assert np.isclose(v3, 4) and np.isclose(w3, 20) and np.isclose(Feje3, 50)
assert np.isclose(m3 * G * h3, 0.5 * m3 * v3 ** 2 + 0.5 * I3 * w3 ** 2)   # energía

# --- Ej. 4: cilindro que baja rodando por un plano inclinado -----------------
m4, R4, d4 = 6.0, 0.1, 3.0
a4 = G * S37 / 1.5
f4 = 0.5 * m4 * a4
N4 = m4 * G * C37
mu4 = f4 / N4
gam4 = -a4 / R4
v4 = np.sqrt(2 * a4 * d4)
assert np.isclose(a4, 4) and np.isclose(f4, 12) and np.isclose(N4, 48) and np.isclose(mu4, 0.25)
assert np.isclose(gam4, -40) and np.isclose(m4 * G * S37 - f4, m4 * a4)
assert np.isclose(v4 ** 2, 24) and np.isclose(v4, 4.90, atol=5e-3)
assert np.isclose(m4 * G * d4 * S37, 0.75 * m4 * v4 ** 2)                   # energía

# --- Ej. 5: MAS horizontal con posición y velocidad iniciales ----------------
m5, k5, x05, v05 = 0.5, 50.0, 0.06, 0.8
w5 = np.sqrt(k5 / m5)
T5 = 2 * np.pi / w5
f5 = 1 / T5
A5 = np.sqrt(x05 ** 2 + (v05 / w5) ** 2)
phi5 = np.arctan2(-v05 / (A5 * w5), x05 / A5)
E5 = 0.5 * k5 * A5 ** 2
vmax5, amax5 = A5 * w5, A5 * w5 ** 2
v_med5 = w5 * np.sqrt(A5 ** 2 - (A5 / 2) ** 2)
assert np.isclose(w5, 10) and np.isclose(T5, 0.628, atol=5e-4) and np.isclose(f5, 1.59, atol=5e-3)
assert np.isclose(A5, 0.1) and np.isclose(phi5, -0.927, atol=5e-4)
assert np.isclose(np.degrees(phi5), -53.13, atol=5e-3)
assert np.isclose(A5 * np.cos(phi5), x05) and np.isclose(-A5 * w5 * np.sin(phi5), v05)
assert np.isclose(E5, 0.25) and np.isclose(vmax5, 1) and np.isclose(amax5, 10)
assert np.isclose(0.5 * k5 * (A5 / 2) ** 2, 0.0625) and np.isclose(v_med5, 0.866, atol=5e-4)
assert np.isclose(E5 - 0.5 * k5 * (A5 / 2) ** 2, 0.5 * m5 * v_med5 ** 2)

# --- Ej. 6: resorte vertical ------------------------------------------------
m6, xe6, A6 = 2.0, 0.05, 0.03
k6 = m6 * G / xe6
w6 = np.sqrt(k6 / m6)
T6 = 2 * np.pi / w6
vmax6, amax6 = A6 * w6, A6 * w6 ** 2
Fmax6, Fmin6 = k6 * (xe6 + A6), k6 * (xe6 - A6)
L6 = G / w6 ** 2
assert np.isclose(k6, 400) and np.isclose(w6, 14.14, atol=5e-3) and np.isclose(T6, 0.444, atol=5e-4)
assert np.isclose(vmax6, 0.424, atol=5e-4) and np.isclose(amax6, 6)
assert np.isclose(Fmax6, 32) and np.isclose(Fmin6, 8) and np.isclose(L6, xe6)

# --- Ej. 7: cubo que flota ---------------------------------------------------
RHO_A, P0 = 1000.0, 101300.0
a7, hs7 = 0.2, 0.12
V7 = a7 ** 3
rho7 = RHO_A * hs7 / a7
m7 = rho7 * V7
Bmax7 = RHO_A * G * V7
mc7 = (Bmax7 - m7 * G) / G
pman7 = RHO_A * G * hs7
assert np.isclose(V7, 0.008) and np.isclose(rho7, 600) and np.isclose(m7, 4.8)
assert np.isclose(Bmax7, 80) and np.isclose(mc7, 3.2)
assert np.isclose(pman7, 1200) and np.isclose(pman7 * a7 ** 2, m7 * G)      # p·A = B = w
assert np.isclose(P0 + pman7, 102500)

# --- Ej. 8: dinamómetro en aire, agua y otro líquido --------------------------
F_aire, F_agua, F_liq = 30.0, 20.0, 22.0
V8 = (F_aire - F_agua) / (RHO_A * G)
rho8 = F_aire / G / V8
rhoL8 = (F_aire - F_liq) / (G * V8)
assert np.isclose(V8, 1e-3) and np.isclose(rho8, 3000) and np.isclose(rhoL8, 800)

# --- Números de «Si cambian los datos» y de los controles ---------------------
assert np.isclose(np.sqrt(mA * vA ** 2 / k2), 0.1225, atol=5e-5)        # Ej. 2, B fijo
assert np.isclose(np.sqrt(2 * G * h3), 5.66, atol=5e-3)                 # Ej. 3, sin 1/2 I w^2
assert np.isclose(G * S37 / 1.4, 4.29, atol=5e-3) and np.isclose(G * S37 / 2, 3)   # Ej. 4
assert np.isclose(k6 * (0.07 - xe6), 8)                                 # Ej. 6, A = 7 cm
assert np.isclose((Fmax6 + Fmin6) / 2, m6 * G)                          # Ej. 6, control
assert np.isclose(F_aire - RHO_A * G * V8 / 2, 25)                      # Ej. 8, a medias
assert np.isclose((K_antes1 - K_desp1) / K_antes1, 0.867, atol=5e-4)    # Ej. 1, 87 %
assert np.isclose(0.5 * m5 * v05 ** 2 + 0.5 * k5 * x05 ** 2, E5)        # Ej. 5, control


# --- Figura 1 ---------------------------------------------------------------
fig, ax = lienzo(6.0, 1.6, (-0.15, 4.15), (-0.35, 0.8))
suelo(ax, 0, 4.0, 0, paso=0.1)
pared(ax, 4.0, 0, 0.55, lado=1, paso=0.1)
resorte(ax, (3.3, 0.18), (4.0, 0.18), n=7, amp=0.06)
disco(ax, (0.45, 0.12), 0.07, color="0.35")
ax.text(0.45, 0.32, r"$m$", ha="center")
flecha(ax, (0.6, 0.12), (0.45, 0), C_VEL, r"$v_0$", dy=0.14)
bloque(ax, (1.65, 0.2), 0.4, 0.4, r"$M$")
rayado_segmento(ax, (1.45, 0.0), (4.0, 0.0), n=22, largo=0.07, lado=-1)
cota(ax, (1.85, 0.6), (3.3, 0.6), r"$d$", off=(0, 0.1))
ax.plot([3.3, 3.3], [0.32, 0.66], color="0.5", lw=0.6, ls=":")
ax.plot([1.85, 1.85], [0.42, 0.66], color="0.5", lw=0.6, ls=":")
ax.text(3.65, 0.42, r"$k$", ha="center")
ax.text(2.6, -0.2, r"$\mu_k$ (solo en el inciso b)", color=C_ROCE, ha="center", fontsize=9)
guardar(fig, OUT, "ej1_choque_resorte")

# --- Figura 2 ---------------------------------------------------------------
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.1), gridspec_kw=dict(width_ratios=[1.25, 1]))
for a in axs:
    a.set_aspect("equal")
    a.axis("off")
ax = axs[0]
ax.set_xlim(-0.1, 3.3)
ax.set_ylim(-0.3, 1.45)
xs = np.linspace(0, 1.2, 60)
ys = 1.0 * (1 - xs / 1.2) ** 2
ax.plot(xs, ys, color=C_SUELO, lw=1.4)
suelo(ax, 1.2, 3.25, 0, paso=0.1)
bloque(ax, (0.12, 0.95), 0.22, 0.22, "A", ang=-35, fs=9)
cota(ax, (-0.05, 0), (-0.05, 0.84), r"$h$", off=(-0.12, 0))
bloque(ax, (2.6, 0.2), 0.4, 0.4, "B", fs=9)
resorte(ax, (1.9, 0.18), (2.4, 0.18), n=6, amp=0.06)
flecha(ax, (1.25, 0.15), (0.4, 0), C_VEL, r"$\vec v_A$", dy=0.15)
ax.text(1.6, 1.25, "antes del choque", ha="center", fontsize=9)
ax = axs[1]
ax.set_xlim(-0.1, 2.6)
ax.set_ylim(-0.3, 1.45)
suelo(ax, 0, 2.5, 0, paso=0.1)
bloque(ax, (0.55, 0.15), 0.3, 0.3, "A", fs=9)
resorte(ax, (0.7, 0.18), (1.1, 0.18), n=8, amp=0.06)
bloque(ax, (1.3, 0.2), 0.4, 0.4, "B", fs=9)
flecha(ax, (0.4, 0.55), (0.4, 0), C_VEL, r"$v$", dx=0.12)
flecha(ax, (1.1, 0.7), (0.4, 0), C_VEL, r"$v$", dx=0.12)
ax.text(1.2, 1.25, "máxima compresión:\nmisma velocidad", ha="center", va="center", fontsize=9)
guardar(fig, OUT, "ej2_rampa_resorte")

# --- Figura 3 ---------------------------------------------------------------
fig, ax = lienzo(3.6, 3.3, (-0.9, 1.4), (-1.9, 0.75))
ax.plot([-0.6, 0.0], [0.62, 0.62], color=C_SUELO, lw=1.4)
for xx in np.arange(-0.56, 0.0, 0.08):
    ax.plot([xx, xx + 0.07], [0.62, 0.69], color=C_SUELO, lw=0.6)
ax.plot([-0.3, 0], [0.62, 0], color="0.4", lw=2.0)
disco(ax, (0, 0), 0.4)
punto(ax, (0, 0), "O", dx=-0.12, dy=0.12)
cota(ax, (0, 0), (-0.4 * 0.7071, -0.4 * 0.7071), r"$R$", off=(-0.13, 0.05))
ax.plot([0.4, 0.4], [0, -1.15], color=C_TENSION, lw=1.0)
bloque(ax, (0.4, -1.35), 0.4, 0.4, r"$m$")
flecha(ax, (0.4, -1.15), (0, 0.45), C_TENSION, r"$\vec T$", dx=0.17)
flecha(ax, (0.4, 0.0), (0, -0.45), C_TENSION, r"$\vec T$", dx=0.17, dy=0.05)
flecha(ax, (0.4, -1.35), (0, -0.5), C_PESO, r"$\vec w$", dx=0.2)
ax.annotate("", xy=(0.05, 0.53), xytext=(-0.45, 0.25),
            arrowprops=dict(arrowstyle="-|>", color=C_VEL, lw=1.0,
                            connectionstyle="arc3,rad=-0.35", mutation_scale=10))
ax.text(-0.55, 0.42, r"$\omega$", color=C_VEL, ha="center")
flecha(ax, (0.95, -1.1), (0, -0.45), C_VEL, r"$\vec a$", dx=0.15)
ax.text(-0.42, -0.42, r"$M$", ha="center")
guardar(fig, OUT, "ej3_polea_bloque")

# --- Figura 4 ---------------------------------------------------------------
ang = np.radians(37)
L = 3.4
fig, ax = lienzo(5.2, 3.0, (-0.3, 3.5), (-0.55, 2.35))
top = np.array([0.0, L * np.sin(ang)])
base = np.array([L * np.cos(ang), 0.0])
ax.add_patch(Polygon([[0, 0], base, top], closed=True, fc="0.93", ec=C_SUELO, lw=1.4, zorder=1))
suelo(ax, -0.2, 3.4, 0, paso=0.1)
arco_angulo(ax, base, 0.45, 180 - 37, 180, r"$37°$", rt=0.7)
t_hat = np.array([np.cos(ang), -np.sin(ang)])     # a lo largo del plano, hacia abajo
n_hat = np.array([np.sin(ang), np.cos(ang)])      # normal saliente
r = 0.32
pc = top + 1.2 * t_hat
c = pc + r * n_hat
disco(ax, c, r)
punto(ax, c, ms=2.5)
flecha(ax, c, (0, -0.75), C_PESO, r"$\vec w$", dx=0.17)
flecha(ax, pc, 0.7 * n_hat, C_NORMAL, r"$\vec N$", dx=0.1, dy=0.08)
flecha(ax, pc, -0.55 * t_hat, C_ROCE, r"$\vec f$", dx=-0.05, dy=0.14)
ejes(ax, c + 0.95 * t_hat + 0.55 * n_hat, 0.45, ang=-37, etiquetas=("$x$", "$y$"))
ax.annotate("", xy=c + 0.48 * np.array([np.cos(-0.6), np.sin(-0.6)]),
            xytext=c + 0.48 * np.array([np.cos(0.9), np.sin(0.9)]),
            arrowprops=dict(arrowstyle="-|>", color=C_VEL, lw=1.0,
                            connectionstyle="arc3,rad=-0.4", mutation_scale=10))
ax.text(c[0] + 0.62, c[1] + 0.12, r"$\omega$", color=C_VEL)
punto(ax, pc, "P", dx=-0.12, dy=-0.12, ms=2)
guardar(fig, OUT, "ej4_cilindro_plano")

# --- Figura 5 ---------------------------------------------------------------
t = np.linspace(0, 1.3, 600)
x = A5 * np.cos(w5 * t + phi5)
fig, ax = plt.subplots(figsize=(6.0, 2.4))
ax.plot(t, 100 * x, color=C_VEL, lw=1.6)
ax.axhline(100 * A5, color="0.5", lw=0.7, ls="--")
ax.axhline(-100 * A5, color="0.5", lw=0.7, ls="--")
ax.axhline(0, color="0.3", lw=0.7)
ax.plot([0], [100 * x05], "o", color="black", ms=4)
ax.text(0.02, 100 * x05 - 2.2, r"$x_0$", ha="left", va="center", fontsize=9)
ax.text(1.31, 100 * A5, r"$A$", va="center")
ax.text(1.31, -100 * A5, r"$-A$", va="center")
ax.annotate("", xy=(T5 + (-phi5) / w5, 11.5), xytext=((-phi5) / w5, 11.5),
            arrowprops=dict(arrowstyle="<|-|>", color="0.25", lw=0.8, mutation_scale=7))
ax.text((-phi5) / w5 + T5 / 2, 13, r"$T = 0{,}628$ s", ha="center", fontsize=9)
ax.set_ylim(-12, 15)
ax.set_xlim(0, 1.3)
ejes_grafico(ax, r"$t$ (s)", r"$x$ (cm)")
guardar(fig, OUT, "ej5_x_t")

# --- Figura 6 ---------------------------------------------------------------
fig, ax = lienzo(5.6, 3.6, (-0.4, 4.3), (-2.6, 0.45))
techo_y = 0.0
for xc, (estir, rot) in zip((0.4, 1.9, 3.4), ((0.0, "longitud\nnatural"),
                                              (xe6, "equilibrio"),
                                              (xe6 + A6, "punto más bajo\n($t = 0$)"))):
    ax.plot([xc - 0.4, xc + 0.4], [techo_y, techo_y], color=C_SUELO, lw=1.4)
    for xx in np.arange(xc - 0.36, xc + 0.4, 0.08):
        ax.plot([xx, xx + 0.07], [techo_y, techo_y + 0.07], color=C_SUELO, lw=0.6)
    largo = 0.9 + estir * 10
    resorte(ax, (xc, techo_y), (xc, -largo), n=8, amp=0.08)
    if estir:
        bloque(ax, (xc, -largo - 0.2), 0.4, 0.4, r"$m$")
    ax.text(xc, -2.42, rot, ha="center", va="center", fontsize=9)
y_nat, y_eq, y_bajo = -0.9, -0.9 - xe6 * 10, -0.9 - (xe6 + A6) * 10
for yy in (y_nat, y_eq):
    ax.plot([0.4, 4.0], [yy, yy], color="0.6", lw=0.6, ls=":")
cota(ax, (1.25, y_nat), (1.25, y_eq), r"$x_e$", off=(0.17, 0))
cota(ax, (2.75, y_eq), (2.75, y_bajo), r"$A$", off=(-0.17, 0))
flecha(ax, (4.0, y_eq), (0, 0.4), "0.3", r"$y$", dy=0.08)
punto(ax, (4.0, y_eq), "0", dx=0.13, ms=2)
guardar(fig, OUT, "ej6_resorte_vertical")

# --- Figura 7 ---------------------------------------------------------------
fig, ax = lienzo(4.6, 2.9, (-0.2, 3.3), (-0.25, 2.0))
ax.add_patch(Rectangle((0, 0), 3.0, 1.5, fc=C_LIQUIDO, ec="none", zorder=1))
ax.plot([0, 0, 3.0, 3.0], [1.9, 0, 0, 1.9], color=C_SUELO, lw=1.4)
lado = 0.8
hs = lado * hs7 / a7
y0 = 1.5 - hs
bloque(ax, (1.5, y0 + lado / 2), lado, lado, z=4)
ax.text(1.5, y0 + lado - 0.12, "madera", ha="center", fontsize=8, zorder=6)
for xx in np.linspace(1.18, 1.82, 5):
    flecha(ax, (xx, y0 - 0.3), (0, 0.27), C_EMPUJE, lw=1.0)
ax.text(1.5, y0 - 0.42, r"$p_{\text{fondo}} = p_0 + \rho_a g\,h_s$", ha="center", color=C_EMPUJE, fontsize=9)
cota(ax, (2.05, y0), (2.05, 1.5), r"$h_s$", off=(0.17, 0))
cota(ax, (0.95, y0), (0.95, y0 + lado), r"$a$", off=(-0.15, 0))
ax.text(2.7, 1.6, r"$p_0$", ha="center", fontsize=9)
guardar(fig, OUT, "ej7_cubo_flota")

# --- Figura 8 ---------------------------------------------------------------
fig, ax = lienzo(6.0, 2.6, (-0.2, 5.3), (-0.2, 2.3))
for xc, lectura, liquido, rot in ((0.7, "30 N", None, "en el aire"),
                                  (2.55, "20 N", C_LIQUIDO, "en agua"),
                                  (4.4, "22 N", "#fdebd0", "en el líquido")):
    ax.add_patch(Rectangle((xc - 0.22, 1.75), 0.44, 0.45, fc="white", ec="black", lw=0.9, zorder=4))
    ax.text(xc, 1.97, lectura, ha="center", va="center", fontsize=8, zorder=5)
    ax.plot([xc, xc], [1.75, 0.95], color=C_TENSION, lw=1.0)
    if liquido:
        ax.add_patch(Rectangle((xc - 0.6, 0.1), 1.2, 1.1, fc=liquido, ec="none", zorder=1))
        ax.plot([xc - 0.6, xc - 0.6, xc + 0.6, xc + 0.6], [1.4, 0.1, 0.1, 1.4], color=C_SUELO, lw=1.2)
    bloque(ax, (xc, 0.75), 0.36, 0.4, z=4)
    ax.text(xc, -0.08, rot, ha="center", fontsize=9)
guardar(fig, OUT, "ej8_dinamometro")
