r"""Figuras de la segunda práctica a medida para el 2do parcial de Física I.

Ocho ejercicios, dos por tema del examen anunciado (cuatro ejercicios), con la
información nueva de la cátedra: choque plástico contra un bloque apoyado en un
resorte (1, 2; el 1 es Vella R1 = integrador 6), rodadura sin resbalar (3, 4;
integrador 21 y 20), MAS (5, 6) e hidrostática (7, 8; integrador 48 y 49).

Cada resultado del documento se verifica con assert antes de dibujar.
Genera en ./figuras/ el PDF vectorial (documento) y el PNG (vista previa del .md).
Uso: python3 figuras_practica_2.py   (o `make` desde esta carpeta)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from figuras_comun import *  # noqa: E402,F403

OUT = salida(__file__)
G = 10.0
RHO_A = 1000.0

# --- Ej. 1: partícula que se incrusta en un bloque apoyado en un resorte -----
m1, v1, M1, k1, mu1 = 0.1, 7.0, 0.9, 98.0, 0.25
vp1 = m1 * v1 / (m1 + M1)
Ka1, Kd1 = 0.5 * m1 * v1 ** 2, 0.5 * (m1 + M1) * vp1 ** 2
f1 = mu1 * (m1 + M1) * G
x1 = max(np.roots([0.5 * k1, f1, -Kd1]).real)
x1_liso = vp1 * np.sqrt((m1 + M1) / k1)
x1_mal = v1 * np.sqrt(m1 / k1)                    # error: energía de la partícula sola
assert np.isclose(vp1, 0.7) and np.isclose(Ka1, 2.45) and np.isclose(Kd1, 0.245)
assert np.isclose(Ka1 - Kd1, 2.205) and np.isclose((Ka1 - Kd1) / Ka1, 0.9)
assert np.isclose(f1, 2.5) and np.isclose(x1, 0.0497, atol=5e-5)
assert np.isclose(-f1 * x1, 0.5 * k1 * x1 ** 2 - Kd1)
assert np.isclose(x1_liso, 0.0707, atol=5e-5) and np.isclose(x1_mal, 0.2236, atol=5e-5)
assert np.isclose(f1 * x1, 0.124, atol=5e-4) and np.isclose(0.5 * k1 * x1 ** 2, 0.121, atol=5e-4)

# --- Ej. 2: el mismo choque al revés: de la compresión a la velocidad --------
m2, M2, k2, mu2, x2 = 0.02, 1.98, 1600.0, 0.5, 0.1
U2 = 0.5 * k2 * x2 ** 2
W2 = mu2 * (m2 + M2) * G * x2
Kd2 = U2 + W2
vp2 = np.sqrt(2 * Kd2 / (m2 + M2))
v2 = (m2 + M2) / m2 * vp2
Ka2 = 0.5 * m2 * v2 ** 2
v2_mal = np.sqrt(2 * Kd2 / m2)
x2_liso = np.sqrt(2 * Kd2 / k2)
assert np.isclose(U2, 8) and np.isclose(W2, 1) and np.isclose(Kd2, 9)
assert np.isclose(vp2, 3) and np.isclose(v2, 300) and np.isclose(Ka2, 900)
assert np.isclose(Kd2 / Ka2, 0.01) and np.isclose(v2_mal, 30)
assert np.isclose(x2_liso, 0.106, atol=5e-4)

# --- Ej. 3: ángulo máximo para que la esfera ruede sin resbalar (int. 21) ----
c3, mu3 = 0.4, 0.2
th3 = np.degrees(np.arctan((1 + c3) / c3 * mu3))
assert np.isclose((1 + c3) / c3, 3.5) and np.isclose(th3, 34.99, atol=5e-3)
# con el ángulo límite: f necesaria = mu_s N
t = np.radians(th3)
a3 = G * np.sin(t) / (1 + c3)
f3_m = G * np.sin(t) - a3                          # f / m
assert np.isclose(f3_m, mu3 * G * np.cos(t)) and np.isclose(f3_m, 2 / 7 * G * np.sin(t))
assert np.isclose(a3, 4.10, atol=5e-3)

# --- Ej. 4: esfera y aro por el mismo plano (integrador 20) + cilindro -------
th4, mu4, L4 = np.radians(30), 0.3, 5.0
cuerpos4 = {"esfera maciza": 0.4, "cilindro macizo": 0.5, "aro": 1.0}
a4 = {n: G * np.sin(th4) / (1 + c) for n, c in cuerpos4.items()}
t4 = {n: np.sqrt(2 * L4 / a4[n]) for n in cuerpos4}
nec4 = {n: c / (1 + c) * np.tan(th4) for n, c in cuerpos4.items()}
assert np.isclose(a4["esfera maciza"], 3.57, atol=5e-3) and np.isclose(a4["aro"], 2.5)
assert np.isclose(a4["cilindro macizo"], 3.33, atol=5e-3)
assert np.isclose(t4["esfera maciza"], 1.67, atol=5e-3) and np.isclose(t4["aro"], 2.0)
assert np.isclose(t4["cilindro macizo"], 1.73, atol=5e-3)
assert np.isclose(nec4["esfera maciza"], 0.165, atol=5e-4)
assert np.isclose(nec4["cilindro macizo"], 0.192, atol=5e-4)
assert np.isclose(nec4["aro"], 0.289, atol=5e-4)
assert all(v <= mu4 for v in nec4.values())
th4_todos = np.degrees(np.arctan(2 * mu4))          # lo limita el aro (c = 1)
assert np.isclose(th4_todos, 30.96, atol=5e-3)
# por unidad de masa (m = 1 kg): rozamiento necesario y tope del aro
assert np.isclose(0.5 * G * np.sin(th4), 2.5) and np.isclose(mu4 * G * np.cos(th4), 2.598, atol=5e-4)
assert np.isclose(G * np.sin(th4) * 5, 25) and np.isclose(np.sqrt(2 * G * 2.5 / 1.4), 5.98, atol=5e-3)
assert np.isclose(np.sqrt(2 * G * 2.5 / 2), 5.0)
assert np.isclose(np.degrees(np.arctan(2 * 0.2)), 21.80, atol=5e-3)    # «si cambian»: mu_s = 0,2
assert np.isclose(np.degrees(np.arctan(3.5 * mu4)), 46.4, atol=0.05)      # esfera con 0,3
assert np.isclose(np.degrees(np.arctan(3 * mu4)), 42.0, atol=0.05)        # cilindro con 0,3
assert [round(c / (1 + c), 2) for c in cuerpos4.values()] == [0.29, 0.33, 0.5]
assert np.isclose(np.sqrt(2 * G * 2.5), 7.07, atol=5e-3)
assert np.isclose(m1 / (m1 + M1), Kd1 / Ka1) and np.isclose(m2 / (m2 + M2), Kd2 / Ka2)

# --- Ej. 5: MAS a partir del período y la fuerza máxima ----------------------
m5, T5, Fmax5 = 0.25, np.pi / 10, 5.0
w5 = 2 * np.pi / T5
k5 = m5 * w5 ** 2
A5 = Fmax5 / k5
E5 = 0.5 * k5 * A5 ** 2
vmax5, amax5 = A5 * w5, A5 * w5 ** 2
U5 = 0.5 * k5 * (A5 / 4) ** 2
x_igual5 = A5 / np.sqrt(2)
assert np.isclose(w5, 20) and np.isclose(k5, 100) and np.isclose(A5, 0.05)
assert np.isclose(E5, 0.125) and np.isclose(vmax5, 1) and np.isclose(amax5, 20)
assert np.isclose(amax5, Fmax5 / m5) and np.isclose(T5, 0.314, atol=5e-4)
assert np.isclose(U5 / E5, 1 / 16) and np.isclose(U5, 0.0078, atol=5e-5)
assert np.isclose(E5 - U5, 0.1172, atol=5e-5)
assert np.isclose(w5 * np.sqrt(A5 ** 2 - (A5 / 4) ** 2), 0.968, atol=5e-4)
assert np.isclose(x_igual5, 0.0354, atol=5e-5)
assert np.isclose(0.5 * k5 * x_igual5 ** 2, E5 / 2)

# --- Ej. 6: resorte vertical: lo que dice el período solo ---------------------
T6, m6, l06 = np.pi / 5, 1.0, 0.30
w6 = 2 * np.pi / T6
xe6 = G / w6 ** 2
k6 = m6 * w6 ** 2
A6 = xe6                                           # se lo suelta desde la longitud natural
vmax6, amax6 = A6 * w6, A6 * w6 ** 2
Fmax6, Fmin6 = k6 * (xe6 + A6), k6 * (xe6 - A6)
assert np.isclose(w6, 10) and np.isclose(xe6, 0.1) and np.isclose(k6, 100)
assert np.isclose(k6 * xe6, m6 * G) and np.isclose(T6, 0.628, atol=5e-4)
assert np.isclose(l06 + xe6, 0.40) and np.isclose(l06 + xe6 + A6, 0.50)
assert np.isclose(vmax6, 1) and np.isclose(amax6, G)
assert np.isclose(Fmax6, 20) and np.isclose(Fmin6, 0) and np.isclose(Fmax6, 2 * m6 * G)
assert np.isclose(G * 0.5 ** 2 / (4 * np.pi ** 2), 0.0633, atol=5e-5)   # «si cambian»: T = 0,5 s

# --- Ej. 7: tronco que sostiene a un hombre (integrador 48) ------------------
mh7, rho_t, L7 = 80.0, 800.0, 1.0
V7 = mh7 / (RHO_A - rho_t)
d7 = np.sqrt(4 * V7 / (np.pi * L7))
mt7 = rho_t * V7
d7_mal = np.sqrt(4 * (mh7 / RHO_A) / (np.pi * L7))  # error: olvida el peso del tronco
V7c = np.pi * 0.25 ** 2 * L7                      # tronco de 0,5 m de diámetro
carga7c = (RHO_A - rho_t) * V7c
assert np.isclose(V7, 0.4) and np.isclose(d7, 0.714, atol=5e-4) and np.isclose(mt7, 320)
assert np.isclose(RHO_A * G * V7, mh7 * G + mt7 * G)
assert np.isclose(d7_mal, 0.319, atol=5e-4)
assert np.isclose(V7c, 0.196, atol=5e-4) and np.isclose(carga7c, 39.3, atol=0.05)
assert np.isclose(mh7 / 500, 0.16) and np.isclose(np.sqrt(4 * 0.16 / np.pi), 0.451, atol=5e-4)

# --- Ej. 8: balsa de troncos (integrador 49) ----------------------------------
mn8, nn8, L8, D8 = 40.0, 3, 1.8, 0.30
V8 = np.pi * (D8 / 2) ** 2 * L8
carga8 = (RHO_A - rho_t) * G * V8                  # N que sostiene cada tronco
n8_real = nn8 * mn8 * G / carga8
n8 = int(np.ceil(n8_real))
masa_total8 = n8 * rho_t * V8 + nn8 * mn8
frac8 = masa_total8 / (RHO_A * n8 * V8)
ninos_max8 = int(np.floor(n8 * carga8 / (mn8 * G)))
assert np.isclose(V8, 0.1272, atol=5e-5) and np.isclose(carga8, 254.5, atol=0.05)
assert np.isclose(n8_real, 4.72, atol=5e-3) and n8 == 5
assert np.isclose(4 * carga8, 1018, atol=0.5) and 4 * carga8 < 1200
assert np.isclose(5 * carga8, 1272, atol=0.5)
assert np.isclose(frac8, 0.989, atol=5e-4) and np.isclose(masa_total8, 628.9, atol=0.05)
assert ninos_max8 == 3 and np.isclose(5 * carga8 / (mn8 * G), 3.18, atol=5e-3)
assert np.isclose(n8 * V8, 0.636, atol=5e-4)


# --- Figura 1 ---------------------------------------------------------------
fig, ax = lienzo(5.4, 1.5, (-0.15, 3.15), (-0.35, 0.7))
suelo(ax, 0, 3.0, 0, paso=0.1)
pared(ax, 3.0, 0, 0.55, lado=1, paso=0.1)
disco(ax, (0.35, 0.12), 0.06, color="0.35")
ax.text(0.35, 0.3, r"$m$", ha="center")
flecha(ax, (0.5, 0.12), (0.45, 0), C_VEL, r"$v$", dy=0.14)
bloque(ax, (1.8, 0.2), 0.4, 0.4, r"$M$")
resorte(ax, (2.0, 0.2), (3.0, 0.2), n=8, amp=0.06)
ax.text(2.5, 0.4, r"$k$", ha="center")
rayado_segmento(ax, (1.0, 0.0), (2.95, 0.0), n=18, largo=0.07, lado=-1)
ax.text(2.0, -0.2, r"$\mu_k$", color=C_ROCE, ha="center", fontsize=9)
ax.text(1.8, 0.55, "en contacto con el resorte,\nsin deformar", ha="center", fontsize=8)
guardar(fig, OUT, "ej1_choque_resorte")

# --- Figura 2 ---------------------------------------------------------------
fig, axs = plt.subplots(1, 2, figsize=(7.0, 1.7))
for a in axs:
    a.set_aspect("equal")
    a.axis("off")
    a.set_xlim(-0.1, 2.7)
    a.set_ylim(-0.3, 0.85)
    suelo(a, 0, 2.6, 0, paso=0.1)
    pared(a, 2.6, 0, 0.55, lado=1, paso=0.1)
    rayado_segmento(a, (0.6, 0.0), (2.55, 0.0), n=14, largo=0.07, lado=-1)
ax = axs[0]
ax.plot([0.12, 0.27], [0.2, 0.2], color="0.3", lw=2.5)
flecha(ax, (0.32, 0.2), (0.35, 0), C_VEL, r"$v = ?$", dy=0.15)
bloque(ax, (1.2, 0.2), 0.4, 0.4, r"$M$")
resorte(ax, (1.4, 0.2), (2.6, 0.2), n=8, amp=0.06)
ax.text(1.3, 0.7, "antes del choque", ha="center", fontsize=9)
ax = axs[1]
bloque(ax, (1.4, 0.2), 0.5, 0.4, r"$m{+}M$", fs=8)
resorte(ax, (1.65, 0.2), (2.6, 0.2), n=8, amp=0.06)
ax.plot([1.4, 1.4], [0.0, 0.5], color="0.5", lw=0.6, ls=":")
ax.plot([1.65, 1.65], [0.42, 0.55], color="0.5", lw=0.6, ls=":")
cota(ax, (1.4, 0.55), (1.65, 0.55), r"$x$", off=(0, 0.11))
ax.text(1.3, 0.75, r"máxima compresión: $v = 0$", ha="center", fontsize=9)
guardar(fig, OUT, "ej2_bala_resorte")

# --- Figura 3 ---------------------------------------------------------------
ang = np.radians(30)
L = 3.4
fig, ax = lienzo(5.2, 2.6, (-0.3, 3.5), (-0.45, 2.0))
top = np.array([0.0, L * np.sin(ang)])
base = np.array([L * np.cos(ang), 0.0])
ax.add_patch(Polygon([[0, 0], base, top], closed=True, fc="0.93", ec=C_SUELO, lw=1.4, zorder=1))
suelo(ax, -0.2, 3.4, 0, paso=0.1)
arco_angulo(ax, base, 0.5, 150, 180, r"$\theta$", rt=0.75)
t_hat = np.array([np.cos(ang), -np.sin(ang)])
n_hat = np.array([np.sin(ang), np.cos(ang)])
r = 0.32
pc = top + 1.25 * t_hat
c = pc + r * n_hat
disco(ax, c, r)
punto(ax, c, ms=2.5)
flecha(ax, c, (0, -0.75), C_PESO, r"$\vec w$", dx=0.17)
flecha(ax, pc, 0.7 * n_hat, C_NORMAL, r"$\vec N$", dx=0.12, dy=0.08)
flecha(ax, pc, -0.55 * t_hat, C_ROCE, r"$\vec f$", dx=-0.05, dy=0.14)
ejes(ax, c + 1.0 * t_hat + 0.55 * n_hat, 0.45, ang=-30, etiquetas=("$x$", "$y$"))
ax.text(pc[0] - 0.75, pc[1] - 0.35, r"$\mu_s$ = ?", ha="center", fontsize=9, color=C_ROCE)
punto(ax, pc, "P", dx=-0.12, dy=-0.12, ms=2)
guardar(fig, OUT, "ej3_esfera_plano")

# --- Figura 4 ---------------------------------------------------------------
nombres = list(cuerpos4)
fig, ax = plt.subplots(figsize=(5.6, 2.0))
y = np.arange(len(nombres))
cols = [C_NORMAL if nec4[n] <= mu4 else C_ROCE for n in nombres]
ax.barh(y, [nec4[n] for n in nombres], color=cols, height=0.5)
ax.axvline(mu4, color="black", lw=1.2, ls="--")
ax.text(mu4 - 0.004, 2.45, r"$\mu_s = 0{,}3$ disponible", ha="right", fontsize=8, va="center")
for yy, n in zip(y, nombres):
    ax.text(nec4[n] - 0.004, yy, f"{nec4[n]:.3f}".replace(".", ","), va="center", ha="right",
            fontsize=8, color="white")
ax.set_xlim(0, 0.34)
ax.set_ylim(-0.5, 2.75)
ax.invert_yaxis()
ejes_grafico(ax, r"$\mu_s$ necesario $= \frac{c}{1+c}\,\tan 30°$", "")
ax.yaxis.set_major_formatter(matplotlib.ticker.NullFormatter())
ax.set_yticks(y)
ax.set_yticklabels([f"{n} ($c = {fr}$)" for n, fr in zip(nombres, (r"\frac25", r"\frac12", "1"))])
ax.grid(False)
guardar(fig, OUT, "ej4_mu_necesario")

# --- Figura 5 ---------------------------------------------------------------
xx = np.linspace(-A5, A5, 400)
Ux = 0.5 * k5 * xx ** 2
fig, ax = plt.subplots(figsize=(5.6, 2.6))
ax.plot(100 * xx, 1000 * Ux, color=C_PESO, lw=1.6, label=r"$U = \frac12 k x^2$")
ax.plot(100 * xx, 1000 * (E5 - Ux), color=C_VEL, lw=1.6, label=r"$K = E - U$")
ax.axhline(1000 * E5, color="0.3", lw=1.0, ls="--")
ax.text(-4.9, 1000 * E5 + 9, r"$E = \frac12 k A^2$", fontsize=8)
for xm, txt in ((A5 / 4, r"$A/4$"), (x_igual5, r"$A/\sqrt{2}$")):
    ax.axvline(100 * xm, color="0.5", lw=0.7, ls=":")
    ax.text(100 * xm, -14, txt, ha="center", fontsize=8)
ax.set_xlim(-5.3, 5.3)
ax.set_ylim(-22, 145)
ax.legend(loc="center", fontsize=8, frameon=False)
ejes_grafico(ax, r"$x$ (cm)", r"energía (mJ)")
guardar(fig, OUT, "ej5_energia")

# --- Figura 6 ---------------------------------------------------------------
fig, ax = lienzo(5.6, 3.4, (-0.4, 4.3), (-2.5, 0.45))
for xc, (estir, rot) in zip((0.4, 1.9, 3.4), ((0.0, "longitud natural\n($t = 0$, se suelta)"),
                                              (xe6, "equilibrio"),
                                              (2 * xe6, "punto más bajo"))):
    ax.plot([xc - 0.4, xc + 0.4], [0, 0], color=C_SUELO, lw=1.4)
    for x0 in np.arange(xc - 0.36, xc + 0.4, 0.08):
        ax.plot([x0, x0 + 0.07], [0, 0.07], color=C_SUELO, lw=0.6)
    largo = 0.9 + estir * 4
    resorte(ax, (xc, 0), (xc, -largo), n=8, amp=0.08)
    bloque(ax, (xc, -largo - 0.2), 0.4, 0.4, r"$m$")
    ax.text(xc, -2.3, rot, ha="center", va="center", fontsize=9)
y_nat, y_eq, y_bajo = -0.9, -0.9 - xe6 * 4, -0.9 - 2 * xe6 * 4
for yy in (y_nat, y_eq):
    ax.plot([0.4, 4.0], [yy, yy], color="0.6", lw=0.6, ls=":")
cota(ax, (1.25, y_nat), (1.25, y_eq), r"$x_e$", off=(0.17, 0))
cota(ax, (2.75, y_eq), (2.75, y_bajo), r"$A$", off=(-0.17, 0))
flecha(ax, (4.0, y_eq), (0, 0.4), "0.3", r"$y$", dy=0.08)
punto(ax, (4.0, y_eq), "0", dx=0.13, ms=2)
guardar(fig, OUT, "ej6_resorte_vertical")

# --- Figura 7 ---------------------------------------------------------------
fig, ax = lienzo(4.6, 2.9, (-0.2, 3.3), (-0.2, 2.6))
nivel = 1.5
ax.add_patch(Rectangle((0, 0), 3.0, nivel, fc=C_LIQUIDO, ec="none", zorder=1))
R7 = 0.5
cc = (1.5, nivel - R7)
disco(ax, cc, R7, "tronco", z=4)
bloque(ax, (1.5, nivel + 0.25), 0.22, 0.5, z=4)
ax.text(1.85, nivel + 0.3, "80 kg", fontsize=9, ha="left")
cota(ax, (cc[0] - R7, cc[1]), (cc[0] + R7, cc[1]), "", off=(0, 0))
ax.text(cc[0], cc[1] - 0.18, r"$d$ = ?", ha="center", fontsize=9, zorder=6)
ax.plot([0.05, 2.95], [nivel, nivel], color=C_EMPUJE, lw=0.8)
ax.text(2.6, nivel + 0.1, "agua", fontsize=8, color=C_EMPUJE, ha="center")
ax.text(1.5, 2.45, "corte del tronco (1 m de largo), justo al ras", ha="center", fontsize=8)
guardar(fig, OUT, "ej7_tronco")

# --- Figura 8 ---------------------------------------------------------------
fig, ax = lienzo(5.4, 2.2, (-0.2, 4.0), (-0.1, 1.6))
nivel = 0.75
ax.add_patch(Rectangle((0, 0), 3.8, nivel, fc=C_LIQUIDO, ec="none", zorder=1))
r8 = 0.3
hund = frac8                                       # casi al ras: dibujo aproximado
for i in range(n8):
    ccx = 0.5 + i * 2 * r8
    disco(ax, (ccx, nivel - r8 + 0.03), r8, z=4)
for i, xn in enumerate((0.9, 1.9, 2.9)):
    bloque(ax, (xn, nivel + 0.33 + 0.03), 0.18, 0.5, z=5)
ax.text(1.9, 1.45, r"3 niños de 40 kg sobre $n$ troncos ($\varnothing$ 30 cm, 1,8 m)", ha="center", fontsize=8)
ax.plot([0.05, 3.75], [nivel, nivel], color=C_EMPUJE, lw=0.8)
guardar(fig, OUT, "ej8_balsa")
