# 2do parcial de Álgebra y Geometría Analítica — por tema, con la teoría

Los ocho parciales del 2do parcial que hay en el campus (siete modelos de 2019–2022 y el `1246`, el que se rindió), resueltos y agrupados **por tema**. Cada tema empieza con la teoría **desde cero**, la justa para resolver los ejercicios, y sigue con todos los ejercicios de ese tema; el del `1246` va primero.

**Cómo es el parcial.** Cinco ejercicios, siempre los mismos cinco temas y casi siempre en el mismo orden. Se aprueba con tres bien resueltos y se promociona con cuatro. Todas las respuestas tienen que estar justificadas.

| Ej. | Tema | Qué piden casi siempre |
|--|----|----------|
| 1 (y a veces 2) | Transformaciones lineales | núcleo, imagen, $T(v)$ o $v$ tal que $T(v) = w$ a partir de una matriz en bases; definir una transformación con condiciones |
| 2 o 3 | Autovalores y diagonalización | parámetro para que un vector sea autovector o un $\lambda$ sea autovalor; analizar si es diagonalizable |
| 3 | Cónicas | llevar una ecuación a la forma canónica (con rotación si hay término $xy$), clasificar, parametrizar |
| 4 | Superficies cuádricas | hallar coeficientes a partir de trazas o curvas parametrizadas; identificar y graficar |
| 5 | Números complejos | pasar condiciones sobre $z$ a $x$ e $y$ y graficar la región; raíces |

| Código | Fecha | Instancia | Nombre en el campus |
|--|---|-----|------|
| R | 2026 | **2do parcial rendido** | «2°parcialAGA1246.pdf» |
| P1 | 18/07/2019 | recuperatorio (T.M.) | «Recu 1 Segundo Parcial Lu-Ju.pdf» |
| P2 | 26/11/2019 | parcial (T.M.) | «Segundo Parcial Ma.pdf» |
| P3 | 02/12/2019 | parcial (T.T.) | «Segundo Parcial Lu.pdf» |
| P4 | 10/12/2019 | recuperatorio (T.M.) | «Recu 1 Segundo Parcial Ma.pdf» |
| P5 | 11/12/2019 | recuperatorio (T.M.) | «Recu 1 Segundo Parcial Mi.pdf» |
| P6 | 16/12/2019 | recuperatorio (T.T.) | «Recu 1 Segundo Parcial Lu.pdf» |
| P7 | 14/11/2022 | parcial (T.T.) | «Segundo Parcial Lu2.pdf» |

En `fuentes/` están renombrados por fecha (`AAAA-MM-DD_turno_instancia.pdf`; el R es `2026_parcial_rendido_1246.pdf`, porque el PDF no trae fecha). El PDF del P7 trae las respuestas de la cátedra (coinciden con las de acá). El P2 trae un Tema 2 que es el mismo examen con otros números: va abreviado al final de cada ejercicio. Los recuperatorios de diciembre de 2019 (P4, P5, P6) se parecen mucho entre sí: la cátedra cambia los números y conserva la estructura.

Las cuentas están hechas a mano, como en el examen. Las respuestas de todos los ejercicios, juntas, están en el apéndice B, y las fórmulas, en el apéndice A.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.

<!-- salto-pagina -->

## Tema 1 — Transformaciones lineales

### Lo que hay que saber

**Transformación lineal.** Una función $T: V \to W$ entre dos espacios vectoriales es **lineal** si respeta las dos operaciones:

$$
T(u + v) = T(u) + T(v) \qquad\qquad T(\alpha\, v) = \alpha\, T(v)
$$

Consecuencia inmediata: $T(0_V) = 0_W$. En los parciales $V$ y $W$ son $\mathbb{R}^2$, $\mathbb{R}^3$, $P_2$ (polinomios de grado $\le 2$) o $\mathbb{R}^{2\times 2}$ (matrices de $2 \times 2$). Un polinomio $a + bx + cx^2$ se maneja como el vector $(a,\, b,\, c)$ de sus coeficientes ($\dim P_2 = 3$), y una matriz de $2\times 2$ como sus cuatro entradas ($\dim \mathbb{R}^{2\times 2} = 4$).

**Una transformación lineal queda definida por lo que hace con una base.** Si $B = \{b_1, b_2, b_3\}$ es base de $V$, todo $v$ se escribe de una sola manera como $v = \alpha_1 b_1 + \alpha_2 b_2 + \alpha_3 b_3$, y por linealidad

$$
T(v) = \alpha_1\, T(b_1) + \alpha_2\, T(b_2) + \alpha_3\, T(b_3)
$$

Basta conocer $T(b_1)$, $T(b_2)$, $T(b_3)$ para conocer $T$ entera. Todo el tema sale de esta idea.

**Coordenadas en una base.** Los números $(\alpha_1, \alpha_2, \alpha_3)$ son las **coordenadas** de $v$ en la base $B$, y se escriben $[v]_B$. Se hallan planteando $v = \alpha_1 b_1 + \alpha_2 b_2 + \alpha_3 b_3$ componente a componente: es un sistema de ecuaciones.

**Matriz asociada $M_{BB'}(T)$.** Con $B$ base de $V$ y $B'$ base de $W$, la matriz asociada tiene **en la columna $j$ las coordenadas de $T(b_j)$ en la base $B'$**. Sirve para calcular así:

$$
[T(v)]_{B'} = M_{BB'}(T)\; [v]_B
$$

El camino, cada vez que dan la matriz en bases que no son las canónicas, es siempre el mismo:

$$
v \;\xrightarrow{\text{coordenadas en } B}\; [v]_B \;\xrightarrow{\text{multiplicar por } M}\; [T(v)]_{B'} \;\xrightarrow{\text{combinar los vectores de } B'}\; T(v)
$$

El último paso es el que más se olvida: el resultado de $M \cdot [v]_B$ **no es** $T(v)$, son sus coordenadas. Si $[T(v)]_{B'} = (c_1, c_2)$ y $B' = \{w_1, w_2\}$, entonces $T(v) = c_1 w_1 + c_2 w_2$.

**Núcleo e imagen.**

- **Núcleo:** $\mathrm{Nu}(T) = \{v \in V : T(v) = 0\}$. Es un subespacio de $V$.
- **Imagen:** $\mathrm{Im}(T) = \{T(v) : v \in V\}$. Es un subespacio de $W$, generado por las imágenes de una base: $\mathrm{Im}(T) = \mathrm{gen}\{T(b_1), T(b_2), T(b_3)\}$.
- **Teorema de la dimensión:** $\dim V = \dim \mathrm{Nu}(T) + \dim \mathrm{Im}(T)$.
- $\dim \mathrm{Im}(T) = \mathrm{rango}(M_{BB'}(T))$, con cualquier par de bases.

Con la matriz: $v \in \mathrm{Nu}(T)$ si y solo si $M \cdot [v]_B = 0$. Se resuelve ese sistema homogéneo y **después** se pasa de coordenadas a vectores.

**Clasificación.**

| Nombre | Significa | Se comprueba con | Requisito de dimensiones |
|---|---|---|---|
| Monomorfismo | inyectiva | $\mathrm{Nu}(T) = \{0\}$, o sea $\mathrm{rango}(M) = \dim V$ | $\dim V \le \dim W$ |
| Epimorfismo | sobreyectiva | $\mathrm{Im}(T) = W$, o sea $\mathrm{rango}(M) = \dim W$ | $\dim V \ge \dim W$ |
| Isomorfismo | biyectiva | las dos cosas; con $M$ cuadrada, $\det M \neq 0$ | $\dim V = \dim W$ |

La última columna sale del teorema de la dimensión y responde sola varias preguntas: **no existe** un monomorfismo de $\mathbb{R}^3$ en $\mathbb{R}^2$ (el núcleo tiene dimensión al menos $3 - 2 = 1$) ni un epimorfismo de $\mathbb{R}^2$ en $\mathbb{R}^3$ (la imagen tiene dimensión a lo sumo 2).

**Preimagen.** Los $v$ con $T(v) = w$ forman el conjunto $v_0 + \mathrm{Nu}(T)$: una solución particular más todo el núcleo. Si el núcleo tiene dimensión 1, la respuesta es una recta de vectores (un parámetro libre).

**Definir una transformación con condiciones.** Cuando piden «definir, si existe, $F$ tal que $\mathrm{Nu}(F) = S$ e $\mathrm{Im}(F) = U$»:

1. **Existencia:** tiene que cumplirse $\dim V = \dim S + \dim U$. Si no, no existe.
2. Tomar una base de $S$ y **completarla** a una base de $V$ con vectores que no estén en $S$.
3. Mandar los vectores de la base de $S$ al $0$ y los agregados a una base de $U$.
4. Para dar la fórmula, escribir un $v$ genérico en esa base (coordenadas) y aplicar la linealidad.

### R · Ej. 1 — Núcleo y preimagen a partir de la matriz en bases

> Sea $T: \mathbb{R}^3 \to \mathbb{R}^2$ tal que $M_{BB'}(T) = \begin{pmatrix} -1 & 0 & 0 \\ 1 & 1 & 1 \end{pmatrix}$ es la matriz asociada a $T$ en las bases $B = \{(1,0,0),\,(1,-1,0),\,(-1,0,1)\}$ y $B' = \{(-1,1),\,(1,1)\}$.
>
> a) Hallar base y dimensión del núcleo de $T$.
> b) Hallar todos los $\vec v \in \mathbb{R}^3$ tales que $T(\vec v) = (3,-1)$.

Llamo $b_1, b_2, b_3$ a los vectores de $B$ y $w_1 = (-1,1)$, $w_2 = (1,1)$ a los de $B'$.

**a) Núcleo.** $v \in \mathrm{Nu}(T)$ si sus coordenadas $(\alpha, \beta, \gamma)$ en $B$ cumplen $M \cdot (\alpha, \beta, \gamma) = (0, 0)$:

$$
\begin{cases} -\alpha = 0 \\ \alpha + \beta + \gamma = 0 \end{cases} \quad\Longrightarrow\quad \alpha = 0,\quad \gamma = -\beta \quad\Longrightarrow\quad {\color{RoyalBlue}[v]_B = \beta\,(0,\, 1,\, -1)}
$$

Esas son coordenadas. El vector es $v = 0\, b_1 + 1\, b_2 - 1\, b_3$:

$$
v = (1,\,-1,\,0) - (-1,\,0,\,1) = (2,\,-1,\,-1)
$$

Se lee también en la matriz: las columnas 2 y 3 son iguales, así que $T(b_2) = T(b_3)$ y $T(b_2 - b_3) = 0$.

> [!TIP]
> **Respuesta:** a) $\mathrm{Nu}(T) = \mathrm{gen}\{(2,-1,-1)\}$, $\dim \mathrm{Nu}(T) = 1$. (Por el teorema de la dimensión, $\dim \mathrm{Im}(T) = 3 - 1 = 2$: $T$ es epimorfismo.)

**b) Preimagen de $(3,-1)$.** Primero, las coordenadas de $(3,-1)$ en $B'$:

$$
c_1(-1,\,1) + c_2(1,\,1) = (3,\,-1) \;\Longrightarrow\; \begin{cases} -c_1 + c_2 = 3 \\ c_1 + c_2 = -1 \end{cases} \;\Longrightarrow\; c_2 = 1,\quad {\color{RoyalBlue}c_1 = -2}
$$

Ahora busco $(\alpha, \beta, \gamma)$ con $M \cdot (\alpha, \beta, \gamma) = (-2,\, 1)$:

$$
\begin{cases} -\alpha = -2 \\ \alpha + \beta + \gamma = 1 \end{cases} \;\Longrightarrow\; \alpha = 2,\quad \gamma = -1 - \beta
$$

Paso a vectores, con $\beta$ libre:

$$
\begin{aligned}
v &= 2\,(1,0,0) + \beta\,(1,-1,0) + (-1-\beta)\,(-1,0,1) \\
&= (2 + \beta + 1 + \beta,\ \ -\beta,\ \ -1 - \beta) = (3 + 2\beta,\ -\beta,\ -1-\beta)
\end{aligned}
$$

> [!TIP]
> **Respuesta:** b) $v = (3,\,0,\,-1) + \beta\,(2,\,-1,\,-1)$, $\beta \in \mathbb{R}$: una solución particular más el núcleo.

**Verificación con la fórmula de $T$.** Escribiendo $(x,y,z) = \alpha b_1 + \beta b_2 + \gamma b_3$ sale $\gamma = z$, $\beta = -y$, $\alpha = x + y + z$, y como $T(b_1) = -w_1 + w_2 = (2,0)$, $T(b_2) = T(b_3) = w_2 = (1,1)$:

$$
T(x,y,z) = (x+y+z)(2,0) - y\,(1,1) + z\,(1,1) = (2x + y + 3z,\ -y + z)
$$

$T(3,0,-1) = (6 - 3,\ -1) = (3,-1)$ y $T(2,-1,-1) = (4 - 1 - 3,\ 1 - 1) = (0,0)$.

> [!CAUTION]
> **Ojo:** el sistema da coordenadas, no vectores. Contestar «$\mathrm{Nu}(T) = \mathrm{gen}\{(0,1,-1)\}$» está mal: $(0,1,-1)$ son las coordenadas en $B$ del vector del núcleo. Lo mismo con $(3,-1)$: antes de usar la matriz hay que pasarlo a coordenadas en $B'$.

### P1 · Ej. 1 — Parámetro para una imagen dada; monomorfismo

> Sean $B = \{(1,1,2),\,(0,1,1),\,(0,-1,0)\}$ base de $\mathbb{R}^3$ y $B' = \{(0,1),\,(-1,0)\}$ base de $\mathbb{R}^2$. Sea $T: \mathbb{R}^3 \to \mathbb{R}^2$ la transformación lineal tal que $M_{BB'}(T) = \begin{pmatrix} 2 & k & k-1 \\ -4 & -1 & 1 \end{pmatrix}$.
>
> a) Hallar $k \in \mathbb{R}$, si existe, para que $T(2,1,1) = (7,1)$.
> b) Hallar $k \in \mathbb{R}$, si existe, para que $T$ sea un monomorfismo.

**a)** Coordenadas de $(2,1,1)$ en $B$:

$$
\alpha(1,1,2) + \beta(0,1,1) + \gamma(0,-1,0) = (\alpha,\ \alpha + \beta - \gamma,\ 2\alpha + \beta) = (2,\,1,\,1)
$$

$\alpha = 2$; $2\alpha + \beta = 1 \Rightarrow \beta = -3$; $2 - 3 - \gamma = 1 \Rightarrow \gamma = -2$. Así ${\color{RoyalBlue}[v]_B = (2,\,-3,\,-2)}$ y

$$
M \cdot [v]_B = \begin{pmatrix} 2\cdot 2 + k(-3) + (k-1)(-2) \\ -4 \cdot 2 + (-1)(-3) + 1 \cdot (-2) \end{pmatrix} = \begin{pmatrix} 6 - 5k \\ -7 \end{pmatrix}
$$

Son coordenadas en $B'$: $T(2,1,1) = (6 - 5k)(0,1) - 7(-1,0) = (7,\ 6 - 5k)$. La primera componente ya es 7; la segunda pide $6 - 5k = 1$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{k = 1}}$.

**b)** Un monomorfismo de $\mathbb{R}^3$ en $\mathbb{R}^2$ tendría $\dim \mathrm{Nu} = 0$ y entonces $\dim \mathrm{Im} = 3$, imposible dentro de $\mathbb{R}^2$.

> [!TIP]
> **Respuesta:** b) No existe ningún $k$: $\dim \mathrm{Nu}(T) = 3 - \dim\mathrm{Im}(T) \ge 3 - 2 = 1$.

### P2 · Ej. 1 — Polinomio con imagen dada (transformación de $P_2$ en $\mathbb{R}^3$)

> Sea $T: P_2 \to \mathbb{R}^3$ la transformación lineal tal que $M_{BB'}(T) = \begin{pmatrix} 0 & 4 & -2 \\ 1 & 3 & 1 \\ 1 & 1 & -1 \end{pmatrix}$ siendo las bases $B = \{x^2,\ 3x+1,\ x^2-2\}$ y $B' = \{(0,0,1),\,(1,0,0),\,(0,1,0)\}$. Hallar $p \in P_2$ tal que $T(p) = (0,2,4)$.

**Coordenadas de $(0,2,4)$ en $B'$.** $a(0,0,1) + b(1,0,0) + c(0,1,0) = (b,\, c,\, a)$: es $B$ canónica desordenada, así que $b = 0$, $c = 2$, $a = 4$ y ${\color{RoyalBlue}[w]_{B'} = (4,\,0,\,2)}$.

**Coordenadas de $p$.** Resuelvo $M \cdot (\alpha, \beta, \gamma) = (4, 0, 2)$:

$$
\begin{cases} 4\beta - 2\gamma = 4 \\ \alpha + 3\beta + \gamma = 0 \\ \alpha + \beta - \gamma = 2 \end{cases}
$$

Restando la tercera de la segunda: $2\beta + 2\gamma = -2$, o sea $\beta + \gamma = -1$. La primera dividida por 2: $2\beta - \gamma = 2$. Sumando: $3\beta = 1$, ${\color{RoyalBlue}\beta = \tfrac13}$, $\gamma = -\tfrac43$, y de la tercera $\alpha = 2 - \beta + \gamma = 2 - \tfrac13 - \tfrac43 = \tfrac13$.

**Paso a polinomio.**

$$
p = \tfrac13\, x^2 + \tfrac13\,(3x + 1) - \tfrac43\,(x^2 - 2) = \left(\tfrac13 - \tfrac43\right)x^2 + x + \tfrac13 + \tfrac83 = -x^2 + x + 3
$$

Es el único: $\det M = 0(\dots) - 4(-1 - 1) + (-2)(1 - 3) = 8 + 4 = 12 \neq 0$, así que $T$ es isomorfismo.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{p = -x^2 + x + 3}}$.

**Tema 2.** $M = \begin{pmatrix} 1 & 3 & 1 \\ 0 & 4 & -2 \\ 1 & 1 & -1 \end{pmatrix}$, $B = \{3x+1,\ x^2,\ x^2-2\}$, $B' = \{(0,0,1),\,(0,1,0),\,(1,0,0)\}$, $T(p) = (2,4,0)$. Son las mismas bases y la misma matriz con filas y columnas permutadas: $[w]_{B'} = (0,4,2)$, $[p]_B = (\tfrac13, \tfrac13, -\tfrac43)$ y sale **el mismo** $p = -x^2 + x + 3$.

### P3 · Ej. 1 — Núcleo e imagen de una transformación de $P_2$ en $\mathbb{R}^3$

> Sea $T: P_2 \to \mathbb{R}^3$ la transformación lineal tal que $M_{BB'}(T) = \begin{pmatrix} 0 & 4 & -2 \\ 1 & 3 & 1 \\ 1 & -1 & 3 \end{pmatrix}$ siendo $B = \{x^2,\ 3x+1,\ x^2-2\}$ y $B' = \{(0,0,1),\,(1,0,0),\,(0,1,0)\}$. Hallar una base y la dimensión del núcleo y de la imagen de $T$.

**Núcleo.** $M \cdot (\alpha, \beta, \gamma) = 0$:

$$
\begin{cases} 4\beta - 2\gamma = 0 \\ \alpha + 3\beta + \gamma = 0 \\ \alpha - \beta + 3\gamma = 0 \end{cases} \;\Longrightarrow\; \gamma = 2\beta,\quad \alpha = -3\beta - 2\beta = -5\beta
$$

La tercera se cumple sola ($-5\beta - \beta + 6\beta = 0$): hay un parámetro libre, ${\color{RoyalBlue}[p]_B = \beta\,(-5,\,1,\,2)}$. Con $\beta = 1$:

$$
p = -5x^2 + (3x + 1) + 2(x^2 - 2) = -3x^2 + 3x - 3 = -3\,(x^2 - x + 1)
$$

**Imagen.** Por el teorema de la dimensión, $\dim \mathrm{Im}(T) = 3 - 1 = 2$. La imagen la generan $T(b_1), T(b_2), T(b_3)$; las columnas 1 y 2 de $M$ no son proporcionales, así que $T(b_1)$ y $T(b_2)$ ya son base. Paso las columnas (coordenadas en $B'$) a vectores:

$$
\begin{aligned}
T(x^2) &= 0\,(0,0,1) + 1\,(1,0,0) + 1\,(0,1,0) = (1,\,1,\,0) \\
T(3x+1) &= 4\,(0,0,1) + 3\,(1,0,0) - 1\,(0,1,0) = (3,\,-1,\,4)
\end{aligned}
$$

> [!TIP]
> **Respuesta:** $\mathrm{Nu}(T) = \mathrm{gen}\{x^2 - x + 1\}$, $\dim = 1$. $\mathrm{Im}(T) = \mathrm{gen}\{(1,1,0),\ (3,-1,4)\}$, $\dim = 2$.

> [!CAUTION]
> **Ojo:** la base de la imagen **no** son las columnas $(0,1,1)$ y $(4,3,-1)$ tal cual: esas son coordenadas en $B'$. Como $B'$ es la canónica desordenada, el error es fácil de cometer y difícil de ver.

### P4 · Ej. 1 — Epimorfismo y cálculo de una imagen

> Sean $B = \{(1,1,2),\,(0,0,1),\,(0,-1,0)\}$ base de $\mathbb{R}^3$ y $B' = \{(0,1),\,(1,2)\}$ base de $\mathbb{R}^2$, y $M_{BB'}(T) = \begin{pmatrix} -7 & -2 & -1 \\ 3 & 1 & k \end{pmatrix}$.
>
> a) Hallar $k \in \mathbb{R}$, si existe, para que $T$ sea un epimorfismo.
> b) Si $k = 0$, calcular $T(2,4,2)$.

**a)** Epimorfismo: $\mathrm{rango}(M) = 2 = \dim \mathbb{R}^2$. Basta un menor de $2\times 2$ no nulo. El de las dos primeras columnas no depende de $k$:

$$
\begin{vmatrix} -7 & -2 \\ 3 & 1 \end{vmatrix} = -7 + 6 = -1 \neq 0
$$

> [!TIP]
> **Respuesta:** a) $T$ es epimorfismo **para todo** $k \in \mathbb{R}$.

**b)** Coordenadas de $(2,4,2)$ en $B$: $\alpha(1,1,2) + \beta(0,0,1) + \gamma(0,-1,0) = (\alpha,\ \alpha - \gamma,\ 2\alpha + \beta) = (2,4,2)$, de donde $\alpha = 2$, $\gamma = -2$, $\beta = -2$.

$$
M \cdot (2,-2,-2) = \big(-14 + 4 + 2,\ \ 6 - 2 + 0\big) = {\color{RoyalBlue}(-8,\ 4)} \quad\Longrightarrow\quad T(2,4,2) = -8\,(0,1) + 4\,(1,2) = (4,\ 0)
$$

> [!TIP]
> **Respuesta:** b) ${\color{ForestGreen}\boxed{T(2,4,2) = (4,\,0)}}$.

### P5 · Ej. 1 — Monomorfismo y un vector con imagen dada

> Mismas $B$, $B'$ y $M_{BB'}(T)$ que en P4 · Ej. 1.
>
> a) Hallar $k \in \mathbb{R}$, si existe, para que $T$ sea un monomorfismo.
> b) Si $k = 0$, hallar un $v \in \mathbb{R}^3$ tal que $T(v) = (2,1)$.

**a)** Como en P1: de $\mathbb{R}^3$ en $\mathbb{R}^2$ no hay monomorfismos. **No existe** $k$.

**b)** Coordenadas de $(2,1)$ en $B'$: $a(0,1) + b(1,2) = (b,\ a + 2b) = (2,1)$, así que $b = 2$, $a = -3$: ${\color{RoyalBlue}(-3,\,2)}$. Resuelvo $M \cdot (\alpha, \beta, \gamma) = (-3, 2)$ con $k = 0$:

$$
\begin{cases} -7\alpha - 2\beta - \gamma = -3 \\ 3\alpha + \beta = 2 \end{cases} \;\Longrightarrow\; \beta = 2 - 3\alpha,\quad \gamma = -1 - \alpha
$$

Con $\alpha = 0$: $\beta = 2$, $\gamma = -1$, y $v = 0\,(1,1,2) + 2\,(0,0,1) - 1\,(0,-1,0) = (0,\,1,\,2)$.

> [!TIP]
> **Respuesta:** b) por ejemplo ${\color{ForestGreen}\boxed{v = (0,\,1,\,2)}}$. Todos: $v = (\alpha,\ 1 + 2\alpha,\ 2 - \alpha)$, $\alpha \in \mathbb{R}$.

### P6 · Ej. 1 — Monomorfismo con fórmula y matriz en bases no canónicas

> Sea $T: P_2 \to \mathbb{R}^3$, $T(a_0 + a_1 x + a_2 x^2) = (a_1,\ a_0 - k a_2,\ a_0 + a_2)$.
>
> a) Hallar $k \in \mathbb{R}$, si existe, para que $T$ sea un monomorfismo.
> b) Si $k = 0$, hallar $M_{BB'}(T)$ siendo $B = \{x,\ x^2 - 1,\ 2x + 3\}$ y $B' = \{(1,1,1),\,(0,0,1),\,(1,0,0)\}$.

**a)** Núcleo: $a_1 = 0$, $a_0 - k a_2 = 0$, $a_0 + a_2 = 0$. De la última $a_0 = -a_2$, y en la segunda $-a_2 - k a_2 = 0$, o sea $a_2\,(1 + k) = 0$.

- Si $k \neq -1$: $a_2 = 0$, y entonces $a_0 = a_1 = 0$. Núcleo $\{0\}$.
- Si $k = -1$: $a_2$ queda libre y $\mathrm{Nu}(T) = \mathrm{gen}\{x^2 - 1\}$.

> [!TIP]
> **Respuesta:** a) monomorfismo si y solo si ${\color{ForestGreen}\boxed{k \neq -1}}$ (y en ese caso también isomorfismo, porque las dimensiones son iguales).

**b)** Columna por columna: aplicar $T$ a cada vector de $B$ y escribir el resultado en $B'$. Con $k = 0$, $T(a_0 + a_1x + a_2x^2) = (a_1,\ a_0,\ a_0 + a_2)$. En $B'$: $c_1(1,1,1) + c_2(0,0,1) + c_3(1,0,0) = (c_1 + c_3,\ c_1,\ c_1 + c_2)$, así que $c_1$ es la segunda componente, $c_3 = $ primera $- c_1$ y $c_2 = $ tercera $- c_1$.

| Vector de $B$ | $(a_0, a_1, a_2)$ | Imagen | Coordenadas en $B'$ |
|---|---|---|---|
| $x$ | $(0, 1, 0)$ | $(1,\,0,\,0)$ | $(0,\,0,\,1)$ |
| $x^2 - 1$ | $(-1, 0, 1)$ | $(0,\,-1,\,0)$ | $(-1,\,1,\,1)$ |
| $2x + 3$ | $(3, 2, 0)$ | $(2,\,3,\,3)$ | $(3,\,0,\,-1)$ |

> [!TIP]
> **Respuesta:** b) $M_{BB'}(T) = \begin{pmatrix} 0 & -1 & 3 \\ 0 & 1 & 0 \\ 1 & 1 & -1 \end{pmatrix}$.

### P7 · Ej. 1 — Isomorfismo con parámetro y núcleo

> Sea $T: P_2 \to \mathbb{R}^3$, $T(a + bx + cx^2) = (a + 2b,\ b + c,\ a + kb + c)$.
>
> a) Hallar, si existen, todos los $k \in \mathbb{R}$ para los cuales $T$ es un isomorfismo.
> b) Para $k = 3$, hallar una base del núcleo de $T$.

**a)** En las bases canónicas la matriz tiene por columnas los coeficientes de $a$, $b$ y $c$. Isomorfismo $\iff \det \neq 0$:

$$
\begin{vmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 1 & k & 1 \end{vmatrix} = 1\,(1 - k) - 2\,(0 - 1) + 0 = 3 - k
$$

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{k \neq 3}}$.

**b)** $a + 2b = 0$, $b + c = 0$, $a + 3b + c = 0$: $a = -2b$, $c = -b$, y la tercera queda $-2b + 3b - b = 0$ (se cumple sola). Con $b = 1$: $a + bx + cx^2 = -2 + x - x^2$.

> [!TIP]
> **Respuesta:** b) base $\{2 - x + x^2\}$ (el opuesto de $-2 + x - x^2$; da igual cuál).

### P7 · Ej. 2 — Imagen y preimagen a partir de la matriz en bases

> Sea $T: \mathbb{R}^3 \to \mathbb{R}^2$ la transformación lineal dada por $M_{BB'}(T) = \begin{pmatrix} -1 & 2 & 0 \\ 3 & 0 & 1 \end{pmatrix}$, para las bases $B = \{(1,0,1),\,(0,0,2),\,(0,-1,1)\}$ y $B' = \{(0,1),\,(1,0)\}$.
>
> a) Hallar una base de la imagen de $T$.
> b) Hallar todos los $v \in \mathbb{R}^3$ tales que $T(v) = (2,1)$.

**a)** El menor de las columnas 1 y 3 es $\begin{vmatrix} -1 & 0 \\ 3 & 1 \end{vmatrix} = -1 \neq 0$: rango 2, así que $\mathrm{Im}(T) = \mathbb{R}^2$.

> [!TIP]
> **Respuesta:** a) base $\{(1,0),\,(0,1)\}$ (cualquier base de $\mathbb{R}^2$ sirve).

**b)** $(2,1)$ en $B'$: $a(0,1) + b(1,0) = (b, a)$, así que ${\color{RoyalBlue}(1,\,2)}$. Sistema:

$$
\begin{cases} -\alpha + 2\beta = 1 \\ 3\alpha + \gamma = 2 \end{cases} \;\Longrightarrow\; \beta = \tfrac{1 + \alpha}{2},\quad \gamma = 2 - 3\alpha
$$

$$
v = \alpha\,(1,0,1) + \tfrac{1+\alpha}{2}\,(0,0,2) + (2 - 3\alpha)(0,-1,1) = (\alpha,\ \ 3\alpha - 2,\ \ \alpha + 1 + \alpha + 2 - 3\alpha) = (\alpha,\ 3\alpha - 2,\ 3 - \alpha)
$$

> [!TIP]
> **Respuesta:** b) $v = (\alpha,\ 3\alpha - 2,\ 3 - \alpha)$, $\alpha \in \mathbb{R}$, o sea $(0,-2,3) + \alpha\,(1,3,-1)$. La cátedra da $(2b-1,\ 6b-5,\ 4-2b)$: es el mismo conjunto con $\alpha = 2b - 1$.

### Definir una transformación con condiciones

Los ejercicios que siguen piden **construir** una transformación. El método es el de la teoría: chequear dimensiones, armar una base adaptada al núcleo y decidir a dónde va cada vector.

### P2 · Ej. 2 — Monomorfismo de $\mathbb{R}^2$ en $\mathbb{R}^3$ con imagen dada

> a) Definir, si existe, un monomorfismo $F: \mathbb{R}^2 \to \mathbb{R}^3$ tal que $\mathrm{Im}(F) = \{(x,y,z) \in \mathbb{R}^3 : 3x + y - z = 0\}$.
> b) ¿Se puede definir un epimorfismo $G: \mathbb{R}^2 \to \mathbb{R}^3$? Justificar.

**a) Existencia.** El plano tiene dimensión 2 y un monomorfismo de $\mathbb{R}^2$ tiene $\dim \mathrm{Im} = 2 - 0 = 2$: cierra. **Base del plano:** despejo $z = 3x + y$; con $x = 1, y = 0$ sale $(1,0,3)$ y con $x = 0, y = 1$ sale $(0,1,1)$. Mando la base canónica de $\mathbb{R}^2$ a esa base:

$$
F(1,0) = (1,0,3),\quad F(0,1) = (0,1,1) \quad\Longrightarrow\quad F(x,y) = x\,(1,0,3) + y\,(0,1,1) = (x,\ y,\ 3x + y)
$$

Es monomorfismo porque $F(x,y) = 0$ obliga a $x = y = 0$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{F(x,y) = (x,\ y,\ 3x + y)}}$ (una de infinitas). b) No: $\dim \mathrm{Im}(G) \le \dim \mathbb{R}^2 = 2 < 3$.

**Tema 2.** El orden está invertido: a) epimorfismo de $\mathbb{R}^2$ en $\mathbb{R}^3$, no existe; b) monomorfismo con $\mathrm{Im} = \{3z + y - x = 0\}$: $x = y + 3z$, base $\{(1,1,0),\,(3,0,1)\}$, $G(x,y) = (x + 3y,\ x,\ y)$.

### P3 · Ej. 2 — Epimorfismo de $\mathbb{R}^3$ en $\mathbb{R}^2$ con núcleo dado

> a) Definir, si existe, un epimorfismo $F: \mathbb{R}^3 \to \mathbb{R}^2$ tal que $\mathrm{Nu}(F) = \{(x,y,z) \in \mathbb{R}^3 : 3x = y = -z\}$.
> b) ¿Se puede definir un monomorfismo $G: \mathbb{R}^3 \to \mathbb{R}^2$? Justificar.

**a)** $3x = y = -z$ son dos ecuaciones: con $x = t$, $y = 3t$, $z = -3t$, el núcleo es la recta $\mathrm{gen}\{(1,3,-3)\}$, de dimensión 1. Un epimorfismo sobre $\mathbb{R}^2$ tiene $\dim \mathrm{Im} = 2$: $1 + 2 = 3$, cierra.

Completo $(1,3,-3)$ a una base de $\mathbb{R}^3$ con $(0,1,0)$ y $(0,0,1)$ (son independientes: el determinante de los tres es 1). Defino

$$
F(1,3,-3) = (0,0),\qquad F(0,1,0) = (1,0),\qquad F(0,0,1) = (0,1)
$$

Fórmula: $(x,y,z) = x\,(1,3,-3) + (y - 3x)\,(0,1,0) + (z + 3x)\,(0,0,1)$, y por linealidad

$$
F(x,y,z) = (y - 3x,\ \ z + 3x)
$$

Comprobación: $F(1,3,-3) = (3 - 3,\ -3 + 3) = (0,0)$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{F(x,y,z) = (y - 3x,\ z + 3x)}}$. b) No: $\dim \mathrm{Nu}(G) = 3 - \dim\mathrm{Im}(G) \ge 1$.

### P4 · Ej. 2 — Transformación de $\mathbb{R}^{2\times2}$ en $P_2$ con núcleo e imagen dados

> Definir, si existe, $F: \mathbb{R}^{2\times 2} \to P_2$ tal que $\mathrm{Nu}(F) = \{A \in \mathbb{R}^{2\times2} : A \text{ es diagonal}\}$ e $\mathrm{Im}(F) = \mathrm{gen}\{x^2 - 2,\ x - 3,\ x^2 + x - 5\}$.

**Dimensiones.** Las diagonales son $\begin{pmatrix} a & 0 \\ 0 & d \end{pmatrix}$: $\dim \mathrm{Nu} = 2$. En la imagen, $x^2 + x - 5 = (x^2 - 2) + (x - 3)$: el tercer generador sobra y ${\color{RoyalBlue}\dim \mathrm{Im} = 2}$. Como $2 + 2 = 4 = \dim \mathbb{R}^{2\times2}$, existe.

**Base adaptada.** La canónica $E_{11}, E_{12}, E_{21}, E_{22}$ ya sirve: $E_{11}$ y $E_{22}$ son base del núcleo. Defino $F(E_{11}) = F(E_{22}) = 0$, $F(E_{12}) = x^2 - 2$, $F(E_{21}) = x - 3$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F\begin{pmatrix} a & b \\ c & d \end{pmatrix} = b\,(x^2 - 2) + c\,(x - 3)}}$.

> [!CAUTION]
> **Ojo:** si no se ve que los tres generadores son dependientes, se cree que $\dim\mathrm{Im} = 3$ y se concluye que no existe ($2 + 3 = 5 \neq 4$).

### P5 · Ej. 2 — Transformación de $P_2$ en $\mathbb{R}^{2\times2}$ con imagen escalar

> Definir, si existe, $F: P_2 \to \mathbb{R}^{2\times2}$ tal que $\mathrm{Im}(F) = \{A \in \mathbb{R}^{2\times2} : A \text{ es escalar}\}$ y $\mathrm{Nu}(F) = \mathrm{gen}\{x^2 - 2,\ x - 3,\ x^2 + x - 5\}$.

Es el ejercicio anterior dado vuelta. Escalares: $\lambda I = \begin{pmatrix} \lambda & 0 \\ 0 & \lambda \end{pmatrix}$, dimensión 1. El núcleo tiene dimensión 2 (mismo generador que sobra). $2 + 1 = 3 = \dim P_2$: existe.

Completo $\{x^2 - 2,\ x - 3\}$ con el polinomio $1$ (no está en el núcleo: todo elemento del núcleo $\alpha(x^2 - 2) + \beta(x - 3)$ constante tiene $\alpha = \beta = 0$). Defino $F(x^2 - 2) = F(x - 3) = 0$ y $F(1) = I$.

Fórmula: $a + bx + cx^2 = c\,(x^2 - 2) + b\,(x - 3) + (a + 3b + 2c)\cdot 1$ (el término independiente de la derecha es $-2c - 3b + a + 3b + 2c = a$).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F(a + bx + cx^2) = (a + 3b + 2c)\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}}}$. Comprobación: $F(x^2 - 2) = (-2 + 2)\,I = 0$, $F(x - 3) = (-3 + 3)\,I = 0$.

### P6 · Ej. 2 — Núcleo dado y un autovector

> Sea $S = \{(x,y,z) \in \mathbb{R}^3 : x = 2z + y\}$. Definir, si existe, una transformación lineal $F: \mathbb{R}^3 \to \mathbb{R}^3$ tal que $\mathrm{Nu}(F) = S$ y $(1,0,-1)$ sea un autovector de $F$ de autovalor 3.

«Autovector de autovalor 3» (tema 2) significa $F(1,0,-1) = 3\,(1,0,-1) = (3,0,-3)$.

**Existencia.** $S$ es un plano: base $\{(1,1,0),\ (2,0,1)\}$ (con $y = 1, z = 0$ y con $y = 0, z = 1$). El vector $(1,0,-1)$ **no** está en $S$ ($1 \neq 2(-1) + 0$), así que completa una base de $\mathbb{R}^3$. Si estuviera en $S$, $F$ lo mandaría al 0 y no podría ser autovector de autovalor 3.

**Fórmula.** La función $f(x,y,z) = x - y - 2z$ vale 0 exactamente en $S$ y $f(1,0,-1) = 1 + 2 = 3$. Entonces

$$
F(x,y,z) = \frac{f(x,y,z)}{3}\,(3,0,-3) = (x - y - 2z)\,(1,\,0,\,-1)
$$

cumple todo: se anula en $S$, $F(1,0,-1) = 3\,(1,0,-1)$, y su imagen es la recta $\mathrm{gen}\{(1,0,-1)\}$, así que el núcleo es exactamente $S$ (dimensión $3 - 1 = 2$).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F(x,y,z) = (x - y - 2z,\ \ 0,\ \ -x + y + 2z)}}$.

<!-- salto-pagina -->

## Tema 2 — Autovalores, autovectores y diagonalización

### Lo que hay que saber

**Autovalor y autovector.** Dada una matriz cuadrada $A$, un vector $v \neq 0$ es **autovector** de $A$ con **autovalor** $\lambda$ si

$$
A\,v = \lambda\, v
$$

$A$ no cambia la dirección de $v$: solo lo estira, lo achica o lo da vuelta. El $0$ nunca es autovector; el número $\lambda = 0$ sí puede ser autovalor (significa que $Av = 0$ para algún $v \neq 0$).

**Comprobar si un vector dado es autovector** no requiere calcular nada más: se multiplica $A\,v$ y se mira si da un múltiplo de $v$. El múltiplo es el autovalor. Así salen la mayoría de los «hallar $k$ para que $v$ sea autovector».

**Polinomio característico.** $A v = \lambda v$ equivale a $(A - \lambda I)\,v = 0$ con $v \neq 0$, y eso pasa si y solo si $A - \lambda I$ no es inversible:

$$
\chi_A(\lambda) = \det(A - \lambda I) = 0
$$

Los autovalores son las raíces de $\chi_A$. Para calcular el determinante de $3 \times 3$ conviene desarrollar por la fila o columna con más ceros: los parciales casi siempre traen una.

**Autoespacio.** Para cada autovalor, $S_\lambda = \mathrm{Nu}(A - \lambda I)$: los autovectores de $\lambda$ más el $0$. Se halla resolviendo el sistema homogéneo $(A - \lambda I)\,v = 0$.

**Dos multiplicidades.**

- **Algebraica** $m_a(\lambda)$: cuántas veces es raíz de $\chi_A$.
- **Geométrica** $m_g(\lambda) = \dim S_\lambda = n - \mathrm{rango}(A - \lambda I)$.
- Siempre $1 \le m_g(\lambda) \le m_a(\lambda)$.

**Diagonalización.** $A$ es **diagonalizable** si existe $P$ inversible con $P^{-1} A P = D$ diagonal; se dice que $A$ es **semejante** a $D$. Las columnas de $P$ son autovectores y la diagonal de $D$ tiene los autovalores, en el mismo orden.

$$
\begin{aligned}
A \text{ diagonalizable} &\iff \text{hay una base de } \mathbb{R}^n \text{ formada por autovectores} \\
&\iff m_g(\lambda) = m_a(\lambda) \text{ para todo autovalor}
\end{aligned}
$$

(con todas las raíces de $\chi_A$ reales). Atajos:

- **$n$ autovalores distintos** $\Rightarrow$ diagonalizable (cada uno tiene $m_a = 1 = m_g$). Solo hay que revisar los autovalores **repetidos**.
- **Matriz triangular:** los autovalores son los números de la diagonal.
- $\det A = \chi_A(0) =$ producto de los autovalores. **$A$ es inversible si y solo si 0 no es autovalor.**
- Matrices semejantes tienen el mismo polinomio característico.

**Receta para «analizar si es diagonalizable».** 1) $\chi_A$ y sus raíces. 2) Si son todas distintas, sí. 3) Si hay una repetida, calcular $\mathrm{rango}(A - \lambda I)$ para esa: si $m_g = m_a$, sí; si $m_g < m_a$, no.

### R · Ej. 2 — Parámetro para un autovalor doble

> Sea $A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & -1 & k \\ 0 & -1 & 3 \end{pmatrix}$. Hallar $k \in \mathbb{R}$ para que $\lambda = 2$ sea un autovalor doble, y en ese caso analizar si $A$ es diagonalizable.

**Polinomio característico.** La primera fila tiene dos ceros:

$$
\chi_A(\lambda) = \begin{vmatrix} 2 - \lambda & 0 & 0 \\ 0 & -1-\lambda & k \\ 0 & -1 & 3 - \lambda \end{vmatrix} = (2 - \lambda)\big[(-1-\lambda)(3-\lambda) + k\big]
$$

$$
(-1-\lambda)(3-\lambda) = -3 + \lambda - 3\lambda + \lambda^2 = \lambda^2 - 2\lambda - 3 \quad\Longrightarrow\quad {\color{RoyalBlue}\chi_A(\lambda) = (2-\lambda)\,(\lambda^2 - 2\lambda - 3 + k)}
$$

**Doble.** El factor $(2 - \lambda)$ ya da una vez el 2. Para que sea doble, el 2 tiene que ser raíz también de la cuadrática: $4 - 4 - 3 + k = 0$, o sea $k = 3$. Entonces $\lambda^2 - 2\lambda = \lambda(\lambda - 2)$ y

$$
\chi_A(\lambda) = (2 - \lambda)\,\lambda\,(\lambda - 2): \qquad \lambda = 2 \ (m_a = 2), \qquad \lambda = 0 \ (m_a = 1)
$$

Es doble y no triple, porque la otra raíz es 0.

**¿Diagonalizable?** Solo hay que mirar $\lambda = 2$:

$$
A - 2I = \begin{pmatrix} 0 & 0 & 0 \\ 0 & -3 & 3 \\ 0 & -1 & 1 \end{pmatrix} \quad\Longrightarrow\quad \mathrm{rango} = 1,\quad m_g(2) = 3 - 1 = 2 = m_a(2)
$$

$S_2$: $-y + z = 0$ con $x$ libre, base $\{(1,0,0),\,(0,1,1)\}$. $S_0$: $2x = 0$, $-y + 3z = 0$, base $\{(0,3,1)\}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{k = 3}}$, y $A$ **es diagonalizable**: $P = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 3 \\ 0 & 1 & 1 \end{pmatrix}$, $D = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 0 \end{pmatrix}$.

> [!CAUTION]
> **Ojo:** «$\lambda = 2$ es autovalor» se cumple para todo $k$ (por el factor $2 - \lambda$); lo que fija $k$ es que sea **doble**. Y una vez hallado $k$, un autovalor doble no garantiza nada: hay que calcular $m_g$.

### P1 · Ej. 2 — Autovalor nulo, autovector con parámetro y base de autovectores

> $A = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 0 & h \\ 0 & 3 & 2 \end{pmatrix}$.
>
> a) Hallar $h, k \in \mathbb{R}$ para que $\lambda = 0$ sea autovalor y $(2,0,k)$ sea autovector de un autovalor no nulo.
> b) Para $h = 1$ hallar, si existe, una base de $\mathbb{R}^3$ formada por autovectores de $A$.

**a)** $\lambda = 0$ es autovalor $\iff \det A = 0$. Por la primera columna: $\det A = 1\,(0 \cdot 2 - 3h) = -3h$, así que ${\color{RoyalBlue}h = 0}$. Con $h = 0$:

$$
A \begin{pmatrix} 2 \\ 0 \\ k \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 2k \end{pmatrix} = \mu \begin{pmatrix} 2 \\ 0 \\ k \end{pmatrix} \quad\Longrightarrow\quad \mu = 1,\quad 2k = k \Rightarrow k = 0
$$

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{h = 0,\ k = 0}}$: $(2,0,0)$ es autovector de $\lambda = 1$.

**b)** $\chi_A(\lambda) = (1 - \lambda)\,(\lambda^2 - 2\lambda - 3h)$ (primera columna). Con $h = 1$: $\lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$. Tres autovalores distintos, $1,\ 3,\ -1$: la base existe. Un autovector de cada uno:

| $\lambda$ | $A - \lambda I$ | Ecuaciones | Autovector |
|---|---|---|---|
| $1$ | $\begin{pmatrix} 0 & -1 & 0 \\ 0 & -1 & 1 \\ 0 & 3 & 1 \end{pmatrix}$ | $y = 0$, $z = 0$ | $(1,0,0)$ |
| $3$ | $\begin{pmatrix} -2 & -1 & 0 \\ 0 & -3 & 1 \\ 0 & 3 & -1 \end{pmatrix}$ | $z = 3y$, $x = -\tfrac{y}{2}$ | $(-1,2,6)$ |
| $-1$ | $\begin{pmatrix} 2 & -1 & 0 \\ 0 & 1 & 1 \\ 0 & 3 & 3 \end{pmatrix}$ | $z = -y$, $x = \tfrac{y}{2}$ | $(1,2,-2)$ |

> [!TIP]
> **Respuesta:** b) $\{(1,0,0),\ (-1,2,6),\ (1,2,-2)\}$.

### P2 · Ej. 3 — Diagonalizable para todo $k$; autovector con parámetro

> $A = \begin{pmatrix} 3 & k & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 1 \end{pmatrix}$. a) Hallar todos los $k$ para que $A$ sea diagonalizable. b) Hallar todos los $k$ para que $(1,-1,1)$ sea autovector de $A$.

**a)** La segunda fila de $A - \lambda I$ es $(0,\ -\lambda,\ 0)$: desarrollo por ella.

$$
\chi_A(\lambda) = -\lambda \begin{vmatrix} 3 - \lambda & 0 \\ 0 & 1 - \lambda \end{vmatrix} = -\lambda\,(3 - \lambda)(1 - \lambda)
$$

Autovalores $0,\ 1,\ 3$, distintos y sin $k$.

> [!TIP]
> **Respuesta:** a) diagonalizable **para todo** $k \in \mathbb{R}$.

**b)** $A\,(1,-1,1) = (3 - k,\ 0,\ -1 + 1) = (3 - k,\ 0,\ 0)$. Para que sea $\mu\,(1,-1,1)$, la tercera componente obliga a $\mu = 0$, y entonces $3 - k = 0$.

> [!TIP]
> **Respuesta:** b) ${\color{ForestGreen}\boxed{k = 3}}$; es autovector del autovalor 0.

**Tema 2.** $A = \begin{pmatrix} 1 & h & 0 \\ 0 & 0 & 0 \\ 3 & 0 & 3 \end{pmatrix}$, con los incisos permutados. $\chi_A = -\lambda(1-\lambda)(3-\lambda)$: diagonalizable para todo $h$. $A\,(0,3,0) = (3h,\, 0,\, 0) = \mu\,(0,3,0)$ obliga a $\mu = 0$ y $h = 0$.

### P3 · Ej. 3 — Diagonalizable e inversible a partir del polinomio característico y un autoespacio

> Sea $\chi_A(\lambda) = \lambda(\lambda+1)^2(\lambda - 2)$ el polinomio característico de $A \in \mathbb{R}^{4\times4}$.
>
> a) Si $S = \{(x,y,z,w) \in \mathbb{R}^4 : x + y = 0,\ y - x - z = 0,\ z = 2y\}$ es un autoespacio de $A$, analizar si $A$ es diagonalizable.
> b) Analizar si $A$ es inversible.

**a)** Autovalores: $0$ y $2$ simples, $-1$ doble. Dimensión de $S$: $x = -y$, $z = y - x = 2y$ (la tercera ecuación repite la segunda), y $y$, $w$ libres:

$$
S = \mathrm{gen}\{(-1,1,2,0),\ (0,0,0,1)\}, \qquad {\color{RoyalBlue}\dim S = 2}
$$

¿De qué autovalor es? $m_g \le m_a$, y el único con $m_a \ge 2$ es $-1$. Entonces $m_g(-1) = 2 = m_a(-1)$; los simples siempre cumplen. 

> [!TIP]
> **Respuesta:** a) $A$ **es diagonalizable** ($S$ tiene que ser $S_{-1}$, y su dimensión coincide con la multiplicidad).

**b)** $0$ es autovalor: $\det A = \chi_A(0) = 0$.

> [!TIP]
> **Respuesta:** b) $A$ **no es inversible**.

### P4 · Ej. 3 — Autovector dado y diagonalizable (dos parámetros)

> $A = \begin{pmatrix} a & 1 & 1 \\ 0 & b & 0 \\ 2 & 1 & 0 \end{pmatrix}$. Hallar $a, b \in \mathbb{R}$ para que $(2,2,2)$ sea un autovector de $A$ y la misma resulte diagonalizable.

$$
A \begin{pmatrix} 2 \\ 2 \\ 2 \end{pmatrix} = \begin{pmatrix} 2a + 4 \\ 2b \\ 6 \end{pmatrix} = \mu \begin{pmatrix} 2 \\ 2 \\ 2 \end{pmatrix} \quad\Longrightarrow\quad \mu = 3,\quad 2a + 4 = 6,\quad 2b = 6
$$

Así $a = 1$, $b = 3$. **Diagonalizable:** desarrollo por la segunda fila,

$$
\chi_A(\lambda) = (3 - \lambda)\begin{vmatrix} 1 - \lambda & 1 \\ 2 & -\lambda \end{vmatrix} = (3 - \lambda)(\lambda^2 - \lambda - 2) = (3 - \lambda)(\lambda - 2)(\lambda + 1)
$$

Tres autovalores distintos.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = 1,\ b = 3}}$; autovalores $3, 2, -1$, distintos: diagonalizable.

### P5 · Ej. 3 — Autovector dado y diagonalizable (variante)

> $A = \begin{pmatrix} a & 0 & 2 \\ 1 & b & 1 \\ 1 & 0 & 0 \end{pmatrix}$. Hallar $a, b$ para que $(2,-3,1)$ sea autovector de $A$ y analizar si $A$ resulta diagonalizable para los valores obtenidos.

$$
A \begin{pmatrix} 2 \\ -3 \\ 1 \end{pmatrix} = \begin{pmatrix} 2a + 2 \\ 2 - 3b + 1 \\ 2 \end{pmatrix} = \mu \begin{pmatrix} 2 \\ -3 \\ 1 \end{pmatrix} \quad\Longrightarrow\quad \mu = 2,\quad 2a + 2 = 4,\quad 3 - 3b = -6
$$

$a = 1$, $b = 3$. Por la segunda columna: $\chi_A(\lambda) = (3 - \lambda)\begin{vmatrix} 1 - \lambda & 2 \\ 1 & -\lambda \end{vmatrix} = (3 - \lambda)(\lambda^2 - \lambda - 2)$, con raíces $3, 2, -1$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = 1,\ b = 3}}$; diagonalizable (tres autovalores distintos).

### P6 · Ej. 3 — Diagonalizable según el parámetro

> $A = \begin{pmatrix} 2 & 1 & -2 \\ 0 & a & 0 \\ 1 & 1 & -1 \end{pmatrix}$. Analizar si $A$ es diagonalizable para $a \in \mathbb{R}$.

Por la segunda fila:

$$
\chi_A(\lambda) = (a - \lambda)\begin{vmatrix} 2 - \lambda & -2 \\ 1 & -1 - \lambda \end{vmatrix} = (a - \lambda)\big[(2-\lambda)(-1-\lambda) + 2\big] = (a - \lambda)(\lambda^2 - \lambda) = (a - \lambda)\,\lambda\,(\lambda - 1)
$$

Autovalores $0$, $1$ y $a$. Hay que separar los casos en que $a$ coincide con otro:

| Caso | Repetido | $A - \lambda I$ | Rango | $m_g$ | ¿Diag.? |
|---|---|---|---|---|---|
| $a \neq 0,\, 1$ | ninguno | — | — | — | sí |
| $a = 0$ | $\lambda = 0$, $m_a = 2$ | $\begin{pmatrix} 2 & 1 & -2 \\ 0 & 0 & 0 \\ 1 & 1 & -1 \end{pmatrix}$ | 2 | 1 | **no** |
| $a = 1$ | $\lambda = 1$, $m_a = 2$ | $\begin{pmatrix} 1 & 1 & -2 \\ 0 & 0 & 0 \\ 1 & 1 & -2 \end{pmatrix}$ | 1 | 2 | sí |

> [!TIP]
> **Respuesta:** $A$ es diagonalizable si y solo si ${\color{ForestGreen}\boxed{a \neq 0}}$.

### P7 · Ej. 3 — Verdadero o falso

> a) La matriz $A = \begin{pmatrix} 3 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 1 & 3 \end{pmatrix}$ es diagonalizable.
> b) Si $\chi_A(\lambda) = \lambda(1 - \lambda)(1 + \lambda)$ es el polinomio característico de $A \in \mathbb{R}^{3\times3}$, entonces $A$ es semejante a una matriz diagonal.

**a)** Triangular inferior: autovalores $3$ (doble) y $1$. Para $\lambda = 3$:

$$
A - 3I = \begin{pmatrix} 0 & 0 & 0 \\ 2 & -2 & 0 \\ -1 & 1 & 0 \end{pmatrix} \quad (\text{la fila 3 es } -\tfrac12 \text{ la fila 2}),\quad \mathrm{rango} = 1,\quad m_g(3) = 2 = m_a(3)
$$

> [!TIP]
> **Respuesta:** a) **Verdadero**. $S_3 = \mathrm{gen}\{(1,1,0),\,(0,0,1)\}$.

**b)** Las raíces $0$, $1$, $-1$ son tres y distintas: $A$ es diagonalizable, que es lo mismo que semejante a una diagonal.

> [!TIP]
> **Respuesta:** b) **Verdadero**.

<!-- salto-pagina -->

## Tema 3 — Cónicas

### Lo que hay que saber

**Formas canónicas.** Con centro (o vértice) en $(h, k)$ y ejes paralelos a los ejes coordenados:

| Cónica | Ecuación canónica | Elementos | Parametrización |
|---|---|---|---|
| Circunferencia | $(x-h)^2 + (y-k)^2 = r^2$ | centro, radio $r$ | $(h + r\cos t,\ k + r\,\mathrm{sen}\, t)$, $t \in [0, 2\pi)$ |
| Elipse | $\dfrac{(x-h)^2}{a^2} + \dfrac{(y-k)^2}{b^2} = 1$ | semiejes $a$, $b$; $c^2 = a^2 - b^2$ (con $a > b$) | $(h + a\cos t,\ k + b\,\mathrm{sen}\, t)$, $t \in [0, 2\pi)$ |
| Hipérbola | $\dfrac{(x-h)^2}{a^2} - \dfrac{(y-k)^2}{b^2} = 1$ | $c^2 = a^2 + b^2$; asíntotas $y - k = \pm\frac{b}{a}(x - h)$ | $(h + a\sec t,\ k + b\,\mathrm{tg}\, t)$, $t \neq \frac{\pi}{2}, \frac{3\pi}{2}$ |
| Parábola | $(y-k)^2 = 4p\,(x-h)$ | vértice $(h,k)$; foco a distancia $p$ del vértice, hacia donde abre | $\left(h + \frac{t^2}{4p},\ k + t\right)$, $t \in \mathbb{R}$ |

- **Elipse:** el semieje mayor es el del denominador mayor; los focos están sobre ese eje, a distancia $c$ del centro. Si $a = b$ es una circunferencia.
- **Hipérbola:** el **eje focal** es el de la variable con signo $+$; vértices a distancia $a$ del centro, focos a distancia $c$. **Equilátera:** $a = b$ (asíntotas perpendiculares, $c = \sqrt2\,a$). La distancia focal es $2c$.
- **Parábola:** la variable al cuadrado indica el eje de simetría que **no** es: $(y - k)^2 = 4p(x - h)$ tiene eje horizontal, abre hacia la derecha si $p > 0$; la directriz es $x = h - p$.
- **Excentricidad** $e = c/a$: $0$ en la circunferencia, $< 1$ en la elipse, $1$ en la parábola, $> 1$ en la hipérbola.
- La parametrización de la hipérbola sale de $\sec^2 t - \mathrm{tg}^2 t = 1$, igual que la de la elipse sale de $\cos^2 t + \mathrm{sen}^2 t = 1$.

![](figuras/fig_conicas_elementos.png)

**Llevar a la forma canónica: completar cuadrados.** $x^2 + px = \left(x + \frac{p}{2}\right)^2 - \frac{p^2}{4}$. Con coeficiente delante, se saca factor común primero: $4x^2 + 8x = 4(x^2 + 2x) = 4(x+1)^2 - 4$.

**Ecuación general y término $xy$.** Toda cónica es $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$. La parte cuadrática se escribe con una matriz **simétrica**:

$$
Ax^2 + Bxy + Cy^2 = \begin{pmatrix} x & y \end{pmatrix} \underbrace{\begin{pmatrix} A & B/2 \\ B/2 & C \end{pmatrix}}_{M} \begin{pmatrix} x \\ y \end{pmatrix}
$$

**Clasificación sin hacer nada más** (por el signo de $\det M = \lambda_1 \lambda_2$, producto de los autovalores de $M$):

| $\det M = AC - \frac{B^2}{4}$ | Tipo | Puede ser |
|---|---|---|
| $> 0$ | elíptico | elipse, circunferencia, un punto o el vacío |
| $< 0$ | hiperbólico | hipérbola o dos rectas que se cortan |
| $= 0$ | parabólico | parábola, dos rectas paralelas, una recta o el vacío |

El tipo dice qué **puede** ser; cuál es exactamente se ve al terminar la cuenta.

**Eliminar el término $xy$ (rotación).** $M$ es simétrica, así que tiene autovalores reales $\lambda_1, \lambda_2$ y autovectores perpendiculares (tema 2).

1. Autovalores y autovectores de $M$; **normalizar** los autovectores ($u_1$, $u_2$ de módulo 1).
2. $P = \begin{pmatrix} u_1 & u_2 \end{pmatrix}$ con $\det P = 1$ (si da $-1$, cambiar el signo de $u_2$): es una **rotación**.
3. Cambio de variables $\begin{pmatrix} x \\ y \end{pmatrix} = P \begin{pmatrix} x' \\ y' \end{pmatrix}$. La parte cuadrática queda $\lambda_1 x'^2 + \lambda_2 y'^2$, sin $x'y'$; la parte lineal $Dx + Ey$ se reemplaza a mano.
4. Completar cuadrados en $x'$ e $y'$: eso es una **traslación** $x'' = x' - h'$, $y'' = y' - k'$, y queda la forma canónica en $x''y''$.

Los ejes $x'$, $y'$ apuntan en las direcciones de $u_1$, $u_2$; el origen del sistema $x''y''$ es el centro de la cónica, que se pasa a coordenadas $xy$ con $P$.

### R · Ej. 3 — Hipérbola con término $xy$: rotación y traslación

> Hallar la ecuación canónica correspondiente a la expresión $xy - y = 1$. Graficar la curva y los sistemas de coordenadas asociados a la ecuación original, al sistema rotado ($x'y'$) y al rototrasladado ($x''y''$) en un mismo gráfico.

**Matriz de la parte cuadrática.** $xy$ tiene $A = 0$, $B = 1$, $C = 0$:

$$
M = \begin{pmatrix} 0 & \tfrac12 \\ \tfrac12 & 0 \end{pmatrix}, \qquad \det M = -\tfrac14 < 0 \;\Rightarrow\; \text{tipo hiperbólico}
$$

**Autovalores y autovectores.** $\chi_M(\lambda) = \lambda^2 - \frac14 = 0 \Rightarrow {\color{RoyalBlue}\lambda_1 = \tfrac12,\ \lambda_2 = -\tfrac12}$.

- $\lambda_1 = \frac12$: $M - \frac12 I = \begin{pmatrix} -\frac12 & \frac12 \\ \frac12 & -\frac12 \end{pmatrix}$, $x = y$: $u_1 = \frac{1}{\sqrt2}(1,\,1)$.
- $\lambda_2 = -\frac12$: $x = -y$: $u_2 = \frac{1}{\sqrt2}(-1,\,1)$.

$$
P = \frac{1}{\sqrt2}\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}, \quad \det P = \tfrac12 + \tfrac12 = 1 \quad (\text{rotación de } 45^\circ)
$$

**Cambio de variables.** $x = \frac{x' - y'}{\sqrt2}$, $y = \frac{x' + y'}{\sqrt2}$. La parte cuadrática pasa a $\frac12 x'^2 - \frac12 y'^2$ y la lineal, $-y$, a $-\frac{x' + y'}{\sqrt2}$:

$$
\tfrac12 x'^2 - \tfrac12 y'^2 - \tfrac{1}{\sqrt2}\,x' - \tfrac{1}{\sqrt2}\,y' = 1 \quad\xrightarrow{\ \times 2\ }\quad x'^2 - \sqrt2\,x' - y'^2 - \sqrt2\,y' = 2
$$

**Completar cuadrados.**

$$
\begin{aligned}
x'^2 - \sqrt2\,x' &= \left(x' - \tfrac{\sqrt2}{2}\right)^2 - \tfrac12 \\
-\left(y'^2 + \sqrt2\,y'\right) &= -\left(y' + \tfrac{\sqrt2}{2}\right)^2 + \tfrac12
\end{aligned}
\qquad\Longrightarrow\qquad \left(x' - \tfrac{\sqrt2}{2}\right)^2 - \left(y' + \tfrac{\sqrt2}{2}\right)^2 = 2
$$

Con $x'' = x' - \frac{\sqrt2}{2}$, $y'' = y' + \frac{\sqrt2}{2}$:

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\tfrac{x''^2}{2} - \tfrac{y''^2}{2} = 1}}$: **hipérbola equilátera**, $a = b = \sqrt2$, $c = \sqrt{2 + 2} = 2$, eje focal $x''$.

**Elementos en $xy$.** El origen de $x''y''$ es $\left(\frac{\sqrt2}{2}, -\frac{\sqrt2}{2}\right)$ en $x'y'$; con $P$:

$$
x = \frac{\frac{\sqrt2}{2} + \frac{\sqrt2}{2}}{\sqrt2} = 1, \qquad y = \frac{\frac{\sqrt2}{2} - \frac{\sqrt2}{2}}{\sqrt2} = 0 \qquad\Longrightarrow\qquad {\color{RoyalBlue}O'' = (1,\,0)}
$$

Vértices: a distancia $a = \sqrt2$ sobre $u_1$, $(1,0) \pm \sqrt2 \cdot \frac{1}{\sqrt2}(1,1)$: $(2,\,1)$ y $(0,\,-1)$. Focos: a distancia 2, $(1 \pm \sqrt2,\ \pm\sqrt2)$. Asíntotas: $y'' = \pm x''$, que en $xy$ son las rectas $x = 1$ e $y = 0$.

![](figuras/fig_r_e3.png)

**Verificación.** $xy - y = 1$ es $y\,(x - 1) = 1$: con la traslación $X = x - 1$, $Y = y$ queda $XY = 1$, la hipérbola equilátera de asíntotas $X = 0$ e $Y = 0$, centrada en $(1, 0)$. Coincide. El vértice $(2,1)$ cumple $2 \cdot 1 - 1 = 1$.

> [!CAUTION]
> **Ojo:** la rotación va **antes** que la traslación cuando hay término $xy$: si se completan cuadrados primero, el $xy$ sigue estando. Y el centro se halla en $x'y'$ y después se pasa a $xy$ con $P$; no es $\left(\frac{\sqrt2}{2}, -\frac{\sqrt2}{2}\right)$ en el gráfico original.

### P1 · Ej. 3 — Verdadero o falso: tipo de cónica y foco de una parábola

> a) La ecuación $3x^2 - 2xy + y^2 + 3 = 0$ representa una hipérbola.
> b) El foco de la parábola $y^2 - 8x + 6y + 17 = 0$ está en $(3,-3)$.

**a)** $M = \begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix}$, $\det M = 3 - 1 = 2 > 0$: **tipo elíptico**, no puede ser hipérbola. Más aún: $\chi_M(\lambda) = \lambda^2 - 4\lambda + 2$, con raíces $2 \pm \sqrt2$, las dos positivas. Sin términos lineales, la rotación da

$$
(2 + \sqrt2)\,x'^2 + (2 - \sqrt2)\,y'^2 = -3
$$

Lo de la izquierda es $\ge 0$ y lo de la derecha es negativo: **ningún punto** la cumple.

> [!TIP]
> **Respuesta:** a) **Falso**: es de tipo elíptico y su conjunto solución es vacío.

**b)** Completo cuadrados en $y$:

$$
y^2 + 6y = 8x - 17 \;\Rightarrow\; (y + 3)^2 - 9 = 8x - 17 \;\Rightarrow\; (y + 3)^2 = 8x - 8 = 8\,(x - 1)
$$

Vértice $(1, -3)$, eje horizontal, $4p = 8 \Rightarrow p = 2 > 0$ (abre a la derecha). Foco: $(1 + 2,\ -3) = (3, -3)$.

> [!TIP]
> **Respuesta:** b) **Verdadero**.

### P2 · Ej. 4 — Parametrizar una elipse; ¿puede ser elipse con término $xy$?

> Consideremos $4x^2 + y^2 + axy + 8x - 6y + 9 = 0$.
>
> a) Dar una parametrización de su conjunto solución en el caso $a = 0$.
> b) Si $a = 4$, analizar si la misma podría representar una elipse.

**a)** Completo cuadrados:

$$
4(x^2 + 2x) + (y^2 - 6y) + 9 = 4(x + 1)^2 - 4 + (y - 3)^2 - 9 + 9 = 0 \;\Rightarrow\; 4(x+1)^2 + (y-3)^2 = 4
$$

$$
(x + 1)^2 + \frac{(y - 3)^2}{4} = 1: \quad \text{elipse de centro } (-1, 3),\ \text{semiejes } 1 \text{ (horizontal) y } 2 \text{ (vertical)}
$$

> [!TIP]
> **Respuesta:** a) $(x, y) = (-1 + \cos t,\ 3 + 2\,\mathrm{sen}\, t)$, $t \in [0, 2\pi)$.

**b)** $M = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$, $\det M = 4 - 4 = 0$: tipo **parabólico**. De hecho $4x^2 + 4xy + y^2 = (2x + y)^2$.

> [!TIP]
> **Respuesta:** b) **No** puede ser una elipse: con $a = 4$ es de tipo parabólico (una elipse necesita $\det M > 0$, o sea $4 - \frac{a^2}{4} > 0$, $|a| < 4$).

**Tema 2.** $x^2 + 4y^2 + bxy - 6x + 8y + 9 = 0$. a) $(x - 3)^2 + 4(y + 1)^2 = 4$, elipse de centro $(3, -1)$ y semiejes 2 y 1: $(3 + 2\cos t,\ -1 + \mathrm{sen}\, t)$. b) Con $b = 4$, $x^2 + 4xy + 4y^2 = (x + 2y)^2$: parabólico, no es elipse.

<!-- salto-pagina -->

## Tema 4 — Superficies cuádricas

### Lo que hay que saber

**Las cuádricas en forma canónica.** En los parciales vienen sin términos cruzados, con centro en $(x_0, y_0, z_0)$: $A(x - x_0)^2 + B(y - y_0)^2 + C(z - z_0)^2 = D$. Si $D \neq 0$ se divide para que quede $= 1$ (y se multiplica por $-1$ si hace falta). Entonces **se cuentan los signos**:

| Signos con «$= 1$» | Superficie | Eje |
|---|---|---|
| $+\,+\,+$ | elipsoide (esfera si los tres denominadores son iguales) | — |
| $+\,+\,-$ | **hiperboloide de una hoja** | el de la variable con $-$ |
| $+\,-\,-$ | **hiperboloide de dos hojas** | el de la variable con $+$ |
| $-\,-\,-$ | vacío | — |
| $+\,+\,-$ con «$= 0$» | **cono** | el de la variable con signo distinto |
| falta una variable | **cilindro** (elíptico, circular, hiperbólico o parabólico, según la cónica que queda) | paralelo a la variable que falta |
| una variable aparece sin cuadrado: $z = \frac{x^2}{a^2} \pm \frac{y^2}{b^2}$ | paraboloide elíptico ($+$) o hiperbólico ($-$, «silla») | el de la variable lineal |

Para recordar la diferencia entre hiperboloides: el de **una hoja** tiene **un** signo menos; el de **dos hojas**, **dos**.

**De revolución.** Si los dos coeficientes de las variables que no son el eje son iguales, las trazas perpendiculares al eje son **circunferencias** y la superficie es de revolución alrededor de ese eje.

![](figuras/fig_cuadricas_galeria.png)

**Trazas.** La traza con un plano es la curva que se obtiene al reemplazar la variable fija. Planos coordenados: **«plano $xy$» es $z = 0$**, «plano $xz$» es $y = 0$, «plano $yz$» es $x = 0$. Las trazas son cónicas (tema 3).

**Reconocer una curva dada en paramétricas.** Se eliminan el parámetro con una identidad:

| Parametrización | Identidad | Curva |
|---|---|---|
| $u = u_0 + a\cos\theta,\ v = v_0 + b\,\mathrm{sen}\,\theta$ | $\cos^2\theta + \mathrm{sen}^2\theta = 1$ | elipse $\frac{(u-u_0)^2}{a^2} + \frac{(v-v_0)^2}{b^2} = 1$ (circunferencia si $a = b$) |
| $u = u_0 + a\sec\theta,\ v = v_0 + b\,\mathrm{tg}\,\theta$ | $\sec^2\theta - \mathrm{tg}^2\theta = 1$ | hipérbola $\frac{(u-u_0)^2}{a^2} - \frac{(v-v_0)^2}{b^2} = 1$, eje focal en $u$ |

**«Que la traza sea esa curva».** Dos ecuaciones representan la misma curva cuando una es múltiplo de la otra (coeficiente por coeficiente, **con el mismo factor**). Hay que llevar la traza y la curva dada a la misma forma (por ejemplo, ambas con el mismo término independiente) y comparar.

### R · Ej. 4 — Coeficientes a partir de una traza circular

> Determine todos los valores de $A$ y $B$ para que la ecuación $-2x^2 + y^2 + Az^2 = B$ represente una superficie tal que su intersección con el plano $y = 2$ sea una curva cuya parametrización es $(x,y,z) = (6\cos t,\ 2,\ 6\,\mathrm{sen}\, t)$, $t \in [0, 2\pi]$. Identifique la superficie.

**La curva dada.** $x = 6\cos t$, $z = 6\,\mathrm{sen}\, t$: $x^2 + z^2 = 36\,(\cos^2 t + \mathrm{sen}^2 t) = 36$. Es la circunferencia de radio 6 en el plano $y = 2$.

**La traza.** Con $y = 2$: $-2x^2 + 4 + Az^2 = B$, o sea

$$
{\color{RoyalBlue}-2x^2 + Az^2 = B - 4}
$$

Tiene que ser la misma curva que $x^2 + z^2 = 36$. El coeficiente de $x^2$ ya está fijo en $-2$: multiplico la circunferencia por $-2$, $\;-2x^2 - 2z^2 = -72$, y comparo término a término:

$$
A = -2, \qquad B - 4 = -72 \;\Rightarrow\; B = -68
$$

**Identificación.** $-2x^2 + y^2 - 2z^2 = -68$; multiplico por $-1$ y divido por 68:

$$
\frac{x^2}{34} - \frac{y^2}{68} + \frac{z^2}{34} = 1
$$

Dos signos $+$ y uno $-$: hiperboloide de una hoja, eje $y$. Como $x$ y $z$ tienen el mismo denominador, es de revolución.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{A = -2,\ B = -68}}$ (únicos). **Hiperboloide de una hoja de revolución, de eje $y$.** Comprobación: $(6, 2, 0)$ cumple $-72 + 4 = -68$.

![](figuras/fig_r_e4.png)

> [!CAUTION]
> **Ojo:** no alcanza con pedir «que la traza sea una circunferencia» ($A = -2$ con cualquier $B < 4$): el radio tiene que ser 6, y eso fija $B$. Por eso son únicos.

### P1 · Ej. 4 — Traza circular y traza hiperbólica; cilindro

> Dada la superficie $H(x-3)^2 + Gy^2 + (z-2)^2 = 5$.
>
> a) Hallar $H, G \in \mathbb{R}$ para que la traza con el plano $xz$ sea una circunferencia, y su intersección con el plano $x = 1$ sea la curva $(x,y,z) = (1,\ \mathrm{tg}\,\theta,\ 2 + \sec\theta)$, $0 \le \theta < 2\pi$, $\theta \neq \frac{\pi}{2}, \frac{3\pi}{2}$.
> b) Identificar y graficar la superficie para $H = 0$ y $G = 1$.

**a)** Plano $xz$ es $y = 0$: $H(x-3)^2 + (z-2)^2 = 5$. Circunferencia: los coeficientes tienen que ser iguales, ${\color{RoyalBlue}H = 1}$.

Plano $x = 1$: $H(1 - 3)^2 = 4H = 4$, así que $Gy^2 + (z-2)^2 = 1$. La curva: $z - 2 = \sec\theta$, $y = \mathrm{tg}\,\theta$, y $\sec^2\theta - \mathrm{tg}^2\theta = 1$ da

$$
(z - 2)^2 - y^2 = 1 \quad\Longrightarrow\quad G = -1
$$

Superficie: $(x-3)^2 - y^2 + (z-2)^2 = 5$, dos $+$ y un $-$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{H = 1,\ G = -1}}$: hiperboloide de una hoja de revolución, eje paralelo al eje $y$ (la recta $x = 3$, $z = 2$).

**b)** $y^2 + (z - 2)^2 = 5$: falta $x$.

> [!TIP]
> **Respuesta:** b) **cilindro circular** de radio $\sqrt5$, eje paralelo al eje $x$ (la recta $y = 0$, $z = 2$).

![](figuras/fig_p1_e4.png)

### P2 · Ej. 5 — Hiperboloide de dos hojas con traza equilátera; traza igual a un lugar complejo

> Consideremos $A(x-2)^2 + B(y+1)^2 - z^2 = 1$.
>
> a) Hallar $A, B$ para que represente un hiperboloide de dos hojas cuya traza con el plano $xy$ sea una hipérbola equilátera con eje focal horizontal y distancia focal $2\sqrt2$.
> b) Hallar $A, B$ para que la traza con el plano $z = 2$ tenga la misma gráfica que $\{w \in \mathbb{C} : |w - 2 + i| = 5\}$.

**a)** Traza con $z = 0$: $A(x-2)^2 + B(y+1)^2 = 1$. Hipérbola con eje focal horizontal: el término en $x$ es el positivo, $A > 0 > B$. Equilátera: $a = b$, así que $c^2 = 2a^2$. Distancia focal $2c = 2\sqrt2 \Rightarrow c = \sqrt2 \Rightarrow a^2 = 1$.

$$
(x - 2)^2 - (y + 1)^2 = 1 \quad\Longrightarrow\quad A = 1,\ B = -1
$$

La superficie queda $(x-2)^2 - (y+1)^2 - z^2 = 1$: **dos** signos $-$, hiperboloide de dos hojas (eje paralelo a $x$), como se pedía.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{A = 1,\ B = -1}}$.

**b)** Traza con $z = 2$: $A(x-2)^2 + B(y+1)^2 = 1 + 4 = 5$. El conjunto complejo: $|w - (2 - i)| = 5$ es la circunferencia de centro $(2,-1)$ y radio 5 (tema 5), $(x-2)^2 + (y+1)^2 = 25$. Dividiendo por 5: $\frac15(x-2)^2 + \frac15(y+1)^2 = 5$.

> [!TIP]
> **Respuesta:** b) ${\color{ForestGreen}\boxed{A = B = \tfrac15}}$.

**Tema 2.** $M(x+1)^2 + N(y-2)^2 - z^2 = 1$. a) $M = 1$, $N = -1$. b) Con $z = 3$, $M(x+1)^2 + N(y-2)^2 = 10$, y $|w + 1 - 2i| = 10$ es $(x+1)^2 + (y-2)^2 = 100$: $M = N = \frac{1}{10}$.

### P3 · Ej. 4 — Cilindro hiperbólico; hiperboloide de revolución

> Consideremos $A(x-2)^2 + B(y+1)^2 - z^2 = 1$.
>
> a) Hallar $A, B$ para que represente un cilindro de eje paralelo al eje de ordenadas cuya traza con el plano $xz$ sea una hipérbola equilátera. ¿Qué tipo de cilindro es?
> b) Identificar y graficar la superficie para $A = B = 0{,}25$.

**a)** Eje paralelo al eje $y$ (ordenadas): la $y$ no tiene que aparecer, ${\color{RoyalBlue}B = 0}$. Queda $A(x-2)^2 - z^2 = 1$, que es también la traza con $y = 0$. Equilátera: $\frac{1}{A} = 1$, $A = 1$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{A = 1,\ B = 0}}$: **cilindro hiperbólico** $(x-2)^2 - z^2 = 1$.

**b)** $\frac{(x-2)^2}{4} + \frac{(y+1)^2}{4} - z^2 = 1$: dos $+$ y un $-$, denominadores iguales en $x$ e $y$.

> [!TIP]
> **Respuesta:** b) **hiperboloide de una hoja de revolución**, eje paralelo al eje $z$ por $(2,-1)$; la traza con $z = 0$ es la circunferencia de radio 2.

![](figuras/fig_p3_e4.png)

### P4 · Ej. 4 — Traza circular y traza elíptica; cilindro

> Sea $(x-1)^2 + Ay^2 + B(z-3)^2 = 4$.
>
> a) Hallar $A, B$ para que la traza con el plano $y = 0$ sea una circunferencia, y la traza con el plano $x = 1$ sea la curva $(1,\ \cos\theta,\ 2\,\mathrm{sen}\,\theta + 3)$, $0 \le \theta < 2\pi$.
> b) Identificar y graficar la superficie para $A = 1$ y $B = 0$.

**a)** $y = 0$: $(x-1)^2 + B(z-3)^2 = 4$, circunferencia si ${\color{RoyalBlue}B = 1}$. $x = 1$: $Ay^2 + B(z-3)^2 = 4$. La curva: $y = \cos\theta$, $\frac{z-3}{2} = \mathrm{sen}\,\theta$, así que $y^2 + \frac{(z-3)^2}{4} = 1$, o sea $4y^2 + (z-3)^2 = 4$: $A = 4$ y $B = 1$, que coincide.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{A = 4,\ B = 1}}$: $\frac{(x-1)^2}{4} + y^2 + \frac{(z-3)^2}{4} = 1$, elipsoide de revolución de eje paralelo a $y$.

**b)** $(x-1)^2 + y^2 = 4$: falta $z$.

> [!TIP]
> **Respuesta:** b) **cilindro circular** de radio 2, eje paralelo al eje $z$ (la recta $x = 1$, $y = 0$).

![](figuras/fig_p4_e4.png)

### P5 · Ej. 4 — Traza circular y traza hiperbólica; elipsoide

> Misma superficie $(x-1)^2 + Ay^2 + B(z-3)^2 = 4$.
>
> a) Hallar $A, B$ para que la traza con el plano $z = 3$ sea una circunferencia, y la traza con el plano $y = 0$ sea la curva $(2\sec\theta + 1,\ 0,\ \mathrm{tg}\,\theta + 3)$, $0 \le \theta < 2\pi$, $\theta \neq \frac{\pi}{2}, \frac{3\pi}{2}$.
> b) Identificar y graficar la superficie para $A = B = 4$.

**a)** $z = 3$: $(x-1)^2 + Ay^2 = 4$, circunferencia si ${\color{RoyalBlue}A = 1}$. $y = 0$: $(x-1)^2 + B(z-3)^2 = 4$. La curva: $\frac{x-1}{2} = \sec\theta$, $z - 3 = \mathrm{tg}\,\theta$, así que $\frac{(x-1)^2}{4} - (z-3)^2 = 1$, o sea $(x-1)^2 - 4(z-3)^2 = 4$: $B = -4$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{A = 1,\ B = -4}}$: $\frac{(x-1)^2}{4} + \frac{y^2}{4} - (z-3)^2 = 1$, hiperboloide de una hoja de revolución, eje paralelo a $z$.

**b)** $(x-1)^2 + 4y^2 + 4(z-3)^2 = 4$, dividido por 4: $\frac{(x-1)^2}{4} + y^2 + (z-3)^2 = 1$.

> [!TIP]
> **Respuesta:** b) **elipsoide de revolución** de centro $(1, 0, 3)$, semiejes 2 (en $x$), 1 y 1; eje paralelo al eje $x$.

![](figuras/fig_p5_e4.png)

### P6 · Ej. 4 — Cuándo es un cono; traza elíptica y traza equilátera

> Sea $M(x+2)^2 + (y-3)^2 + N(z-2)^2 = L$.
>
> a) Hallar todos los valores de $L, M, N$ para que sea una superficie cónica.
> b) Para $L = 1$, hallar $M, N$ para que la traza con el plano $z = 2$ sea la curva $x^2 + 4y^2 + 4x - 24y + 36 = 0$, y la intersección con el plano $x + 2 = 0$ sea una hipérbola equilátera. Identificar la superficie.

**a)** Cono: término independiente 0 y los tres coeficientes no nulos, **sin** ser todos del mismo signo. El de $y$ es $+1$, así que alguno de $M$, $N$ tiene que ser negativo:

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{L = 0,\ M \neq 0,\ N \neq 0,\ \text{y } M < 0 \text{ o } N < 0}}$. (Con $M < 0 < N$ el eje es paralelo a $x$; con $N < 0 < M$, a $z$; con los dos negativos, a $y$.) Si $M, N > 0$ y $L = 0$, la ecuación da un solo punto, $(-2, 3, 2)$.

**b)** Completo cuadrados en la curva dada:

$$
(x^2 + 4x) + 4(y^2 - 6y) + 36 = (x+2)^2 - 4 + 4(y-3)^2 - 36 + 36 = 0 \;\Rightarrow\; \frac{(x+2)^2}{4} + (y-3)^2 = 1
$$

La traza con $z = 2$ es $M(x+2)^2 + (y-3)^2 = 1$: ${\color{RoyalBlue}M = \tfrac14}$. Con $x = -2$: $(y-3)^2 + N(z-2)^2 = 1$, equilátera si $N = -1$.

> [!TIP]
> **Respuesta:** b) ${\color{ForestGreen}\boxed{M = \tfrac14,\ N = -1}}$: $\frac{(x+2)^2}{4} + (y-3)^2 - (z-2)^2 = 1$, **hiperboloide de una hoja** (elíptico, no de revolución), eje paralelo a $z$.

### P7 · Ej. 4 — Cilindro elíptico; traza hiperbólica parametrizada

> Consideremos $A(x+2)^2 + B(y-1)^2 + z^2 = 1$.
>
> a) Hallar $A, B$ para que represente un cilindro elíptico de eje paralelo al eje de abscisas.
> b) Para $A = -2$ y $B = 1$, dar una parametrización y graficar la traza de la superficie con el plano $z = 0$.

**a)** Eje paralelo a $x$ (abscisas): no aparece $x$, $A = 0$. Queda $B(y-1)^2 + z^2 = 1$: elipse si $B > 0$, y **no** circunferencia si $B \neq 1$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{A = 0,\ B > 0,\ B \neq 1}}$ (con $B = 1$ el cilindro es circular).

**b)** $z = 0$: $-2(x+2)^2 + (y-1)^2 = 1$, o sea $(y-1)^2 - \frac{(x+2)^2}{1/2} = 1$. Hipérbola de centro $(-2, 1)$, eje focal vertical (el término positivo es el de $y$), $a = 1$, $b = \frac{1}{\sqrt2}$. El $\sec$ va en la variable del eje focal:

> [!TIP]
> **Respuesta:** b) $x = -2 + \frac{1}{\sqrt2}\,\mathrm{tg}\, t$, $y = 1 + \sec t$, $z = 0$, con $t \in [0, 2\pi)$, $t \neq \frac{\pi}{2}, \frac{3\pi}{2}$. (La superficie, $-2(x+2)^2 + (y-1)^2 + z^2 = 1$, es un hiperboloide de una hoja de eje paralelo a $x$.)

![](figuras/fig_p7_e4.png)

<!-- salto-pagina -->

## Tema 5 — Números complejos y lugares geométricos

### Lo que hay que saber

**Forma binómica.** $z = x + iy$ con $x, y$ reales e $i^2 = -1$. $\mathrm{Re}(z) = x$ e $\mathrm{Im}(z) = y$; **las dos son números reales** ($\mathrm{Im}(2 - 3i) = -3$, no $-3i$). Cada $z$ es el punto $(x, y)$ del plano.

**Conjugado y módulo.**

$$
\bar z = x - iy, \qquad |z| = \sqrt{x^2 + y^2}
$$

| Expresión | En $x$, $y$ |
|---|---|
| $z + \bar z$ | $2x$ |
| $z - \bar z$ | $2iy$ |
| $z\,\bar z$ | $x^2 + y^2 = \lvert z\rvert^2$ |
| $iz = i(x + iy)$ | $-y + ix$, así que $\mathrm{Re}(iz) = -y$, $\mathrm{Im}(iz) = x$ |
| $\mathrm{Im}(\bar z)$ | $-y$ |

**El módulo es una distancia.** $|z - z_0|$ es la distancia del punto $z$ al punto $z_0$. Entonces:

- $|z - z_0| = r$: circunferencia de centro $z_0$ y radio $r$.
- $|z - z_0| \le r$: el círculo (disco) con su borde; $\ge r$: lo de afuera, con el borde.

Para leer el centro hay que escribirlo como **resta**: $|z - 1 - i| = |z - (1 + i)|$, centro $(1, 1)$; $|z - 2 + i| = |z - (2 - i)|$, centro $(2, -1)$; $|z + 1 - 2i| = |z - (-1 + 2i)|$, centro $(-1, 2)$.

**Método general para los lugares geométricos.** Reemplazar $z = x + iy$, pasar todo a $x$ e $y$ con la tabla, simplificar y completar cuadrados (tema 3). Casi siempre sale una circunferencia, un círculo o una cónica, cortada por alguna condición sobre $\mathrm{Re}$, $\mathrm{Im}$ o el argumento.

**Forma polar y exponencial.** $z = r(\cos\varphi + i\,\mathrm{sen}\,\varphi) = r\,e^{i\varphi}$, con $r = |z|$ y $\varphi = \arg(z)$, el ángulo con el semieje real positivo (se toma $0 \le \arg z < 2\pi$). El 0 no tiene argumento. Condiciones típicas:

| Condición | Región |
|---|---|
| $0 \le \arg z \le \frac{\pi}{2}$ | primer cuadrante con sus dos semiejes, sin el origen |
| $0 \le \arg z \le \pi$ | semiplano superior $y \ge 0$, sin el origen |
| $\pi \le \arg z < 2\pi$ | semiplano inferior, con el semieje real negativo y sin el positivo |

Valores que conviene tener: $e^{i\pi} = -1$, $e^{i\pi/2} = i$, $|e^{i\varphi}| = 1$.

**Potencias y raíces (De Moivre).** Al multiplicar, los módulos se multiplican y los argumentos se suman: $z^n = r^n e^{in\varphi}$. Las **raíces $n$-ésimas** de $w = R\,e^{i\theta}$ son $n$ números:

$$
z_k = \sqrt[n]{R}\; e^{\,i\frac{\theta + 2k\pi}{n}}, \qquad k = 0, 1, \dots, n-1
$$

Están sobre la circunferencia de radio $\sqrt[n]{R}$, separadas $\frac{2\pi}{n}$: los vértices de un polígono regular.

**Parametrizar una circunferencia y su sentido.** $z(t) = z_0 + r\,e^{it}$, o sea $(x_0 + r\cos t,\ y_0 + r\,\mathrm{sen}\, t)$, la recorre en sentido **antihorario** al crecer $t$. Con $e^{-it}$, $(x_0 + r\cos t,\ y_0 - r\,\mathrm{sen}\, t)$, en sentido **horario**.

### R · Ej. 5 — Semicircunferencia recorrida en sentido horario

> En el plano complejo se define la región dada por $|z - 1 - i| = 1$, $\mathrm{Im}(z) \le 1$. Dar una parametrización que recorra la curva en sentido horario y graficar.

**Pasar a $x$, $y$.** $|z - (1 + i)| = 1$ es la circunferencia de centro $(1, 1)$ y radio 1: $(x-1)^2 + (y-1)^2 = 1$. $\mathrm{Im}(z) \le 1$ es $y \le 1$: la **mitad de abajo** (el centro está justo en $y = 1$). Es una curva, la semicircunferencia de extremos $(0, 1)$ y $(2, 1)$ que pasa por $(1, 0)$.

**Parametrización horaria.** Con $z(t) = 1 + i + e^{-it}$: $t = 0$ da $(2, 1)$; $t = \frac{\pi}{2}$ da $1 + i - i = 1$, el punto $(1, 0)$; $t = \pi$ da $(0, 1)$. Va de derecha a izquierda pasando por abajo, que alrededor del centro es el sentido horario.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{z(t) = 1 + i + e^{-it},\ t \in [0, \pi]}}$, o sea $(x, y) = (1 + \cos t,\ 1 - \mathrm{sen}\, t)$.

![](figuras/fig_r_e5.png)

> [!CAUTION]
> **Ojo:** la parametrización usual $(1 + \cos t,\ 1 + \mathrm{sen}\, t)$ con $t \in [\pi, 2\pi]$ recorre la misma semicircunferencia, pero en sentido **antihorario**. Comprobar el sentido evaluando tres valores de $t$.

### P1 · Ej. 5 — Círculo en el primer cuadrante

> Representar en el plano complejo todos los $z$ cuyo argumento está entre $0$ y $\frac{\pi}{2}$ y que satisfacen $z + \bar z + |z - 2 + i|^2 + \mathrm{Im}(2 - 3i) \le \mathrm{Re}(i + 4)$.

**Término por término.** $z + \bar z = 2x$; $|z - (2 - i)|^2 = (x - 2)^2 + (y + 1)^2$; $\mathrm{Im}(2 - 3i) = -3$; $\mathrm{Re}(i + 4) = 4$.

$$
\begin{aligned}
2x + x^2 - 4x + 4 + y^2 + 2y + 1 - 3 &\le 4 \\
x^2 - 2x + y^2 + 2y - 2 &\le 0 \\
(x - 1)^2 + (y + 1)^2 &\le 4
\end{aligned}
$$

Círculo de centro $(1, -1)$ y radio 2. El argumento entre $0$ y $\frac{\pi}{2}$ deja el primer cuadrante, sin el origen. Cortes con los ejes: con $y = 0$, $(x-1)^2 = 3$, $x = 1 + \sqrt3$; con $x = 0$, $(y+1)^2 = 3$, $y = -1 + \sqrt3$.

> [!TIP]
> **Respuesta:** la parte del círculo $(x-1)^2 + (y+1)^2 \le 4$ que está en el primer cuadrante: la limitan el eje real de $0$ a $1 + \sqrt3$, el eje imaginario de $0$ a $-1 + \sqrt3$ y el arco. El origen no va (no tiene argumento).

![](figuras/fig_p1_e5.png)

### P3 · Ej. 5 — Una ecuación en $\mathbb{C}$ que es una elipse

> Consideremos $4|z - 1|^2 + |z - 3i|^2 = 4 + [\mathrm{Re}(z)]^2 - 4\,\mathrm{Im}(z)\,\mathrm{Im}(\bar z)$.
>
> a) Representar en el plano complejo el conjunto solución. b) Dar una parametrización de la curva obtenida.

**Izquierda.** $4\big[(x-1)^2 + y^2\big] + x^2 + (y-3)^2 = 4x^2 - 8x + 4 + 4y^2 + x^2 + y^2 - 6y + 9 = 5x^2 - 8x + 5y^2 - 6y + 13$.

**Derecha.** $\mathrm{Im}(\bar z) = -y$, así que $-4\,y\,(-y) = 4y^2$: queda $4 + x^2 + 4y^2$.

$$
\begin{aligned}
5x^2 - 8x + 5y^2 - 6y + 13 &= 4 + x^2 + 4y^2 \\
4x^2 - 8x + y^2 - 6y + 9 &= 0 \\
4(x-1)^2 - 4 + (y-3)^2 - 9 + 9 &= 0 \\
(x - 1)^2 + \frac{(y - 3)^2}{4} &= 1
\end{aligned}
$$

> [!TIP]
> **Respuesta:** a) **elipse** de centro $(1, 3)$, semiejes 1 (horizontal) y 2 (vertical). b) $(x, y) = (1 + \cos t,\ 3 + 2\,\mathrm{sen}\, t)$, $t \in [0, 2\pi)$.

![](figuras/fig_p3_e5.png)

### P4 · Ej. 5 — Medio círculo

> Representar todos los $z$ que satisfacen $|z - 3|^2 - 2\,\mathrm{Re}(iz) \le 0$ y $\mathrm{Re}(z) \ge 3$.

$\mathrm{Re}(iz) = -y$, así que $-2\,\mathrm{Re}(iz) = 2y$:

$$
(x - 3)^2 + y^2 + 2y \le 0 \;\Rightarrow\; (x - 3)^2 + (y + 1)^2 \le 1
$$

> [!TIP]
> **Respuesta:** la mitad derecha ($x \ge 3$) del círculo de centro $(3, -1)$ y radio 1, con todo su borde.

![](figuras/fig_p4_e5.png)

### P5 · Ej. 5 — Exterior de una circunferencia en el semiplano superior

> Representar todos los $z$ que satisfacen $|3i - z|^2 - 4\,\mathrm{Im}(iz) \ge 0$ y $0 \le \arg(z) \le \pi$.

$|3i - z| = |z - 3i|$ (distancia, da igual el orden): $x^2 + (y-3)^2$. $\mathrm{Im}(iz) = x$:

$$
x^2 - 4x + (y - 3)^2 \ge 0 \;\Rightarrow\; (x - 2)^2 + (y - 3)^2 \ge 4
$$

> [!TIP]
> **Respuesta:** los puntos del semiplano $y \ge 0$ (sin el origen) que están **fuera** de la circunferencia de centro $(2, 3)$ y radio 2, o sobre ella. La circunferencia toca el eje imaginario en $(0, 3)$ y no llega al eje real.

![](figuras/fig_p5_e5.png)

### P6 · Ej. 5 — Raíces cuartas

> Hallar y representar todos los $z$ que satisfacen $z^4 = i - 1$ y $\pi \le \arg(z) < 2\pi$.

**Forma exponencial de $-1 + i$.** Módulo $\sqrt{1 + 1} = \sqrt2$; está en el segundo cuadrante sobre la bisectriz: argumento $\frac{3\pi}{4}$. Entonces $-1 + i = \sqrt2\,e^{i\,3\pi/4}$.

**Raíces.** Módulo $\sqrt[4]{\sqrt2} = 2^{1/8}$; argumentos $\frac{3\pi/4 + 2k\pi}{4} = \frac{3\pi}{16} + k\,\frac{\pi}{2}$:

$$
k = 0: \tfrac{3\pi}{16} \qquad k = 1: \tfrac{11\pi}{16} \qquad k = 2: {\color{RoyalBlue}\tfrac{19\pi}{16}} \qquad k = 3: {\color{RoyalBlue}\tfrac{27\pi}{16}}
$$

Entre $\pi = \frac{16\pi}{16}$ y $2\pi = \frac{32\pi}{16}$ quedan las dos últimas.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{z = 2^{1/8}\,e^{i\,19\pi/16}}}$ y ${\color{ForestGreen}\boxed{z = 2^{1/8}\,e^{i\,27\pi/16}}}$.

![](figuras/fig_p6_e5.png)

### P7 · Ej. 5 — Franja de un círculo

> Representar el conjunto de todos los $z$ que verifican $z\bar z + z + \bar z \le |3e^{i\pi}|$ y $-1 \le \mathrm{Im}(z) \le 1$.

$z\bar z = x^2 + y^2$, $z + \bar z = 2x$, $|3e^{i\pi}| = 3\,|e^{i\pi}| = 3$:

$$
x^2 + 2x + y^2 \le 3 \;\Rightarrow\; (x + 1)^2 + y^2 \le 4
$$

> [!TIP]
> **Respuesta:** la franja $-1 \le y \le 1$ del círculo de centro $(-1, 0)$ y radio 2.

![](figuras/fig_p7_e5.png)

<!-- salto-pagina -->

## Apéndice A — Hoja de fórmulas

**Transformaciones lineales.**

- $[T(v)]_{B'} = M_{BB'}(T)\,[v]_B$; columna $j$ de $M$ = coordenadas de $T(b_j)$ en $B'$. Al final, **volver de coordenadas a vectores**.
- $\dim V = \dim\mathrm{Nu}(T) + \dim\mathrm{Im}(T)$; $\dim\mathrm{Im}(T) = \mathrm{rango}(M)$.
- Mono: $\mathrm{Nu} = \{0\}$. Epi: $\mathrm{Im} = W$. Iso: las dos ($\det M \neq 0$). No hay mono si $\dim V > \dim W$, ni epi si $\dim V < \dim W$.
- Preimagen: $\{v : T(v) = w\} = v_0 + \mathrm{Nu}(T)$.
- Definir $F$ con núcleo e imagen dados: chequear dimensiones, completar la base del núcleo, mandar el núcleo a 0 y el resto a una base de la imagen.

**Autovalores.**

- $Av = \lambda v$, $v \neq 0$. $\chi_A(\lambda) = \det(A - \lambda I)$. $S_\lambda = \mathrm{Nu}(A - \lambda I)$.
- $1 \le m_g \le m_a$; $m_g = n - \mathrm{rango}(A - \lambda I)$.
- Diagonalizable $\iff m_g = m_a$ para todo $\lambda$. Autovalores distintos $\Rightarrow$ diagonalizable. $P^{-1}AP = D$: columnas de $P$ = autovectores.
- $\det A = \chi_A(0) =$ producto de autovalores: inversible $\iff 0$ no es autovalor. Triangular: autovalores en la diagonal.

**Cónicas.**

- Elipse $\frac{(x-h)^2}{a^2} + \frac{(y-k)^2}{b^2} = 1$, $c^2 = a^2 - b^2$; hipérbola $\frac{(x-h)^2}{a^2} - \frac{(y-k)^2}{b^2} = 1$, $c^2 = a^2 + b^2$, equilátera $a = b$; parábola $(y-k)^2 = 4p(x-h)$, foco $(h + p, k)$.
- Parametrizaciones: $(h + a\cos t,\ k + b\,\mathrm{sen}\,t)$; $(h + a\sec t,\ k + b\,\mathrm{tg}\,t)$; $\left(h + \frac{t^2}{4p},\ k + t\right)$.
- $Ax^2 + Bxy + Cy^2 + \dots$: $M = \begin{pmatrix} A & B/2 \\ B/2 & C \end{pmatrix}$. $\det M > 0$ elíptico, $< 0$ hiperbólico, $= 0$ parabólico.
- Rotación: $P$ = autovectores normalizados de $M$, $\det P = 1$; $(x, y)^t = P\,(x', y')^t$; queda $\lambda_1 x'^2 + \lambda_2 y'^2$. Después completar cuadrados (traslación).

**Cuádricas** (con «$= 1$»):

- $+++$ elipsoide; $++-$ hiperboloide de una hoja; $+--$ de dos hojas; $++-$ con «$= 0$» cono; falta una variable: cilindro paralelo a ella; una variable lineal: paraboloide.
- Dos coeficientes iguales: de revolución alrededor del eje restante.
- Plano $xy$: $z = 0$; plano $xz$: $y = 0$; plano $yz$: $x = 0$.
- $\cos^2 + \mathrm{sen}^2 = 1$ (elipse), $\sec^2 - \mathrm{tg}^2 = 1$ (hipérbola). Misma curva $\iff$ ecuaciones proporcionales.

**Complejos.**

- $z + \bar z = 2x$, $z\bar z = x^2 + y^2$, $\mathrm{Re}(iz) = -y$, $\mathrm{Im}(iz) = x$, $\mathrm{Im}(\bar z) = -y$.
- $|z - z_0| = r$: circunferencia de centro $z_0$ (escribir siempre como resta).
- $z = r\,e^{i\varphi}$; $e^{i\pi} = -1$. Raíces: $\sqrt[n]{R}\,e^{i(\theta + 2k\pi)/n}$, $k = 0, \dots, n-1$.
- $z_0 + r e^{it}$ antihorario; $z_0 + r e^{-it}$ horario.

<!-- salto-pagina -->

## Apéndice B — Resultados

Por parcial, en el orden de los ejercicios del examen (entre corchetes, el tema de este documento).

- **R.** 1 [T1] a) $\mathrm{Nu} = \mathrm{gen}\{(2,-1,-1)\}$, dimensión 1; b) $(3,0,-1) + \beta(2,-1,-1)$. 2 [T2] $k = 3$; diagonalizable. 3 [T3] $\frac{x''^2}{2} - \frac{y''^2}{2} = 1$, hipérbola equilátera de centro $(1,0)$. 4 [T4] $A = -2$, $B = -68$; hiperboloide de una hoja de revolución, eje $y$. 5 [T5] $1 + i + e^{-it}$, $t \in [0,\pi]$.
- **P1.** 1 [T1] a) $k = 1$; b) no existe. 2 [T2] a) $h = 0$, $k = 0$; b) $\{(1,0,0),\,(-1,2,6),\,(1,2,-2)\}$. 3 [T3] a) F (conjunto vacío); b) V. 4 [T4] a) $H = 1$, $G = -1$; b) cilindro circular de eje paralelo a $x$. 5 [T5] la parte de $(x-1)^2 + (y+1)^2 \le 4$ en el primer cuadrante.
- **P2.** 1 [T1] $p = -x^2 + x + 3$. 2 [T1] a) $F(x,y) = (x,\ y,\ 3x+y)$; b) no. 3 [T2] a) todo $k$; b) $k = 3$. 4 [T3] a) $(-1 + \cos t,\ 3 + 2\,\mathrm{sen}\,t)$; b) no. 5 [T4] a) $A = 1$, $B = -1$; b) $A = B = \frac15$.
- **P3.** 1 [T1] $\mathrm{Nu} = \mathrm{gen}\{x^2 - x + 1\}$; $\mathrm{Im} = \mathrm{gen}\{(1,1,0),\,(3,-1,4)\}$. 2 [T1] a) $F = (y - 3x,\ z + 3x)$; b) no. 3 [T2] a) diagonalizable; b) no inversible. 4 [T4] a) $A = 1$, $B = 0$, cilindro hiperbólico; b) hiperboloide de una hoja. 5 [T5] elipse $(x-1)^2 + \frac{(y-3)^2}{4} = 1$.
- **P4.** 1 [T1] a) todo $k$; b) $(4,0)$. 2 [T1] $F = b(x^2-2) + c(x-3)$. 3 [T2] $a = 1$, $b = 3$. 4 [T4] a) $A = 4$, $B = 1$; b) cilindro circular de eje paralelo a $z$. 5 [T5] mitad $x \ge 3$ de $(x-3)^2 + (y+1)^2 \le 1$.
- **P5.** 1 [T1] a) no existe; b) $(0,1,2)$. 2 [T1] $F(p) = (a + 3b + 2c)\,I$. 3 [T2] $a = 1$, $b = 3$; diagonalizable. 4 [T4] a) $A = 1$, $B = -4$; b) elipsoide de revolución. 5 [T5] $(x-2)^2 + (y-3)^2 \ge 4$ con $y \ge 0$.
- **P6.** 1 [T1] a) $k \neq -1$; b) $\begin{pmatrix} 0 & -1 & 3 \\ 0 & 1 & 0 \\ 1 & 1 & -1 \end{pmatrix}$. 2 [T1] $F = (x - y - 2z)(1,0,-1)$. 3 [T2] $a \neq 0$. 4 [T4] a) $L = 0$, $M, N \neq 0$, alguno negativo; b) $M = \frac14$, $N = -1$, hiperboloide de una hoja. 5 [T5] $2^{1/8}e^{i19\pi/16}$ y $2^{1/8}e^{i27\pi/16}$.
- **P7.** 1 [T1] a) $k \neq 3$; b) $\{2 - x + x^2\}$. 2 [T1] a) $\{(1,0),\,(0,1)\}$; b) $(\alpha,\ 3\alpha - 2,\ 3 - \alpha)$. 3 [T2] a) V; b) V. 4 [T4] a) $A = 0$, $B > 0$, $B \neq 1$; b) $\left(-2 + \frac{1}{\sqrt2}\,\mathrm{tg}\,t,\ 1 + \sec t\right)$. 5 [T5] franja $-1 \le y \le 1$ de $(x+1)^2 + y^2 \le 4$.


<!-- solo-md -->

---

*Fuentes:* los ocho parciales en `fuentes/` (locales, no versionados; nombres del campus en la introducción). Programa de la materia (`material_catedra/programa.pdf`, Unidades VI a IX). Las respuestas del P7 se cotejaron con las que trae el propio PDF de la cátedra.

<!-- /solo-md -->
