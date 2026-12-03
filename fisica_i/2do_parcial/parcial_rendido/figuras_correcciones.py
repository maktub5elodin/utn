r"""Figuras de las correcciones del 2do parcial de Física I (rendido el 2/dic/2026).

Cuatro ejercicios reconstruidos de memoria: hidrostática (cilindro entre dos
líquidos), MAS, cuerpo rígido (polea doble que frena desde ω0 = 3 s⁻¹) y choque plástico
contra un bloque apoyado en un resorte, con rozamiento.

Cada resultado del documento se verifica con assert antes de dibujar.
Genera en ./figuras/ el PDF vectorial (documento) y el PNG (vista previa del .md).
Uso: python3 figuras_correcciones.py   (o `make` desde esta carpeta)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from figuras_comun import *  # noqa: E402,F403

OUT = salida(__file__)
G = 10.0

# --- Ej. 1: cilindro entre dos líquidos -------------------------------------
rho_c, rho_a = 934.0, 1000.0
f_a, f_x = 1 / 3, 2 / 3                       # fracciones de volumen en cada líquido
rho_x = (rho_c - f_a * rho_a) / f_x
assert np.isclose(rho_x, (3 * rho_c - rho_a) / 2) and np.isclose(rho_x, 901)
assert rho_x < rho_c < rho_a
assert np.isclose(f_a * rho_a + f_x * rho_x, rho_c)   # promedio ponderado

# --- Ej. 2: MAS ---------------------------------------------------------------
m2, T2, A2, x0_2 = 1.0, 1.5, 0.25, 0.25
w2 = 2 * np.pi / T2
f2 = 1 / T2
phi2 = np.arccos(x0_2 / A2)
k2 = m2 * w2 ** 2
vmax2 = A2 * w2
amax2 = A2 * w2 ** 2
E2_k = 0.5 * k2 * A2 ** 2
E2_v = 0.5 * m2 * vmax2 ** 2
assert np.isclose(f2, 2 / 3) and np.isclose(w2, 4 * np.pi / 3) and np.isclose(w2, 4.189, atol=5e-4)
assert np.isclose(phi2, 0)
assert np.isclose(vmax2, np.pi / 3) and np.isclose(vmax2, 1.047, atol=5e-4)
assert np.isclose(amax2, 4 * np.pi ** 2 / 9) and np.isclose(amax2, 4.386, atol=5e-4)
assert np.isclose(k2, 16 * np.pi ** 2 / 9) and np.isclose(k2, 17.55, atol=5e-3)
assert np.isclose(E2_k, E2_v) and np.isclose(E2_k, np.pi ** 2 / 18) and np.isclose(E2_k, 0.548, atol=5e-4)
# x(0) = A, v(0) = 0
assert np.isclose(A2 * np.cos(phi2), x0_2) and np.isclose(-A2 * w2 * np.sin(phi2), 0)

# --- Ej. 3: polea doble que frena desde omega0 = 3 hasta detenerse ------------
m1_3, m2_3, mu3 = 1.0, 20.0, 0.1
r3, R3, Mr3, MR3 = 0.2, 0.4, 30.0, 60.0       # chica (m1 cuelga), grande (m2 en el piso)
w0_3 = 3.0
I3 = 0.5 * Mr3 * r3 ** 2 + 0.5 * MR3 * R3 ** 2
v1_3, v2_3 = w0_3 * r3, w0_3 * R3
K3 = 0.5 * m1_3 * v1_3 ** 2 + 0.5 * m2_3 * v2_3 ** 2 + 0.5 * I3 * w0_3 ** 2
# energía: m1 g h - mu m2 g (R/r) h = 0 - K0
neto3 = m1_3 * G - mu3 * m2_3 * G * R3 / r3
h3 = -K3 / neto3
# Newton
gam3 = (m1_3 * G * r3 - mu3 * m2_3 * G * R3) / (I3 + m1_3 * r3 ** 2 + m2_3 * R3 ** 2)
th3 = -w0_3 ** 2 / (2 * gam3)
t3 = -w0_3 / gam3
T1_3 = m1_3 * (G - gam3 * r3)
T2_3 = m2_3 * (mu3 * G + gam3 * R3)
# en reposo: rozamiento estático necesario vs máximo
f_nec = m1_3 * G * r3 / R3
f_max = mu3 * m2_3 * G
# girando al revés (m1 sube): peso y rozamiento frenan
h3_sube = K3 / (m1_3 * G + mu3 * m2_3 * G * R3 / r3)
assert np.isclose(I3, 5.4) and np.isclose(v1_3, 0.6) and np.isclose(v2_3, 1.2)
assert np.isclose(K3, 38.88) and np.isclose(0.5 * I3 * w0_3 ** 2, 24.3)
assert np.isclose(neto3, -30) and np.isclose(h3, 1.296)
assert np.isclose(I3 + m1_3 * r3 ** 2 + m2_3 * R3 ** 2, 8.64)
assert np.isclose(gam3, -0.694, atol=5e-4) and np.isclose(th3, 6.48)
assert np.isclose(r3 * th3, h3) and np.isclose(th3 / (2 * np.pi), 1.03, atol=5e-3)
assert np.isclose(t3, 4.32) and np.isclose(2 * h3, 2.592)
assert np.isclose(T1_3, 10.14, atol=5e-3) and np.isclose(T2_3, 14.44, atol=5e-3)
assert np.isclose(T1_3 * r3 - T2_3 * R3, I3 * gam3) and np.isclose(I3 * gam3, -3.75)
assert np.isclose(f_nec, 5) and np.isclose(f_max, 20) and f_nec <= f_max
assert np.isclose(K3 / neto3, -1.296)                 # desde el reposo hasta omega = 3: h < 0, no arranca
assert np.isclose(h3_sube, 0.7776)

# --- Ej. 4: choque plástico + resorte con rozamiento --------------------------
m4, v4, M4, k4, mu4 = 0.1, 7.0, 0.9, 98.0, 0.25
vp4 = m4 * v4 / (m4 + M4)
K4 = 0.5 * (m4 + M4) * vp4 ** 2


def compresion(f, g=G):
    """Raíz positiva de 1/2 k x^2 + f x - K = 0."""
    return max(np.roots([0.5 * k4, f, -K4]).real)


f4 = mu4 * (m4 + M4) * G
x4 = compresion(f4)
x4_98 = compresion(mu4 * (m4 + M4) * 9.8)
x4_liso = compresion(0.0)
f4_mal = mu4 * m4 * G                          # error: normal de la partícula sola
x4_mal = compresion(f4_mal)
assert np.isclose(vp4, 0.7) and np.isclose(K4, 0.245)
assert np.isclose(f4, 2.5) and np.isclose(x4, 0.04966, atol=5e-6)
assert np.isclose(0.5 * k4 * x4 ** 2 + f4 * x4, K4)
assert np.isclose(x4_98, 0.05)                 # con g = 9,8 da exacto
assert np.isclose(x4_liso, 0.0707, atol=5e-5)
assert np.isclose(f4_mal, 0.25) and np.isclose(x4_mal, 0.0682, atol=5e-5)

# ============================== FIGURAS ======================================

# --- Figura 1 ---------------------------------------------------------------
C_LIQ_X = "#fdebd0"
fig, ax = lienzo(4.6, 3.2, (-0.3, 3.9), (-0.25, 2.75))
H_a, H_x = 1.0, 1.4
ax.add_patch(Rectangle((0, 0), 3.0, H_a, fc=C_LIQUIDO, ec="none", zorder=1))
ax.add_patch(Rectangle((0, H_a), 3.0, H_x, fc=C_LIQ_X, ec="none", zorder=1))
ax.plot([0, 0, 3.0, 3.0], [H_a + H_x + 0.25, 0, 0, H_a + H_x + 0.25], color="black", lw=1.2, zorder=2)
ax.plot([0, 3.0], [H_a, H_a], color="0.5", lw=0.6, ls="--", zorder=2)
L1 = 1.2                                       # altura del cilindro
y_base = H_a - L1 / 3
bloque(ax, (1.5, y_base + L1 / 2), 0.9, L1, color="#d7b98e", z=4)
ax.text(1.5, y_base + L1 / 2 + 0.12, "madera", ha="center", fontsize=8, zorder=5)
ax.text(1.5, y_base + L1 / 2 - 0.12, r"$934\ \mathrm{kg/m^3}$", ha="center", fontsize=8, zorder=5)
ax.text(0.15, 0.25, r"agua, $1000\ \mathrm{kg/m^3}$", fontsize=8, ha="left")
ax.text(0.15, H_a + H_x - 0.2, r"líquido $x$: $\rho_x = ?$", fontsize=8, ha="left")
cota(ax, (3.25, y_base), (3.25, H_a), r"$\tfrac{V}{3}$", off=(0.25, 0))
cota(ax, (3.25, H_a), (3.25, y_base + L1), r"$\tfrac{2V}{3}$", off=(0.3, 0))
ax.plot([1.95, 3.25], [y_base, y_base], color="0.6", lw=0.5, ls=":")
ax.plot([1.95, 3.25], [y_base + L1, y_base + L1], color="0.6", lw=0.5, ls=":")
guardar(fig, OUT, "ej1_cilindro")

# --- Figura 2: x(t), v(t), a(t) ----------------------------------------------
t = np.linspace(0, 2 * T2, 400)
fig, axs = plt.subplots(3, 1, figsize=(6.0, 4.6), sharex=True)
curvas = ((A2 * np.cos(w2 * t), r"$x$ (m)", A2, C_FUERZA, r"0{,}25"),
          (-A2 * w2 * np.sin(w2 * t), r"$v$ (m/s)", vmax2, C_VEL, r"\frac{\pi}{3}"),
          (-A2 * w2 ** 2 * np.cos(w2 * t), r"$a$ (m/s²)", amax2, C_ROCE, r"\frac{4\pi^2}{9}"))
for ax, (y, et, ymax, col, rot) in zip(axs, curvas):
    ax.plot(t, y, color=col, lw=1.6)
    ax.axhline(0, color="0.5", lw=0.6)
    ejes_grafico(ax, "", et)
    ax.set_yticks([-ymax, 0, ymax], [f"$-{rot}$", "$0$", f"${rot}$"])
for x_t in (0.375, 0.75, 1.125, 1.5, 2.25, 3.0):
    for ax in axs:
        ax.axvline(x_t, color="0.85", lw=0.5, zorder=0)
axs[-1].set_xlabel(r"$t$ (s)")
axs[-1].set_xticks([0, 0.375, 0.75, 1.125, 1.5, 2.25, 3.0])
axs[0].annotate("se suelta en reposo\n" r"$x = A$, $v = 0$", xy=(0, A2), xytext=(0.25, 0.12),
                fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
axs[1].annotate(r"$v_{\max} = \frac{\pi}{3}$ m/s" "\nal pasar por $x = 0$", xy=(1.125, vmax2),
                xytext=(1.45, 0.25), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.7))
fig.tight_layout()
guardar(fig, OUT, "ej2_mas")

# --- Figura 3: polea doble ----------------------------------------------------
fig, ax = lienzo(7.0, 4.6, (-1.15, 2.4), (-1.6, 0.85))
c = np.array([0.0, 0.0])
disco(ax, c, R3, color="0.90")
disco(ax, c, r3, color="0.75", z=5)
punto(ax, c)
ax.plot([0, R3 * np.cos(np.radians(-40))], [0, R3 * np.sin(np.radians(-40))], color="0.3", lw=0.8, zorder=6)
ax.text(0.33, -0.36, r"$R = 0{,}4$ m", fontsize=8, zorder=7)
ax.plot([0, 0], [0, r3], color="0.3", lw=0.8, zorder=6)
ax.text(0.03, 0.10, r"$r = 0{,}2$ m", fontsize=8, zorder=7)
ax.text(-1.1, 0.8, "polea chica ($r$): 30 kg\npolea grande ($R$): 60 kg\n"
        r"solidarias, $I = \tfrac{1}{2}MR^2$ c/u", fontsize=8, va="top")
ax.plot([-r3, -r3], [0, -0.95], color="black", lw=1.0, zorder=4.5)  # sobre la grande: sale de la chica
bloque(ax, (-r3, -1.1), 0.5, 0.3, r"$m_1 = 1$ kg")
ax.plot([0, 1.35], [R3, R3], color="black", lw=1.0, zorder=3)
bloque(ax, (1.65, R3), 0.6, 0.36, r"$m_2 = 20$ kg")
suelo(ax, 0.9, 2.3, y=R3 - 0.18)
ax.text(1.65, R3 - 0.36, r"$\mu = 0{,}1$", fontsize=8, color=C_ROCE, ha="center")
flecha(ax, (1.95, R3 - 0.18), (0.3, 0), C_ROCE, r"$f$", dx=0.08, dy=0.08)
ax.annotate("", xytext=(R3 * np.cos(np.radians(120)) * 1.25, R3 * np.sin(np.radians(120)) * 1.25),
            xy=(R3 * np.cos(np.radians(200)) * 1.25, R3 * np.sin(np.radians(200)) * 1.25),
            arrowprops=dict(arrowstyle="-|>", color=C_VEL, connectionstyle="arc3,rad=0.35", lw=1.2))
ax.text(-1.12, -0.05, r"$\omega_0 = 3\ \mathrm{s^{-1}}$" "\n" r"$\to 0$", color=C_VEL, fontsize=9, va="center")
cota(ax, (-0.65, -0.95), (-0.65, -1.45), r"$h = ?$", off=(-0.15, 0))
ax.text(-0.95, -1.55, "hasta detenerse", fontsize=8, color="0.25")
flecha(ax, (0.2, -0.95), (0, -0.3), C_VEL, r"$v_1 = \omega r$", dx=0.25, dy=0.1)
flecha(ax, (1.85, R3 + 0.27), (-0.4, 0), C_VEL, r"$v_2 = \omega R$", dx=-0.25, dy=0.0)
guardar(fig, OUT, "ej3_polea_doble")

# --- Figura 4: choque + resorte ----------------------------------------------
fig, ax = lienzo(6.0, 1.9, (-0.3, 5.0), (-0.35, 1.2))
suelo(ax, -0.2, 4.6)
pared(ax, 4.6, 0, 1.0, lado=1)
punto(ax, (0.3, 0.3), ms=6)
ax.text(0.15, 0.55, r"$m = 0{,}1$ kg", ha="center", fontsize=8)
flecha(ax, (0.45, 0.3), (0.55, 0), C_VEL, r"$v = 7$ m/s", dx=0.1, dy=0.22)
bloque(ax, (1.9, 0.3), 0.8, 0.6, r"$M = 0{,}9$ kg", fs=8)
resorte(ax, (2.3, 0.3), (4.6, 0.3), n=10, amp=0.1)
ax.text(3.4, 0.62, r"$k = 98$ N/m", ha="center", fontsize=8)
rayado_segmento(ax, (1.5, 0.0), (2.3, 0.0), n=6, largo=0.07, lado=-1)
ax.text(1.9, -0.25, r"$\mu = 0{,}25$", ha="center", fontsize=8, color=C_ROCE)
guardar(fig, OUT, "ej4_choque_resorte")
