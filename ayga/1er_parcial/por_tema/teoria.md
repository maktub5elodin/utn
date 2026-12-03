<!-- Texto propio del documento por tema: introducción y «Lo que hay que saber» de cada tema.
     armar_por_tema.py lo parte por las marcas «bloque» y lo intercala con los ejercicios,
     que extrae de ../por_parcial/Parciales_1er_Parcial.md. Este archivo no se compila solo. -->

<!-- bloque: INTRO -->

Los siete parciales modelo del 1er parcial que hay en el campus (2019–2022), resueltos y agrupados **por tema**. Cada tema empieza con la teoría **desde cero**, la justa para resolver los ejercicios, y sigue con todos los ejercicios de ese tema, en orden cronológico.

> [!NOTE]
> **El 1er parcial rendido el 08/08/2026 repitió el examen P1, del 13/05/2019.** La foto que se tiene de los enunciados (`fuentes/2026-08-08_parcial_rendido_foto.jpg`) coincide con su Tema 2; no se sabe con certeza qué tema tocó. En cada tema, los ejercicios del P1 van primero y llevan esa marca; los números de la foto están en el apartado «Tema 2 del examen», al final de cada uno. La cátedra reutiliza sus modelos: vale la pena hacerlos todos.

**Cómo es el parcial.** Cinco ejercicios: el 1 y el 2 de **geometría** (rectas, planos, haz, distancias), el 3 de **determinantes**, el 4 de **espacios vectoriales** (casi siempre verdadero o falso) y el 5 de **subespacios** (intersección, suma, complemento ortogonal). Se aprueba con tres bien resueltos y se promociona con cuatro. Se rinde **sin calculadora**: todas las cuentas están hechas a mano, con los productos vectoriales y los determinantes desarrollados término a término. Todas las respuestas tienen que estar justificadas.

{{TABLA_TEMAS}}

| Código | Fecha | Instancia | Temas del examen | Nombre en el campus |
|--|---|-----|--|------|
| P1 | 13/05/2019 | 1er parcial (T.M.) — **repetido el 08/08/2026** | 1 y 2 | «Primer Parcial lu-ju.pdf» |
| P2 | 12/08/2019 | 1er parcial (T.T.) | 1 | «Primer Parcial Lu.pdf» |
| P3 | 13/08/2019 | 1er parcial (T.M.) | 1 y 2 | «Primer Parcial Ma.pdf» |
| P4 | 14/08/2019 | 1er parcial (T.M.) | 1 y 2 | «Primer Parcial Mi.pdf» |
| P5 | 03/12/2019 | recuperatorio (T.M.) | 1 y 2 | «Recu 1 Primer Parcial Ma.pdf» |
| P6 | 09/12/2019 | recuperatorio (T.T.) | 1 | «Recu 1 Primer Parcial Lu.pdf» |
| P7 | 11/07/2022 | 1er parcial (T.T.) | 1 | «Primer Parcial Lu2.pdf» |

En `fuentes/` están renombrados por fecha (`AAAA-MM-DD_turno_instancia.pdf`). Algunos PDFs traen dos **temas del examen**: el mismo examen con otros números o con las variables permutadas. El Tema 1 del examen se resuelve completo; el Tema 2, al final de cada ejercicio, abreviado, con todas las cuentas que cambian. (En este documento «Tema 1», «Tema 2»… son además los capítulos; cuando se habla de la versión del examen, se dice «Tema 2 del examen».)

Algunos ejercicios tocan dos temas (por ejemplo, un plano en el inciso a y la posición de dos rectas en el b). Van una sola vez, en el tema principal, y al principio del otro tema hay una lista «También en otros temas».

![](../por_parcial/figuras/fig_frecuencia_temas.png)

Las fórmulas están juntas en el apéndice A y las respuestas de todos los ejercicios, por parcial, en el apéndice B.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final. En las figuras, verde es lo que se pide y rojo una distancia.

<!-- bloque: REC -->

**Vectores: las tres operaciones que se usan.** Con $\vec u = (u_1, u_2, u_3)$ y $\vec v = (v_1, v_2, v_3)$:

- **Producto escalar** $\vec u \cdot \vec v = u_1v_1 + u_2v_2 + u_3v_3$, un número. Es $0$ si y solo si $\vec u \perp \vec v$. La **norma** es $|\vec u| = \sqrt{\vec u \cdot \vec u}$.
- **Producto vectorial** $\vec u \times \vec v$, un vector **perpendicular a los dos**; su norma es el área del paralelogramo que forman. Es $\vec 0$ si y solo si $\vec u \parallel \vec v$. Se calcula como un determinante con $\vec\imath, \vec\jmath, \vec k$ en la primera fila (apéndice A); la componente del medio lleva el signo cambiado.
- **Producto mixto** $[\vec u, \vec v, \vec w] = (\vec u \times \vec v) \cdot \vec w$, el determinante de $3 \times 3$ con los tres vectores como filas. En valor absoluto es el volumen del paralelepípedo; es $0$ si y solo si los tres vectores están en un mismo plano.

**Ecuaciones de una recta.** Una recta queda determinada por un punto $A$ y una dirección $\vec u \neq \vec 0$. Hay tres formas de darla, y en cada una hay que saber **leer el punto y la dirección**:

| Forma | Ejemplo | Punto y dirección |
|---|---|---|
| Vectorial / paramétrica | $(x, y, z) = (1, 0, 0) + \lambda(1, -3, 1)$ | se leen directo |
| Simétrica | $\dfrac{x - 1}{2} = \dfrac{y + 7}{3} = -z$ | numeradores $x - x_0$, denominadores $u_i$: $(1, -7, 0)$ y $(2, 3, -1)$ |
| Intersección de dos planos | $\begin{cases} x + y - z = 0 \\ 3x + 4z = 5 \end{cases}$ | dirección $= \vec n_1 \times \vec n_2$; punto: fijar una variable y resolver |

Dos trampas de la forma simétrica: $-z$ es $\frac{z - 0}{-1}$ (dirección $-1$), y $2y$ es $\frac{y}{1/2}$ (dirección $\tfrac12$, no 2). Para pasar a paramétricas, se iguala todo a $t$: $x = 1 + 2t$, $y = -7 + 3t$, $z = -t$.

**Posición relativa de dos rectas.** Con $r_1$ (punto $P_1$, dirección $\vec u_1$) y $r_2$ (punto $P_2$, dirección $\vec u_2$):

| Posición | Direcciones | Producto mixto $[\vec u_1, \vec u_2, \overrightarrow{P_1P_2}]$ | Distancia |
|---|---|---|---|
| Coincidentes | paralelas | $0$ | $0$ |
| Paralelas distintas | paralelas | $0$ | $> 0$ |
| **Concurrentes** (se cortan en un punto) | no paralelas | $0$ | $0$ |
| **Alabeadas** (se cruzan sin tocarse) | no paralelas | $\neq 0$ | $> 0$ |

**Coplanares** son las que están en un mismo plano: todas menos las alabeadas. El orden para clasificar es siempre el mismo: 1) ¿las direcciones son proporcionales? 2) el producto mixto. «$d(r_1, r_2) = 0$» quiere decir que se cortan (o coinciden).

**Punto de corte.** Si una recta está en paramétricas y la otra como intersección de planos, se reemplaza la paramétrica en las ecuaciones de los planos: cada ecuación da una condición. Si las dos están en paramétricas, se igualan con **dos parámetros distintos** ($t$ y $\lambda$) y se resuelve un sistema de tres ecuaciones con dos incógnitas: la tercera ecuación tiene que cerrar. Antes de hacer cuentas conviene mirar los datos: si un punto de una recta cumple la otra, ya se cortan.

**Distancias.** Con $A$ un punto de la recta $r$ y $\pi: ax + by + cz + d = 0$:

$$
d(P, \pi) = \frac{|a x_0 + b y_0 + c z_0 + d|}{\sqrt{a^2 + b^2 + c^2}}
\qquad
d(P, r) = \frac{\left|\overrightarrow{AP} \times \vec u\right|}{|\vec u|}
\qquad
d(r_1, r_2) = \frac{\left|[\vec u_1,\ \vec u_2,\ \overrightarrow{P_1P_2}]\right|}{|\vec u_1 \times \vec u_2|}
$$

- La de punto a recta es «área del paralelogramo dividida por la base».
- La de dos rectas es «volumen dividido por el área de la base» y **solo sirve si no son paralelas** (si lo son, el denominador es $0$). Entre rectas paralelas: distancia de un punto de una a la otra.
- **Recta y plano:** si $\vec u \cdot \vec n \neq 0$, la recta corta al plano y la distancia es $0$; si $\vec u \cdot \vec n = 0$, son paralelos y se usa la distancia de un punto de la recta al plano.
- **Dos planos paralelos** escritos con la misma normal, $\vec n \cdot X + D_1 = 0$ y $\vec n \cdot X + D_2 = 0$: $d = \dfrac{|D_1 - D_2|}{|\vec n|}$.
- Si la incógnita está adentro de la distancia, conviene elevar al cuadrado ($d^2 = \dots$) para no arrastrar raíces. Al despejar un valor absoluto o un cuadrado suelen salir **dos** respuestas: hay que darlas a las dos.

<!-- bloque: PLANO -->

**Ecuaciones de un plano.** Un plano queda determinado por un punto y un **vector normal** $\vec n$ (perpendicular al plano).

- **Implícita:** $ax + by + cz + d = 0$; la normal se lee en los coeficientes, $\vec n = (a, b, c)$. Multiplicar toda la ecuación por un número no cambia el plano.
- **Vectorial / paramétrica:** $(x, y, z) = P_0 + \alpha\,\vec v_1 + \beta\,\vec v_2$, con $\vec v_1$, $\vec v_2$ no paralelos (dos direcciones **contenidas** en el plano). Para pasar a la implícita: $\vec n = \vec v_1 \times \vec v_2$, y $d$ sale de reemplazar $P_0$.

**Receta.** Casi todo ejercicio de planos es: 1) hallar la normal a partir de las condiciones; 2) hallar $d$ con un punto. Cada condición se traduce en algo sobre $\vec n$:

| Condición sobre el plano | Se traduce en |
|---|---|
| contiene a la recta $r$ (dirección $\vec u$) | $\vec n \perp \vec u$, y el plano pasa por un punto de $r$ |
| es paralelo a un eje | $\vec n \perp$ dirección del eje: falta esa variable en la ecuación |
| es perpendicular (ortogonal) a otro plano $\pi'$ | $\vec n \perp \vec n'$, o sea $\vec n \cdot \vec n' = 0$ |
| es perpendicular (ortogonal) a una recta | $\vec n \parallel \vec u$: la dirección de la recta es la normal |
| es paralelo a otro plano | la misma normal; solo cambia $d$ |
| pasa por el origen | $d = 0$ |

Con dos direcciones perpendiculares a la normal, $\vec n$ es su producto vectorial. Si solo hay ecuaciones como $\vec n \cdot \vec n' = 0$, se escribe $\vec n = (p, q, s)$ y se despeja.

**Ejes.** Eje de **abscisas** $= x$, dirección $(1, 0, 0)$; eje de **ordenadas** $= y$, $(0, 1, 0)$; eje de **cotas** $= z$, $(0, 0, 1)$. Un plano paralelo al eje $x$ no tiene $x$ en su ecuación (ej.: $y + 3z + 7 = 0$).

**Si el dato tiene un parámetro**, la condición del enunciado es la que lo fija: «el plano ortogonal a $L$ que contiene a $r$» solo existe si la dirección de $L$ es perpendicular a la de $r$, y eso da el valor del parámetro.

**Planos a una distancia dada.** Un plano que no es paralelo a $\pi$ lo corta (distancia $0$). Entonces los planos a distancia $d > 0$ de $\pi$ son paralelos: misma normal, y $\frac{|D - D_\pi|}{|\vec n|} = d$ da **dos** valores de $D$, uno de cada lado. Lo mismo con «a distancia $d$ de un punto»: el valor absoluto da dos planos. Si preguntan «¿es único?», la respuesta es no.

La distancia de un punto a un plano y entre planos paralelos está en el Tema 1.

<!-- bloque: HAZ -->

**Haz de planos.** Dados dos planos que se cortan, $\pi_1: a_1x + b_1y + c_1z + d_1 = 0$ y $\pi_2: a_2x + b_2y + c_2z + d_2 = 0$, el **haz** es

$$
\alpha\,(a_1x + b_1y + c_1z + d_1) + \beta\,(a_2x + b_2y + c_2z + d_2) = 0, \qquad (\alpha, \beta) \neq (0, 0)
$$

Son **todos los planos que contienen a la recta** $\pi_1 \cap \pi_2$: cualquier punto de esa recta anula los dos paréntesis. Cuando el enunciado dice «el haz generado por la recta $r$» y $r$ está dada por dos ecuaciones, se usan esas dos. Con $\alpha = 0,\ \beta = 1$ el plano del haz es $\pi_2$; con $\alpha = 1,\ \beta = 0$, $\pi_1$.

**Elegir un plano del haz.** Una condición más alcanza, porque solo importa la **proporción** $\alpha : \beta$ (multiplicar los dos por el mismo número da el mismo plano):

- **pasa por un punto $P$:** se reemplaza $P$ en cada paréntesis; salen dos números, $p_1\alpha + p_2\beta = 0$, y se elige un par que cumpla (por ejemplo $\alpha = p_2$, $\beta = -p_1$). Siempre verificar con $P$ el plano final.
- **pasa por el origen:** el mismo caso con $P = O$: queda $d_1\alpha + d_2\beta = 0$.
- **ordenada al origen $k$:** el plano corta al eje $y$ en $y = k$, o sea pasa por $(0, k, 0)$. (Abscisa al origen: $(k, 0, 0)$; cota al origen: $(0, 0, k)$.)
- **condición sobre la normal** (paralelo a una recta, perpendicular a otra…): se agrupa la ecuación por variable para leer la normal, $(\alpha a_1 + \beta a_2,\ \alpha b_1 + \beta b_2,\ \alpha c_1 + \beta c_2)$, y se le impone la condición.

**Proyección ortogonal de un punto sobre un plano.** $\mathrm{proy}_\pi(P)$ es el pie de la perpendicular desde $P$ a $\pi$: el punto de $\pi$ más cercano a $P$. Se halla en tres pasos:

1. Recta por $P$ con la dirección de la normal: $X = P + \lambda\,\vec n$.
2. Se reemplaza en la ecuación de $\pi$ y se despeja $\lambda$.
3. Ese $\lambda$ en la recta da el punto.

La recta del paso 1 es, además, **la recta ortogonal a $\pi$** que pasa por $P$ y por su proyección. La distancia $d(P, \pi)$ es la distancia de $P$ a ese pie.

**Proyección ortogonal de una recta sobre un plano.** Cada punto de la recta se proyecta por separado. En general sale otra recta; sale **un solo punto** únicamente si la recta es perpendicular al plano ($\vec u \parallel \vec n$), porque todos sus puntos caen en el mismo pie.

**Recta ortogonal a un plano por un punto dado.** Siempre existe y es única: punto dado, dirección $\vec n$.

<!-- bloque: DET -->

**Determinante.** Es un número asociado a una matriz cuadrada. Lo que importa: $\det A \neq 0$ si y solo si $A$ es **inversible**.

- $2 \times 2$: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
- $3 \times 3$: por **cofactores** (desarrollo por una fila o columna, con signos alternados $+\,-\,+$) o por la **regla de Sarrus** (apéndice A).
- $4 \times 4$: Sarrus **no vale**. Se hacen ceros en una columna con operaciones de fila (restarle a una fila un múltiplo de otra no cambia el determinante) y se desarrolla por esa columna.
- **Triangular o diagonal:** el determinante es el producto de la diagonal.

**Propiedades que se usan en todos los parciales** ($A, B \in \mathbb{R}^{n \times n}$):

$$
\det(AB) = \det A \cdot \det B \qquad \det(A^t) = \det A \qquad \det(A^{-1}) = \frac{1}{\det A} \qquad \det(\lambda A) = \lambda^n \det A
$$

La última es la que más se olvida: el escalar sale **elevado al tamaño de la matriz** ($\det(2B)$ con $B$ de $4 \times 4$ es $16 \det B$).

**Matriz armada con columnas de otra.** El ejercicio 3 casi siempre da algo como $B = (4A_1 - A_2 \mid hA_2 \mid A_2 - A_3)$, donde $A_j$ es la columna $j$ de $A$, y pide $\det B$ sin conocer $A$. Se usa que el determinante es lineal en cada columna:

1. **Factor:** si una columna está multiplicada por un número, el número sale afuera.
2. **Sumar o restar** a una columna un múltiplo de **otra columna que esté presente** no cambia el determinante. Así se limpian las columnas: si $A_2$ está sola en una columna, se le puede quitar $A_2$ a cualquier otra.
3. **Intercambiar** dos columnas cambia el signo.
4. Una columna repetida o nula da $\det = 0$.

Se termina con $\det B = (\text{número}) \cdot \det A$. Al limpiar, hay que fijarse que la columna que se suma esté **sola** en su lugar en ese momento: no se puede usar $A_2 - A_3$ para limpiar otra columna como si fuera $A_2$.

**Matriz ortogonal.** $A^tA = I$. Tomando determinantes, $(\det A)^2 = 1$: $\det A = \pm 1$.

**Rango.** Es la cantidad máxima de filas (o columnas) linealmente independientes. Se calcula **escalonando** con operaciones de fila, que no lo cambian: el rango es la cantidad de filas no nulas que quedan. Para $A \in \mathbb{R}^{n \times n}$: $\mathrm{rg}(A) = n \iff \det A \neq 0 \iff A$ inversible. «Singular» quiere decir no inversible.

**Sistemas lineales.** $AX = b$, con $A$ la matriz de coeficientes y $(A \mid b)$ la ampliada. Teorema de **Rouché–Frobenius** ($n$ = cantidad de incógnitas):

| | Condición | Soluciones |
|---|---|---|
| Compatible determinado (SCD) | $\mathrm{rg}(A) = \mathrm{rg}(A \mid b) = n$ | una sola |
| Compatible indeterminado (SCI) | $\mathrm{rg}(A) = \mathrm{rg}(A \mid b) < n$ | infinitas ($n - \mathrm{rg}$ variables libres) |
| Incompatible (SI) | $\mathrm{rg}(A) < \mathrm{rg}(A \mid b)$ | ninguna |

- **Sistema cuadrado:** si $\det A \neq 0$, es SCD para cualquier $b$. Si $\det A = 0$, puede ser SCI o SI: hay que mirar la ampliada.
- **Homogéneo** ($b = 0$): siempre tiene la solución $X = 0$, así que nunca es incompatible. Es SCD si $\det A \neq 0$ y SCI si $\det A = 0$. El conjunto solución es un subespacio: se despejan las variables y se escribe como generado.
- Si el sistema viene disfrazado, se pasa todo de un lado: $AX = B^tX$ es $(A - B^t)X = 0$; con $C = \lambda I$, $AC + A = (\lambda + 1)A$.

**Verdadero o falso.** Para que un «para todo» sea **falso** alcanza un contraejemplo (los más útiles: $I$, $-I$, la matriz nula). Para que sea **verdadero** hay que demostrarlo en general.

<!-- bloque: LI -->

**Espacios vectoriales que aparecen.** $\mathbb{R}^n$; $P_2$, los polinomios de grado $\le 2$ ($\dim P_2 = 3$); $\mathbb{R}^{2 \times 2}$, las matrices de $2 \times 2$ ($\dim = 4$). Un polinomio $c_0 + c_1x + c_2x^2$ se maneja como el vector $(c_0, c_1, c_2)$ de sus coeficientes, y una matriz de $2 \times 2$ como sus cuatro entradas: todas las cuentas se hacen como en $\mathbb{R}^3$ o $\mathbb{R}^4$.

**Combinación lineal y generado.** $\alpha_1 v_1 + \dots + \alpha_k v_k$ es una combinación lineal. $\mathrm{gen}\{v_1, \dots, v_k\}$ es el conjunto de todas ellas; es un subespacio.

**Pertenencia.** $w \in \mathrm{gen}\{v_1, \dots, v_k\}$ si existen $\alpha_i$ con $\alpha_1 v_1 + \dots + \alpha_k v_k = w$. Se plantea componente a componente (o coeficiente a coeficiente, o entrada a entrada): si el sistema es compatible, pertenece; si una ecuación no cierra, no.

**Independencia lineal.** $\{v_1, \dots, v_k\}$ es **linealmente independiente (LI)** si la única combinación que da $0$ es la trivial:

$$
\alpha_1 v_1 + \dots + \alpha_k v_k = 0 \implies \alpha_1 = \dots = \alpha_k = 0
$$

Si no, es **linealmente dependiente (LD)**: alguno es combinación de los otros y «sobra». Formas rápidas de decidirlo:

- **Dos vectores:** LI si y solo si no son proporcionales.
- **$n$ vectores en un espacio de dimensión $n$:** LI si y solo si el determinante que forman (sus coordenadas como filas) no es $0$. Con un parámetro, los valores que anulan el determinante son los que lo hacen LD.
- **En general:** el rango de la matriz que forman es la cantidad de vectores LI, y es $\dim \mathrm{gen}\{v_1, \dots, v_k\}$.
- **Vectores abstractos** (ej.: «si $\{u, v, w\}$ es LI, ¿$\{u,\ 2v + w,\ w - v\}$ es LI?»): se plantea la combinación nula de los nuevos, se reagrupa por $u$, $v$, $w$ y, como esos son LI, cada coeficiente es $0$. Si eso obliga a que todos los coeficientes sean $0$, los nuevos son LI.

**Base y dimensión.** Una **base** es un conjunto LI que genera todo el espacio; la **dimensión** es la cantidad de vectores de cualquier base. En un espacio de dimensión $n$, $n$ vectores LI ya son base (no hace falta comprobar que generan). Para dar la base de un generado, se sacan los vectores que sobran.

**Coordenadas en una base.** Si $B = \{b_1, b_2, b_3\}$ es base, todo $v$ se escribe **de una sola manera** como $v = \alpha_1 b_1 + \alpha_2 b_2 + \alpha_3 b_3$. Las **coordenadas** son esos números, en el orden de la base:

$$
[v]_B = (\alpha_1,\ \alpha_2,\ \alpha_3)
$$

Hay dos preguntas posibles. **Hallar las coordenadas:** plantear la combinación y resolver el sistema. **Dadas las coordenadas, hallar un dato que falta** (un vector de la base, un parámetro): reconstruir $v = \alpha_1 b_1 + \alpha_2 b_2 + \alpha_3 b_3$ con los números dados e igualar. Si el dato que se halla es un vector de la base, al final hay que comprobar que el conjunto **sigue siendo base**. El orden importa: cambiar el orden de la base cambia las coordenadas.

<!-- bloque: SUBESP -->

**Subespacio.** Un subconjunto $S$ de un espacio vectorial es **subespacio** si contiene al $0$ y es cerrado para la suma y el producto por escalares. En $\mathbb{R}^3$, los subespacios son: $\{0\}$, las rectas por el origen, los planos por el origen y $\mathbb{R}^3$.

**Dos maneras de describirlo** (hay que saber pasar de una a la otra):

- **Con ecuaciones** (implícitas): $S = \{(x, y, z, w) : x + z - w = 0,\ y = 0\}$. Cada ecuación independiente baja la dimensión en 1: $\dim S = n - (\text{cantidad de ecuaciones independientes})$.
- **Con generadores:** $S = \mathrm{gen}\{v_1, \dots, v_k\}$.

*De ecuaciones a generadores:* se despejan variables; las que quedan libres son los parámetros, y se separa por parámetro: $(2w, 0, -w, w) = w\,(2, 0, -1, 1)$.

*De generadores a ecuaciones:* se escribe el vector genérico $\alpha v_1 + \beta v_2 = (x, y, z, w)$ y se **eliminan** $\alpha$ y $\beta$; lo que queda son las ecuaciones. Antes conviene sacar los generadores que sobran.

**Subespacio dado por una condición.** «$S = \{A \in \mathbb{R}^{2 \times 2} : AB = A^t\}$», «simétricas de traza nula», «$p \in P_2$ con $p(0) = 0$»: se escribe el elemento genérico ($A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $p = c_0 + c_1x + c_2x^2$), se hace la cuenta, se igualan entradas o coeficientes y salen ecuaciones lineales. Vocabulario: **simétrica**, $A^t = A$ ($a_{12} = a_{21}$); **traza**, la suma de la diagonal; **$a$ es raíz de $p$**, $p(a) = 0$.

**Intersección $S \cap T$.** Son los vectores que están en los dos. Según cómo vengan:

- **los dos con ecuaciones:** se juntan todas las ecuaciones y se resuelve;
- **uno con generadores y otro con ecuaciones:** se toma el vector genérico del generado, $\alpha v_1 + \beta v_2$, y se le imponen las ecuaciones del otro;
- **los dos con generadores:** se pasa uno a ecuaciones y se hace lo anterior.

**Suma $S + T$.** Son todas las sumas $s + t$. La generan **todos los generadores de $S$ y de $T$ juntos**; después se sacan los que sobran. Las dimensiones están ligadas por la **fórmula de Grassmann**:

$$
\dim(S + T) = \dim S + \dim T - \dim(S \cap T)
$$

Si dan $S \cap T$, la dimensión de la suma sale sin calcularla. La suma es **directa** ($S \oplus T$) si y solo si $S \cap T = \{0\}$. Si $S \subset T$, entonces $S \cap T = S$ y $S + T = T$.

**Complemento ortogonal.** $S^\perp$ son los vectores perpendiculares a **todos** los de $S$ (con el producto escalar usual). Alcanza con que sean perpendiculares a los generadores. Siempre

$$
\dim S + \dim S^\perp = n
$$

- **$S$ con ecuaciones:** cada ecuación es un producto escalar igualado a $0$ ($x + z - w = 0$ es $(1, 0, 1, -1) \cdot (x, y, z, w) = 0$), así que **los vectores de coeficientes generan $S^\perp$**.
- **$S$ con generadores:** $S^\perp$ son las soluciones de $v_i \cdot X = 0$ para cada generador.
- **$(S + T)^\perp$:** los perpendiculares a todos los generadores de $S$ y de $T$.
- **En $\mathbb{R}^3$:** el complemento de un plano por el origen es su recta normal, y el de una recta por el origen es el plano que la tiene como normal.

**En $\mathbb{R}^3$ conviene pensar geométricamente:** la intersección de una recta y un plano por el origen tiene dimensión 1 solo si la recta está **dentro** del plano (su dirección es perpendicular a la normal del plano).
