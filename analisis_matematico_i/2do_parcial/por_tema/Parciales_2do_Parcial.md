# 2do parcial de Análisis Matemático I — por tema, con la teoría

Para el **recuperatorio del 2do parcial (sábado 12 de diciembre de 2026)**. Este documento junta el parcial rendido el 29 de noviembre, el modelo resuelto en la clase de repaso, los siete modelos del campus, las dos hojas de repaso y práctica de la cátedra, un parcial modelo impreso y tres parciales de 2016 y 2017, todos resueltos y agrupados **por tema**. Cada tema empieza con la teoría **desde cero**, la justa para resolver sus ejercicios, y sigue con todos los ejercicios de ese tema: primero el rendido y después los demás.

**Cómo es el parcial.** Son cinco ejercicios en 2 horas, sin calculadora graficadora. Se aprueba con el 50 % bien resuelto (6 puntos) y se promociona con el 70 % (8 puntos). Todas las respuestas tienen que estar justificadas y en las integrales hay que **indicar el método**.

- El **Ej. 1 es siempre un verdadero o falso con dos ítems**, casi siempre de series numéricas (Tema 7) o integrales impropias (Tema 6). **Sin justificación no suma**: si es falso alcanza un contraejemplo o la cuenta que da otro valor; si es verdadero, la cuenta o el teorema que lo prueba. Los recuadros verdes de esos temas muestran la justificación mínima.
- Los **Ej. 2 a 5** son, en los nueve exámenes con el formato actual (R, E1–E7 e I), uno de cada uno de estos cuatro tipos:

| Tipo de ejercicio | Dónde está | En cuántos de los 9 |
|---|---|:---:|
| área entre curvas (con tangente, normal, asíntota o un parámetro) | Tema 4 | 9 |
| intervalo de convergencia de una serie de potencias | Tema 8 | 8 |
| Taylor, o una función definida con una integral (Taylor, tangente, crecimiento) | Temas 1 y 5 | 9 |
| una primitiva con condición o una ecuación diferencial | Temas 2 y 3 | 9 |

**Los temas**, en el orden del cronograma, y en cuántas de las 15 hojas aparece cada uno (contando también los V o F):

| Tema | Qué piden | Hojas (de 15) |
|---|---|:---:|
| 1. Fórmula de Taylor | leer derivadas del polinomio; polinomio de grado 3 o 4 y cota del error | 11 |
| 2. Primitivas | sustitución, partes, $t = \sqrt{x}$; la primitiva que pasa por un punto | 9 |
| 3. Ecuaciones diferenciales | $y'' = g(x)$ con punto y pendiente; variables separables | 7 |
| 4. Integral definida y área | área entre curvas y rectas; con un parámetro; teoría de integrabilidad | 14 |
| 5. TFC: funciones definidas con una integral | Taylor o tangente de $F$; crecimiento e inflexión; límites $\frac{0}{0}$ | 15 |
| 6. Integrales impropias | V o F: converge o diverge | 12 |
| 7. Sucesiones y series numéricas | V o F: geométricas, encaje, D'Alembert, Leibniz | 12 |
| 8. Series de potencias | intervalo de convergencia con los extremos; un $k$ para un radio dado | 13 |

El Tema 5 aparece en todas porque el ejercicio de Taylor casi siempre es el de una función con una integral adentro (R · Ej. 2, E1 · Ej. 3, E5 · Ej. 4, E7 · Ej. 5): esos ejercicios están en el Tema 5.

**Las fuentes y sus códigos.** Los ejercicios se citan como «E6 · Ej. 1b».

| Código | Fecha | Qué es |
|---|---|---|
| R | 29/11/2026 | **parcial rendido** (foto de las consignas) |
| M | 2026 | modelo resuelto en la clase de repaso (apunte, 10 fotos); sus Ej. 2 y 5 son el E1 · Ej. 3 y 5, y su Ej. 1 es el E1 · Ej. 1b con otro coeficiente |
| E1 … E7 | sin fecha | modelos del campus («Segundo Parcial – Ejemplo N»), con las respuestas de la cátedra |
| H | 07/11/2026 | hoja de la clase de repaso (F. Cavallaro), sin respuestas |
| P | 19/11/2026 | práctica de la cátedra (F. Cavallaro), sin respuestas |
| I | llegó el 28/11/2026 | parcial modelo impreso, sin encabezado ni respuestas |
| V1 | 08/11/2016 | 2.º parcial del curso O1021, con la resolución manuscrita de B. van Os |
| V2 | 16/11/2017 | 2.º parcial del curso K1024, ídem |
| V3 | 18/11/2017 | 2.º parcial del curso K1026, ídem; su Ej. 4 está tachado en la hoja y no se resuelve |

El rendido sale de los modelos del campus: su Ej. 1a es el E5 · Ej. 1b con $\ln^3$, su Ej. 3 sigue al E3 · Ej. 3 y su Ej. 4 es el E3 · Ej. 4 con $(2n+1)$. Esos pares van juntos.

**Comparación con las claves.** Cada resultado se comparó con las respuestas de la cátedra y con las resoluciones de van Os. Discrepancias: la clave del **E5 · Ej. 3** deja abierto un extremo que entra (Tema 8); van Os se equivoca en el **V2 · Ej. 3a** (da $\frac{\pi}{2} - \frac{4}{3}$, es $\frac{\pi}{4}$; Tema 2) y en el **V2 · Ej. 4** (da 2, es $\frac{2}{3}$; Tema 4); el enunciado del **V3 · Ej. 5** es inconsistente (Tema 3), y en la **P · Ej. 3** la $S_n$ dada contradice la hipótesis $a_n > 0$ (Tema 7), sin cambiar la respuesta. El M · Ej. 4 tiene un dato reconstruido del apunte.

Hay una **versión corta** con los cuatro temas de los ejercicios 2 a 5 que más pesan y un plan de estudio hasta el sábado: `prioritarios/build/Prioritarios_2do_Parcial.pdf`.

Las cuentas están hechas a mano, como en el examen. Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.
<!-- salto-pagina -->

## Tema 1 — Fórmula de Taylor

### Lo que hay que saber

**El polinomio de Taylor.** El polinomio de Taylor de grado $n$ de $f$ en $x = a$ es el único polinomio de grado $n$ que en $x = a$ tiene el mismo valor y las mismas $n$ primeras derivadas que $f$:

$$
P_n(x) = f(a) + f'(a)\,(x-a) + \frac{f''(a)}{2!}\,(x-a)^2 + \frac{f'''(a)}{3!}\,(x-a)^3 + \dots + \frac{f^{(n)}(a)}{n!}\,(x-a)^n
$$

Con $a = 0$ se llama **polinomio de Mac Laurin**. Cerca de $a$, $P_n(x) \approx f(x)$, y la aproximación mejora cuanto más alto es el grado.

**Leerlo al revés.** Si dan el polinomio, cada coeficiente da una derivada:

$$
\text{coeficiente de } (x-a)^k = \frac{f^{(k)}(a)}{k!} \quad\Longrightarrow\quad f^{(k)}(a) = k! \cdot \text{coeficiente}
$$

Un término que **no aparece** tiene coeficiente 0, y su derivada vale 0.

**Lo que dice el polinomio del gráfico cerca de $a$.** $f'(a) > 0$: $f$ crece en un entorno de $a$; $f'(a) < 0$: decrece. $f''(a) > 0$: cóncava positiva (hacia arriba); $f''(a) < 0$: cóncava negativa. Si $f'(a) = 0$ y $f''(a) \neq 0$, hay un extremo en $a$.

**Error: el resto de Lagrange.** La diferencia entre $f$ y su polinomio es

$$
R_n(x) = f(x) - P_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}\,(x-a)^{n+1} \qquad c \text{ entre } a \text{ y } x
$$

No se sabe cuánto vale $c$. Para **estimar el error** se acota $\big|f^{(n+1)}(c)\big|$ por su valor más grande en el intervalo entre $a$ y $x$, y se obtiene una cota: $|R_n| < \text{número}$. En las resoluciones de la cátedra, $|R_n| < 0{,}01$ se lee como «dos cifras decimales exactas».

**Truco del término que falta.** Si el término de grado $n+1$ vale 0 (pasa con $\mathrm{sen}$ y $\cos$), entonces $P_n = P_{n+1}$ y se puede usar $R_{n+1}$, que da una cota mucho más chica.

**Los desarrollos que conviene saber** (con $a = 0$):

| $f(x)$ | Mac Laurin | Derivadas en 0 |
|---|---|---|
| $e^x$ | $1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots$ | todas valen 1 |
| $\mathrm{sen}\, x$ | $x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots$ | $0, 1, 0, -1, 0, 1, \dots$ |
| $\cos x$ | $1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$ | $1, 0, -1, 0, 1, \dots$ |
| $\ln(1+x)$ | $x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots$ | $f^{(k)}(0) = (-1)^{k+1}(k-1)!$ |
| $\frac{1}{1-x}$ | $1 + x + x^2 + x^3 + \dots$ | $f^{(k)}(0) = k!$ |

Las funciones definidas con una integral ($F(x) = \int_a^x \dots$) también se desarrollan con Taylor: esos ejercicios están en el Tema 5, porque lo que hay que saber es derivar la integral.

### M · Ej. 1 y E1 · Ej. 1b — Derivada segunda de f(x² − 14) leída del polinomio
<!-- temas: TAY -->

> **E1:** Si $P(x) = -3 + (x-2)^2 - 6(x-2)^3$ es el polinomio de Taylor de 3.º grado asociado a $f$ en $x = 2$ y $g(x) = f(x^2 - 14)$, entonces $g''(4) = 8$.
>
> **M:** lo mismo con $P(x) = -37(x-2)^2 - 6(x-2)^3$.

**Paso 1: derivar $g$ dos veces.** Regla de la cadena y, para $g''$, regla del producto:

$$
\begin{aligned}
g'(x) &= f'(x^2 - 14)\cdot 2x \\
g''(x) &= f''(x^2-14)\cdot 2x \cdot 2x + f'(x^2-14)\cdot 2 = {\color{RoyalBlue} 4x^2\,f''(x^2-14) + 2\,f'(x^2-14)}
\end{aligned}
$$

**Paso 2: evaluar en $x = 4$.** Adentro queda $16 - 14 = 2$, el punto donde se conoce el polinomio:

$$
g''(4) = 64\,f''(2) + 2\,f'(2)
$$

**Paso 3: leer las derivadas.** Falta el término lineal en los dos polinomios, así que $f'(2) = 0$.

- E1: el coeficiente de $(x-2)^2$ es 1, así que $f''(2) = 2!\cdot 1 = {\color{RoyalBlue}2}$ y $g''(4) = 64 \cdot 2 = {\color{ForestGreen}\boxed{128}}$.
- M: el coeficiente es $-37$, así que $f''(2) = 2 \cdot (-37) = {\color{RoyalBlue}-74}$ y $g''(4) = 64 \cdot (-74) = {\color{ForestGreen}\boxed{-4736}}$.

> [!TIP]
> **Respuesta:** **Falso** en los dos: $g''(4) = 128$ (E1) y $g''(4) = -4736$ (M). El E1 coincide con la cátedra.

**Si cambian los datos.** Con término lineal $b\,(x-2)$ se suma $2b$. Para que diera 8 sin término lineal, el coeficiente de $(x-2)^2$ tendría que ser $\frac{8}{128} = \frac{1}{16}$.

> [!CAUTION]
> **Ojo:** $f''(2)$ es el coeficiente **por $2!$**, no el coeficiente. El término independiente ($-3$) es $f(2)$ y no interviene en $g''$.

### E3 · Ej. 2 — a y b para que coincidan los polinomios de grado 2
<!-- temas: TAY -->

> Determinar $a$ y $b$ para que coincidan los polinomios de Taylor de 2.º grado en $x = 1$ de $f(x) = x^2 e^{x-1} - 1$ y $g(x) = a\sqrt{x} + b\,(x-1)^2 - a$.

Dos polinomios de grado 2 en $x = 1$ coinciden si $f(1) = g(1)$, $f'(1) = g'(1)$ y $f''(1) = g''(1)$.

**Derivadas de $f$.** Regla del producto ($e^{x-1}$ vale 1 en $x = 1$):

$$
\begin{aligned}
f(x) &= x^2 e^{x-1} - 1 & f(1) &= {\color{RoyalBlue}0} \\
f'(x) &= (2x + x^2)\,e^{x-1} & f'(1) &= {\color{RoyalBlue}3} \\
f''(x) &= (2 + 2x)\,e^{x-1} + (2x + x^2)\,e^{x-1} = (x^2 + 4x + 2)\,e^{x-1} & f''(1) &= {\color{RoyalBlue}7}
\end{aligned}
$$

**Derivadas de $g$.** Con $\sqrt{x} = x^{1/2}$:

$$
\begin{aligned}
g(1) &= a + 0 - a = 0 & &\text{(se cumple para todo } a\text{)} \\
g'(x) &= \frac{a}{2\sqrt{x}} + 2b\,(x-1) & g'(1) &= \frac{a}{2} \\
g''(x) &= -\frac{a}{4\,x^{3/2}} + 2b & g''(1) &= -\frac{a}{4} + 2b
\end{aligned}
$$

**Igualar.** $\frac{a}{2} = 3 \Rightarrow a = 6$. Después, $-\frac{6}{4} + 2b = 7 \Rightarrow 2b = \frac{17}{2} \Rightarrow b = \frac{17}{4}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = 6,\ b = \tfrac{17}{4}}}$; el polinomio común es $3(x-1) + \frac{7}{2}(x-1)^2$. Coincide con la cátedra.

![](figuras/fig_tay_e3.png)

**Si cambian los datos.** El método es siempre el mismo: tres ecuaciones (valor, primera y segunda derivada) y tantas incógnitas como haya.

> [!CAUTION]
> **Ojo:** la derivada de $\sqrt{x}$ es $\frac{1}{2\sqrt{x}}$ y la segunda, $-\frac{1}{4x^{3/2}}$, con signo menos. Si se pierde, sale $b = \frac{11}{4}$.

### E7 · Ej. 1a — Crecimiento y concavidad leídos del polinomio
<!-- temas: TAY -->

> Si $P(x) = (x-1) - \frac{1}{2}(x-1)^2 + \frac{1}{3}(x-1)^3$ es el polinomio de Taylor de orden 3 de $f$ en $x = 1$, entonces el gráfico de $f$ es creciente y cóncavo positivo en un entorno de ese punto.

Se leen las derivadas: $f'(1) = 1! \cdot 1 = {\color{RoyalBlue}1}$ y $f''(1) = 2! \cdot \left(-\frac{1}{2}\right) = {\color{RoyalBlue}-1}$.

- $f'(1) > 0$: $f$ es **creciente** cerca de 1.
- $f''(1) < 0$: es **cóncava negativa** cerca de 1, no positiva.

Como $f$ tiene polinomio de orden 3, tiene derivada tercera en 1 y $f''$ es continua ahí: el signo de $f''(1)$ se mantiene en un entorno.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: es creciente pero cóncava negativa. Coincide con la cátedra.

![](figuras/fig_tay_e7.png)

**Si cambian los datos.** Solo importan los signos de los coeficientes de $(x-1)$ y $(x-1)^2$. Este polinomio es el de $\ln x$ en $x = 1$.

> [!CAUTION]
> **Ojo:** «justificar» es decir qué derivada se leyó y qué signo tiene. Responder «Falso» sin eso no suma.

### H · Ej. 2 — Taylor de grado 4 de ln(x + 1); ln 1,1 y su error
<!-- temas: TAY -->

> Calcular el polinomio de Taylor de grado 4 de $f(x) = \ln(x + 1)$. Con el resultado, calcular $\ln(1{,}1)$ y estimar el error cometido.

(No dice el centro: se toma $a = 0$, porque $\ln(1{,}1) = f(0{,}1)$ y 0,1 está cerca de 0.)

**Derivadas en 0.**

| $k$ | $f^{(k)}(x)$ | $f^{(k)}(0)$ | $\frac{f^{(k)}(0)}{k!}$ |
|:---:|---|:---:|:---:|
| 0 | $\ln(1+x)$ | 0 | 0 |
| 1 | $(1+x)^{-1}$ | 1 | 1 |
| 2 | $-(1+x)^{-2}$ | $-1$ | $-\frac{1}{2}$ |
| 3 | $2\,(1+x)^{-3}$ | 2 | $\frac{1}{3}$ |
| 4 | $-6\,(1+x)^{-4}$ | $-6$ | $-\frac{1}{4}$ |
| 5 | $24\,(1+x)^{-5}$ | — | (para el resto) |

$$
{\color{RoyalBlue} P_4(x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4}}
$$

**Valor aproximado.**

$$
\ln(1{,}1) \approx P_4(0{,}1) = 0{,}1 - 0{,}005 + 0{,}000\,333 - 0{,}000\,025 = {\color{ForestGreen}\boxed{0{,}095\,308}}
$$

**Error.** Con $f^{(5)}(c) = \frac{24}{(1+c)^5}$ y $0 < c < 0{,}1$:

$$
|R_4| = \frac{24}{(1+c)^5\cdot 5!}\,(0{,}1)^5 = \frac{(0{,}1)^5}{5\,(1+c)^5} < \frac{(0{,}1)^5}{5} = {\color{ForestGreen}\boxed{2\cdot 10^{-6}}}
$$

porque $(1+c)^5 > 1$.

> [!TIP]
> **Respuesta:** $P_4(x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4}$; $\ln(1{,}1) \approx 0{,}095\,308$ con error menor que $2\cdot 10^{-6}$ (cinco decimales exactos: 0,09531).

![](figuras/fig_tay_h.png)

**Si cambian los datos.** Para $\ln(1+x)$ en 0, $|R_n| < \frac{x^{n+1}}{n+1}$ si $0 < x < 1$. Con $x$ negativo, $1 + c < 1$ y la cota se calcula con el $c$ más chico.

> [!CAUTION]
> **Ojo:** para acotar $\frac{1}{(1+c)^5}$ se elige el $c$ que hace **más grande** la fracción: el denominador más chico, $c = 0$.

### P · Ej. 1 — Taylor de grado 3 de x ln x en x = 1; error en f(1/2)
<!-- temas: TAY -->

> Calcular el polinomio de Taylor de grado 3 alrededor de $x = 1$ de $f(x) = x\ln x$ y estimar el error cometido si se lo emplea para aproximar $f\!\left(\tfrac{1}{2}\right)$.

**Derivadas.**

$$
\begin{aligned}
f(x) &= x\ln x & f(1) &= 0 \\
f'(x) &= \ln x + 1 & f'(1) &= 1 \\
f''(x) &= x^{-1} & f''(1) &= 1 \\
f'''(x) &= -x^{-2} & f'''(1) &= -1 \\
f^{(4)}(x) &= 2\,x^{-3} & &\text{(para el resto)}
\end{aligned}
$$

$$
{\color{RoyalBlue} P_3(x) = (x-1) + \frac{1}{2}(x-1)^2 - \frac{1}{6}(x-1)^3}
$$

**Aproximación.** $P_3\!\left(\frac{1}{2}\right) = -\frac{1}{2} + \frac{1}{8} + \frac{1}{48} = \frac{-24 + 6 + 1}{48} = -\frac{17}{48} \approx -0{,}354$.

**Error.** $c$ está entre $\frac{1}{2}$ y 1, así que $c^3 > \frac{1}{8}$ y $\frac{2}{c^3} < 16$:

$$
|R_3| = \frac{2/c^3}{4!}\left|\tfrac{1}{2} - 1\right|^4 < \frac{16}{24}\cdot\frac{1}{16} = {\color{ForestGreen}\boxed{\tfrac{1}{24} \approx 0{,}042}}
$$

> [!TIP]
> **Respuesta:** $P_3(x) = (x-1) + \frac{1}{2}(x-1)^2 - \frac{1}{6}(x-1)^3$; $f\!\left(\frac{1}{2}\right) \approx -\frac{17}{48}$ con error menor que $\frac{1}{24}$. (El valor real es $\frac{1}{2}\ln\frac{1}{2} \approx -0{,}347$: el error real es 0,008.)

![](figuras/fig_tay_p.png)

**Si cambian los datos.** Si piden aproximar más cerca de 1 (por ejemplo $f(0{,}9)$), la cota baja mucho: $(0{,}1)^4$ en vez de $(0{,}5)^4$.

> [!CAUTION]
> **Ojo:** como $\frac{1}{2} < 1$, $c$ está **a la izquierda** de 1, y $\frac{2}{c^3}$ es máximo en $c = \frac{1}{2}$, no en $c = 1$. Acotar con $c = 1$ da 2 en vez de 16 y una cota falsa.

### I · Ej. 2 — Error de la fórmula aproximada de cos x en π/6
<!-- temas: TAY -->

> Estimar el error que se comete al emplear la fórmula aproximada $\cos x \approx 1 - \frac{x^2}{2} + \frac{x^4}{24}$ para calcular $\cos\frac{\pi}{6}$. Justificar claramente el procedimiento.

**Paso 1: qué polinomio es.** Es el de Mac Laurin de $\cos x$ de grado 4. El término de grado 5 vale 0 ($f^{(5)}(0) = -\mathrm{sen}\,0 = 0$), así que también es el **de grado 5**: $P_4 = P_5$. Se usa el resto $R_5$, que tiene la potencia 6.

**Paso 2: el resto.** $f^{(6)}(x) = -\cos x$, con $c$ entre 0 y $\frac{\pi}{6}$:

$$
|R_5| = \frac{|\cos c|}{6!}\left(\frac{\pi}{6}\right)^6 \le \frac{1}{720}\left(\frac{\pi}{6}\right)^6
$$

**Paso 3: la cuenta.** $\frac{\pi}{6} \approx 0{,}5236 < 0{,}53$, y $0{,}53^6 = (0{,}53^2)^3 = 0{,}2809^3 \approx 0{,}0222$:

$$
|R_5| < \frac{0{,}0222}{720} \approx {\color{ForestGreen}\boxed{3{,}1\cdot 10^{-5}}}
$$

> [!TIP]
> **Respuesta:** el error es menor que $3{,}1 \cdot 10^{-5}$: la aproximación ($\approx 0{,}866\,054$) tiene cuatro decimales exactos ($\cos\frac{\pi}{6} = \frac{\sqrt{3}}{2} \approx 0{,}866\,025$).

![](figuras/fig_tay_i.png)

**Si cambian los datos.** Con $R_4$ (sin el truco) la cota es $\frac{|\mathrm{sen}\,c|}{120}\left(\frac{\pi}{6}\right)^5 < \frac{1}{2}\cdot\frac{0{,}0392}{120} \approx 1{,}6 \cdot 10^{-4}$: también vale, pero es cinco veces mayor.

> [!CAUTION]
> **Ojo:** el ángulo va **en radianes**. Con $x = 30$ la «aproximación» no tiene sentido.

### V2 · Ej. 5 — Mac Laurin de grado 3 de 1 − sen(2x) y su error en [0; 1/3]
<!-- temas: TAY -->

> a) Aproximar $f(x) = 1 - \mathrm{sen}(2x)$ mediante un polinomio de Mac Laurin de 3.º grado y acotar el error si $0 \le x \le \frac{1}{3}$. b) Usar el resultado para comprobar las cifras decimales exactas de la aproximación de $f\!\left(\frac{1}{4}\right)$.

**a) Derivadas en 0.**

$$
\begin{aligned}
f(x) &= 1 - \mathrm{sen}(2x) & f(0) &= 1 \\
f'(x) &= -2\cos(2x) & f'(0) &= -2 \\
f''(x) &= 4\,\mathrm{sen}(2x) & f''(0) &= 0 \\
f'''(x) &= 8\cos(2x) & f'''(0) &= 8 \\
f^{(4)}(x) &= -16\,\mathrm{sen}(2x) & &\text{(para el resto)}
\end{aligned}
$$

$$
{\color{RoyalBlue} P_3(x) = 1 - 2x + \frac{8}{3!}\,x^3 = 1 - 2x + \frac{4}{3}\,x^3}
$$

**Error.** $|R_3| = \frac{16\,|\mathrm{sen}(2c)|}{4!}\,x^4 \le \frac{2}{3}\,x^4$. Con $0 \le x \le \frac{1}{3}$, $x^4 \le \frac{1}{81}$:

$$
|R_3| \le \frac{2}{3}\cdot\frac{1}{81} = {\color{ForestGreen}\boxed{\tfrac{2}{243} \approx 0{,}0082}} < 0{,}01
$$

**b)** $f\!\left(\frac{1}{4}\right) \approx 1 - \frac{1}{2} + \frac{4}{3}\cdot\frac{1}{64} = \frac{1}{2} + \frac{1}{48} = \frac{25}{48} \approx 0{,}5208$. El error es menor que 0,01: dos decimales exactos, $f\!\left(\frac{1}{4}\right) \approx 0{,}52$. El valor real, $1 - \mathrm{sen}\,0{,}5 \approx 0{,}5206$, lo confirma.

> [!TIP]
> **Respuesta:** $P_3(x) = 1 - 2x + \frac{4}{3}x^3$; $|R_3| \le \frac{2}{243} < 0{,}01$ en $\left[0;\,\frac{1}{3}\right]$; $f\!\left(\frac{1}{4}\right) \approx 0{,}52$ con dos decimales exactos. Coincide con la resolución de van Os.

![](figuras/fig_tay_v2.png)

**Si cambian los datos.** Como $f^{(4)}(0) = 0$, $P_3 = P_4$ y se puede usar $R_4$ con $f^{(5)} = -32\cos(2x)$: $|R_4| \le \frac{32}{120}\left(\frac{1}{3}\right)^5 \approx 0{,}0011$, casi diez veces mejor.

> [!CAUTION]
> **Ojo:** derivar $\mathrm{sen}(2x)$ saca un 2 en cada paso (regla de la cadena): $f^{(4)}$ lleva $2^4 = 16$.

### V3 · Ej. 2 — Raíz cúbica de e con Mac Laurin de orden 3
<!-- temas: TAY -->

> a) Calcular aproximadamente $\sqrt[3]{e}$ mediante un desarrollo de Mac Laurin de orden 3. b) Estimar el error.

**a)** $\sqrt[3]{e} = e^{1/3}$: se usa $f(x) = e^x$ en $x = \frac{1}{3}$. Todas las derivadas de $e^x$ valen 1 en 0:

$$
e^{1/3} \approx 1 + \frac{1}{3} + \frac{1}{2}\cdot\frac{1}{9} + \frac{1}{6}\cdot\frac{1}{27} = \frac{162 + 54 + 9 + 1}{162} = \frac{113}{81} \approx {\color{ForestGreen}\boxed{1{,}3951}}
$$

**b)** $R_3 = \frac{e^c}{4!}\left(\frac{1}{3}\right)^4$ con $0 < c < \frac{1}{3}$. Como $e^c < e^{1/3} < 2$ (porque $e < 8$):

$$
|R_3| < \frac{2}{24 \cdot 81} = \frac{1}{972} \approx {\color{ForestGreen}\boxed{0{,}001}} < 0{,}01
$$

> [!TIP]
> **Respuesta:** $\sqrt[3]{e} \approx \frac{113}{81} \approx 1{,}395$, con error menor que 0,001: al menos dos decimales exactos, $1{,}39$ (el valor real es $1{,}3956$). Coincide con la resolución de van Os.

![](figuras/fig_tay_v3.png)

**Si cambian los datos.** Para $\sqrt{e} = e^{1/2}$ con orden 3: $|R_3| < \frac{2}{24\cdot 16} \approx 0{,}005$.

> [!CAUTION]
> **Ojo:** para acotar $e^c$ no se puede usar $e^c$ «≈ 1,4»: hay que dar una cota **segura** por encima, sin usar el número que se quiere calcular. $e^{1/3} < 8^{1/3} = 2$ sirve.
<!-- salto-pagina -->

## Tema 2 — Primitivas y métodos de integración

### Lo que hay que saber

**Primitiva.** $F$ es primitiva de $f$ si $F' = f$. Si $F$ es una, todas las demás son $F + C$: por eso la integral indefinida lleva $+\,C$. «La primitiva que pasa por $(x_0;\,y_0)$» es la que cumple $F(x_0) = y_0$, y ese dato fija $C$.

**El examen pide indicar el método** («en todos los cálculos de las integrales, indicar el procedimiento o el método de integración utilizado»). Hay que escribir la sustitución o las partes elegidas.

**Inmediatas.**

| $f(x)$ | $\int f(x)\,dx$ | | $f(x)$ | $\int f(x)\,dx$ |
|---|---|---|---|---|
| $x^n$ ($n \neq -1$) | $\frac{x^{n+1}}{n+1}$ | | $\frac{1}{x}$ | $\ln\lvert x\rvert$ |
| $e^{kx}$ | $\frac{1}{k}e^{kx}$ | | $\mathrm{sen}\, x$ | $-\cos x$ |
| $\cos x$ | $\mathrm{sen}\, x$ | | $\frac{1}{1+x^2}$ | $\mathrm{arctg}\, x$ |
| $\frac{1}{x^2+a^2}$ | $\frac{1}{a}\,\mathrm{arctg}\frac{x}{a}$ | | $\frac{1}{\sqrt{1-x^2}}$ | $\mathrm{arcsen}\, x$ |

**Sustitución.** Si aparece una función $u(x)$ **y su derivada** multiplicando, se cambia $t = u(x)$, $dt = u'(x)\,dx$. Señales típicas: $\frac{\ln x}{x}$ ($t = \ln x$), $x\,e^{x^2}$ ($t = x^2$), $\frac{2x}{x^2+1}$ ($t = x^2 + 1$), $e^{3x}\,\mathrm{sen}(e^x)$ ($t = e^x$). Una raíz $\sqrt{x}$ que molesta se saca con $t = \sqrt{x}$, $x = t^2$, $dx = 2t\,dt$. En una integral definida, los límites se cambian con la misma sustitución.

**Partes.** $\int u\,dv = u\,v - \int v\,du$. Para $u$ se elige lo que se simplifica al derivar; en orden de preferencia: logaritmos, inversas trigonométricas ($\mathrm{arcsen}$, $\mathrm{arctg}$), polinomios, trigonométricas, exponenciales. Con $x^2$ hay que aplicarla dos veces. Con $e^x\,\mathrm{sen}\,x$ vuelve a aparecer la integral original: se despeja (es «cíclica»).

**Cocientes de polinomios.** Si el grado de arriba es mayor o igual que el de abajo, primero se divide: $\frac{x}{x+4}$, $\frac{2x-1}{3x+2}$, $\frac{t^2}{t^2+4} = 1 - \frac{4}{t^2+4}$.

### M · Ej. 3 — Primitiva por sustitución y partes; intersección de curvas
<!-- temas: PRIM -->

> Hallar los puntos de intersección entre $f(x) = 9 - e^{6x^2-24}$ y $g$, sabiendo que $g'(x) = \dfrac{12x\,(6x^2-24)}{e^{24-6x^2}}$ y $g(2) = 8$.

**Paso 1: reescribir.** Dividir por $e^{24-6x^2}$ es multiplicar por $e^{6x^2-24}$: $g'(x) = 12x\,(6x^2-24)\,e^{6x^2-24}$.

**Paso 2: sustitución.** El exponente se repite y su derivada, $12x$, está multiplicando: $t = 6x^2 - 24$, $dt = 12x\,dx$.

$$
g(x) = \int t\,e^t\,dt
$$

**Paso 3: partes** con $u = t$, $dv = e^t\,dt$ ($du = dt$, $v = e^t$):

$$
\int t\,e^t\,dt = t\,e^t - \int e^t\,dt = e^t\,(t-1) + C \quad\Rightarrow\quad g(x) = {\color{RoyalBlue} e^{6x^2-24}\,(6x^2-25) + C}
$$

**Paso 4: la constante.** En $x = 2$ el exponente vale 0: $g(2) = 1\cdot(-1) + C = 8 \Rightarrow {\color{RoyalBlue}C = 9}$.

**Paso 5: intersección.** $9 - e^{6x^2-24} = e^{6x^2-24}(6x^2-25) + 9$. Se cancela el 9 y se divide por $e^{6x^2-24}$, que nunca es 0: $-1 = 6x^2 - 25 \Rightarrow x^2 = 4 \Rightarrow x = \pm 2$. Y $f(\pm 2) = 9 - 1 = 8$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{(-2;\,8) \text{ y } (2;\,8)}}$.

![](figuras/fig_prim_m.png)

**Si cambian los datos.** Con $g'(x) = 2ax\,(ax^2-b)\,e^{ax^2-b}$ la sustitución $t = ax^2 - b$ lleva siempre a $\int t\,e^t\,dt = e^t(t-1)$.

> [!CAUTION]
> **Ojo:** sin calcular $C = 9$ antes de igualar, el 9 de $f$ no se cancela. Y $\frac{1}{e^a} = e^{-a}$: el exponente cambia de signo.

### E1 · Ej. 4 — Primitiva de √x/(x + 4) que corta al eje y en 2
<!-- temas: PRIM -->

> Indicar la primitiva de $f(x) = \dfrac{\sqrt{x}}{x+4}$ que corta al eje $Y$ en 2.

**Sustitución** $t = \sqrt{x}$: $x = t^2$, $dx = 2t\,dt$.

$$
\int \frac{\sqrt{x}}{x+4}\,dx = \int \frac{t}{t^2+4}\,2t\,dt = 2\int \frac{t^2}{t^2+4}\,dt
$$

**División.** $\frac{t^2}{t^2+4} = \frac{(t^2+4) - 4}{t^2+4} = 1 - \frac{4}{t^2+4}$, y $\int \frac{dt}{t^2+4} = \frac{1}{2}\,\mathrm{arctg}\frac{t}{2}$:

$$
2\int\left(1 - \frac{4}{t^2+4}\right)dt = 2t - 8\cdot\frac{1}{2}\,\mathrm{arctg}\frac{t}{2} = {\color{RoyalBlue} 2\sqrt{x} - 4\,\mathrm{arctg}\frac{\sqrt{x}}{2} + C}
$$

**Constante.** «Corta al eje $Y$ en 2» es $F(0) = 2$: $0 - 4\,\mathrm{arctg}\,0 + C = 2 \Rightarrow C = 2$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F(x) = 2\sqrt{x} - 4\,\mathrm{arctg}\tfrac{\sqrt{x}}{2} + 2}}$, para $x \ge 0$. Coincide con la cátedra.

![](figuras/fig_prim_e1.png)

**Si cambian los datos.** Con $\frac{\sqrt{x}}{x + a^2}$ sale $2\sqrt{x} - 2a\,\mathrm{arctg}\frac{\sqrt{x}}{a} + C$.

> [!CAUTION]
> **Ojo:** el $dx$ también se cambia: $dx = 2t\,dt$. Olvidarlo deja $\int \frac{t}{t^2+4}\,dt$, que da un logaritmo y no la respuesta.

### E3 · Ej. 5 — Todas las primitivas de e^(3x) sen(e^x)
<!-- temas: PRIM -->

> Indicar todas las primitivas de $f(x) = e^{3x}\,\mathrm{sen}(e^x)$.

**Sustitución** $t = e^x$, $dt = e^x\,dx$. Como $e^{3x} = (e^x)^2\cdot e^x$: $e^{3x}\,dx = t^2\,dt$.

$$
\int e^{3x}\,\mathrm{sen}(e^x)\,dx = \int t^2\,\mathrm{sen}\,t\,dt
$$

**Partes dos veces.** Primero $u = t^2$, $dv = \mathrm{sen}\,t\,dt$ ($v = -\cos t$); después $u = 2t$, $dv = \cos t\,dt$ ($v = \mathrm{sen}\,t$):

$$
\begin{aligned}
\int t^2\,\mathrm{sen}\,t\,dt &= -t^2\cos t + \int 2t\cos t\,dt \\
&= -t^2\cos t + 2t\,\mathrm{sen}\,t - \int 2\,\mathrm{sen}\,t\,dt
= -t^2\cos t + 2t\,\mathrm{sen}\,t + 2\cos t + C
\end{aligned}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F(x) = -e^{2x}\cos(e^x) + 2e^x\,\mathrm{sen}(e^x) + 2\cos(e^x) + C}}$, $C \in \mathbb{R}$. Coincide con la cátedra.

**Si cambian los datos.** Con $e^{2x}\,\mathrm{sen}(e^x)$ queda $\int t\,\mathrm{sen}\,t\,dt$: partes una sola vez.

> [!CAUTION]
> **Ojo:** «todas las primitivas» se responde con la $+\,C$. Sin ella es una sola.

### E4 · Ej. 5 — Primitiva de x e^x + (2x − 1)/(3x + 2) por (0; −1)
<!-- temas: PRIM -->

> Hallar la primitiva de $f(x) = x\,e^x + \dfrac{2x-1}{3x+2}$ que pasa por el punto $(0;\,-1)$.

**Primer término: partes** con $u = x$, $dv = e^x\,dx$: $\int x\,e^x\,dx = x\,e^x - e^x$.

**Segundo término: división.** $2x - 1 = \frac{2}{3}(3x + 2) - \frac{7}{3}$, así que

$$
\frac{2x-1}{3x+2} = \frac{2}{3} - \frac{7}{3}\cdot\frac{1}{3x+2}
\qquad
\int \frac{2x-1}{3x+2}\,dx = \frac{2}{3}x - \frac{7}{9}\ln|3x+2|
$$

(el $\frac{1}{3}$ extra sale de la sustitución $t = 3x + 2$, $dt = 3\,dx$).

**Constante.** $F(0) = 0 - 1 + 0 - \frac{7}{9}\ln 2 + C = -1 \Rightarrow C = \frac{7}{9}\ln 2$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{F(x) = x\,e^x - e^x + \tfrac{2}{3}x - \tfrac{7}{9}\ln|3x+2| + \tfrac{7}{9}\ln 2}}$, en $x > -\frac{2}{3}$. Coincide con la cátedra.

![](figuras/fig_prim_e4.png)

**Si cambian los datos.** Para $\frac{ax+b}{cx+d}$ siempre: $\frac{a}{c} + \frac{bc - ad}{c}\cdot\frac{1}{cx+d}$.

> [!CAUTION]
> **Ojo:** $\int \frac{dx}{3x+2} = \frac{1}{3}\ln|3x+2|$, no $\ln|3x+2|$. Y la constante vale solo en la rama $x > -\frac{2}{3}$, la del punto dado.

### E6 · Ej. 2 — f conocida su derivada x e^(3x) − ln²(3x)/(2x), con f(1/3) = 1
<!-- temas: PRIM -->

> Hallar una función $f$ sabiendo que $f'(x) = x\,e^{3x} - \dfrac{\ln^2(3x)}{2x}$ y que $f\!\left(\tfrac{1}{3}\right) = 1$.

**Primer término: partes** con $u = x$, $dv = e^{3x}\,dx$ ($v = \frac{1}{3}e^{3x}$):

$$
\int x\,e^{3x}\,dx = \frac{x}{3}\,e^{3x} - \int \frac{1}{3}e^{3x}\,dx = \frac{x}{3}\,e^{3x} - \frac{1}{9}\,e^{3x}
$$

**Segundo término: sustitución** $t = \ln(3x)$, $dt = \frac{3}{3x}\,dx = \frac{dx}{x}$:

$$
\int \frac{\ln^2(3x)}{2x}\,dx = \frac{1}{2}\int t^2\,dt = \frac{1}{6}\ln^3(3x)
$$

**Constante.** En $x = \frac{1}{3}$: $e^{3x} = e$ y $\ln 1 = 0$. $f\!\left(\frac{1}{3}\right) = \frac{e}{9} - \frac{e}{9} - 0 + C = C = 1$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{1}{3}x\,e^{3x} - \tfrac{1}{9}e^{3x} - \tfrac{1}{6}\ln^3(3x) + 1}}$, para $x > 0$. Coincide con la cátedra.

![](figuras/fig_prim_e6.png)

> [!CAUTION]
> **Ojo:** la derivada de $\ln(3x)$ es $\frac{1}{x}$, no $\frac{3}{x}$: el 3 de adentro se simplifica. Por eso el $\frac{1}{x}$ del integrando es justo el $dt$.

### H · Ej. 1 — Primitiva de 2x f(x²) conociendo una primitiva de f
<!-- temas: PRIM -->

> Sabiendo que $F(x) = \frac{1}{2}\ln(x^2 + a^2)$ es una primitiva de $f(x) = \dfrac{x}{x^2+a^2}$, hallar una primitiva de $2x\,f(x^2)$.

**Sustitución** $u = x^2$, $du = 2x\,dx$:

$$
\int 2x\,f(x^2)\,dx = \int f(u)\,du = F(u) + C = F(x^2) + C = \frac{1}{2}\ln(x^4 + a^2) + C
$$

**Verificación.** $\frac{d}{dx}\left[\frac{1}{2}\ln(x^4 + a^2)\right] = \frac{1}{2}\cdot\frac{4x^3}{x^4+a^2} = 2x\cdot\frac{x^2}{(x^2)^2 + a^2} = 2x\,f(x^2)$ ✓.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\tfrac{1}{2}\ln(x^4 + a^2)}}$ (más una constante).

**Si cambian los datos.** En general, $\int u'(x)\,f(u(x))\,dx = F(u(x)) + C$: es la regla de la cadena al revés. Con $3x^2 f(x^3)$ sale $F(x^3)$.

> [!CAUTION]
> **Ojo:** no hay que integrar nada: el ejercicio da la primitiva. Si se reemplaza $f$ y se integra $\frac{2x^3}{x^4+a^2}$ también sale, pero más largo.

### V1 · Ej. 2 — Primitiva de ln(2x) sen[ln(2x)] / x
<!-- temas: PRIM -->

> Resolver $\displaystyle\int \frac{\ln(2x)\,\mathrm{sen}[\ln(2x)]}{x}\,dx$.

**Sustitución** $w = \ln(2x)$, $dw = \frac{dx}{x}$: queda $\int w\,\mathrm{sen}\,w\,dw$.

**Partes** con $u = w$, $dv = \mathrm{sen}\,w\,dw$ ($v = -\cos w$):

$$
\int w\,\mathrm{sen}\,w\,dw = -w\cos w + \int \cos w\,dw = -w\cos w + \mathrm{sen}\,w + C
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{-\ln(2x)\cos[\ln(2x)] + \mathrm{sen}[\ln(2x)] + C}}$. Coincide con la resolución de van Os.

> [!CAUTION]
> **Ojo:** volver a la variable $x$ al final. Dejar la respuesta en $w$ no es la primitiva pedida.

### V2 · Ej. 3a — Integral de arcsen √x entre 0 y 1
<!-- temas: PRIM -->

> Calcular sin usar tablas $\displaystyle\int_0^1 \mathrm{arcsen}\sqrt{x}\,dx$.

**Sustitución** $t = \sqrt{x}$: $x = t^2$, $dx = 2t\,dt$; los límites quedan iguales ($x = 0 \to t = 0$, $x = 1 \to t = 1$):

$$
\int_0^1 \mathrm{arcsen}\sqrt{x}\,dx = \int_0^1 2t\,\mathrm{arcsen}\,t\,dt
$$

**Partes** con $u = \mathrm{arcsen}\,t$, $dv = 2t\,dt$. Como primitiva de $2t$ conviene tomar $v = t^2 - 1$ (también lo es, y simplifica la raíz):

$$
\int_0^1 2t\,\mathrm{arcsen}\,t\,dt = \Big[(t^2-1)\,\mathrm{arcsen}\,t\Big]_0^1 - \int_0^1 \frac{t^2-1}{\sqrt{1-t^2}}\,dt = 0 + \int_0^1 \sqrt{1-t^2}\,dt
$$

porque $\frac{-(1-t^2)}{\sqrt{1-t^2}} = -\sqrt{1-t^2}$. La última integral es el área de un cuarto del círculo de radio 1 (o, con $t = \mathrm{sen}\,\theta$, $\int_0^{\pi/2}\cos^2\theta\,d\theta$): vale $\frac{\pi}{4}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\tfrac{\pi}{4} \approx 0{,}785}}$.
>
> **Discrepancia:** la resolución de van Os da $\frac{\pi}{2} - \frac{4}{3} \approx 0{,}237$. Al derivar $\mathrm{arcsen}\sqrt{x}$ omite el factor $\frac{1}{2\sqrt{x}}$ de la regla de la cadena. Control rápido: el integrando vale $\frac{\pi}{4}$ en $x = \frac{1}{2}$ y crece hasta $\frac{\pi}{2}$, así que el área no puede ser 0,24.

![](figuras/fig_prim_v2.png)

> [!CAUTION]
> **Ojo:** $\frac{d}{dx}\,\mathrm{arcsen}\sqrt{x} = \frac{1}{\sqrt{1-x}}\cdot\frac{1}{2\sqrt{x}}$: la cadena se aplica también a las funciones inversas.

### V3 · Ej. 1a — Integral de 1/(x + √x) entre 1 y 8
<!-- temas: PRIM -->

> Verdadero o falso: $\displaystyle\int_1^8 \frac{dx}{x + \sqrt{x}} = \frac{3}{2}\ln\frac{5}{2}$.

**Sustitución** $t = \sqrt{x}$, $dx = 2t\,dt$; límites $t = 1$ y $t = \sqrt{8} = 2\sqrt{2}$:

$$
\int_1^{2\sqrt{2}} \frac{2t\,dt}{t^2 + t} = 2\int_1^{2\sqrt{2}} \frac{dt}{t+1} = 2\Big[\ln(t+1)\Big]_1^{2\sqrt{2}} = 2\ln\frac{1 + 2\sqrt{2}}{2}
$$

Numéricamente, $2\ln\frac{1 + 2\sqrt{2}}{2} \approx 2\ln 1{,}914 \approx 1{,}299$ y $\frac{3}{2}\ln\frac{5}{2} \approx 1{,}374$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: la integral vale $2\ln\frac{1+2\sqrt{2}}{2} \approx 1{,}30$. Coincide con la resolución de van Os.

![](figuras/fig_prim_v3.png)

> [!CAUTION]
> **Ojo:** simplificar $\frac{2t}{t(t+1)}$ antes de integrar. Y cambiar los límites al cambiar de variable, o volver a $x$ antes de reemplazar.
<!-- salto-pagina -->

## Tema 3 — Ecuaciones diferenciales

### Lo que hay que saber

**Qué es.** Una ecuación diferencial (ED) es una ecuación cuya incógnita es una **función** $y = f(x)$ y en la que aparecen sus derivadas. El **orden** es el de la derivada más alta. La **solución general** trae constantes (una por orden); los datos del enunciado (un punto, una pendiente) las fijan y dan la **solución particular**.

**Tipo 1: $y' = g(x)$ o $y'' = g(x)$.** Se integra directamente, una vez por cada orden, y en cada integración aparece una constante.

- «Pasa por $(x_0;\,y_0)$»: $y(x_0) = y_0$.
- «La pendiente de la tangente en $x_0$ es $m$», «la tangente es horizontal en $x_0$» o «la recta tangente en $x_0$ es $y = mx + b$»: $y'(x_0) = m$ (horizontal: $m = 0$). La recta tangente da además el punto: $y(x_0) = m x_0 + b$.

Conviene calcular $C_1$ con el dato de $y'$ **antes** de integrar la segunda vez.

**Tipo 2: variables separables**, $\frac{dy}{dx} = p(x)\,q(y)$. Se escribe $y' = \frac{dy}{dx}$, se pasan las $y$ con $dy$ a un lado y las $x$ con $dx$ al otro, y se integra cada lado:

$$
\frac{dy}{q(y)} = p(x)\,dx \quad\Longrightarrow\quad \int \frac{dy}{q(y)} = \int p(x)\,dx + C
$$

Cuando a la izquierda queda $\ln|y|$ (o $\ln|a - by|$), al despejar se saca el módulo y la constante pasa a ser $K = \pm e^{C}$, **de cualquier signo**: $\ln|y| = h(x) + C \Rightarrow y = K\,e^{h(x)}$, $K \in \mathbb{R}$. Al dividir por $q(y)$ se supone $q(y) \neq 0$; la condición inicial suele asegurarlo.

**Tipo 3: lineal de primer orden**, $y' + p(x)\,y = q(x)$. Se multiplica por el **factor integrante** $\mu(x) = e^{\int p(x)\,dx}$; el lado izquierdo queda $(\mu\,y)'$ y se integra: $\mu\,y = \int \mu\,q\,dx + C$. Si $q = 0$ o $p$ y $q$ son constantes, también es separable: se elige el camino más corto.

**Ecuaciones con una integral.** Si la incógnita aparece dentro de $\int_a^x$, se **derivan los dos miembros** (TFC, Tema 5) y queda una ED. El dato que falta sale de evaluar la ecuación original en $x = a$, donde la integral vale 0.

**Verificar siempre.** Reemplazar la solución en la ED y en la condición lleva un minuto y detecta casi todos los errores de signo.

### R · Ej. 5 — (x² + 1) y' = 2x y², con y(0) = 4
<!-- temas: EDO -->

> Hallar la solución particular de $(x^2+1)\,y' = 2x\,y^2$ que satisface la condición inicial $y(0) = 4$.

Es separable: $\frac{dy}{dx} = \frac{2x}{x^2+1}\cdot y^2$. No es lineal por el $y^2$.

**Paso 1: separar.** Se divide por $y^2$ (vale porque $y(0) = 4 \neq 0$) y por $x^2 + 1$, que nunca es 0:

$$
\frac{dy}{y^2} = \frac{2x}{x^2+1}\,dx
$$

**Paso 2: integrar.** Izquierda: $\int y^{-2}\,dy = {\color{RoyalBlue}-\frac{1}{y}}$. Derecha: sustitución $u = x^2+1$, $du = 2x\,dx$: ${\color{RoyalBlue}\ln(x^2+1)}$ (sin módulo, porque $x^2 + 1 > 0$).

$$
-\frac{1}{y} = \ln(x^2+1) + C
$$

**Paso 3: constante.** $x = 0$, $y = 4$: $-\frac{1}{4} = \ln 1 + C \Rightarrow {\color{RoyalBlue}C = -\frac{1}{4}}$.

**Paso 4: despejar.**

$$
\frac{1}{y} = \frac{1}{4} - \ln(x^2+1) = \frac{1 - 4\ln(x^2+1)}{4} \quad\Rightarrow\quad {\color{ForestGreen}\boxed{y = \frac{4}{1 - 4\ln(x^2+1)}}}
$$

**Verificación.** $y(0) = 4$ ✓. $y' = \frac{4\cdot 4\cdot\frac{2x}{x^2+1}}{(1 - 4\ln(x^2+1))^2} = \frac{2x}{x^2+1}\,y^2$ ✓. Vale mientras el denominador no se anule: $|x| < \sqrt{e^{1/4} - 1} \approx 0{,}533$.

> [!TIP]
> **Respuesta:** $y = \dfrac{4}{1 - 4\ln(x^2+1)}$, para $|x| < \sqrt{e^{1/4}-1}$.

![](figuras/fig_edo_r.png)

**Si cambian los datos.** Con $y(0) = y_0$: $-\frac{1}{y} = \ln(x^2+1) - \frac{1}{y_0}$, o sea $y = \frac{y_0}{1 - y_0\ln(x^2+1)}$.

> [!CAUTION]
> **Ojo:** la primitiva de $y^{-2}$ es $-\frac{1}{y}$, con signo menos. Y no se puede invertir término a término: $\frac{1}{a+b} \neq \frac{1}{a} + \frac{1}{b}$. Primero se arma una sola fracción y después se invierte.

### M · Ej. 4 — Ecuación diferencial escondida en una integral
<!-- temas: EDO TFC -->

> Hallar $f(x)$, cuyo gráfico pasa por $(0;\,3)$, tal que $\displaystyle\int_0^x 3t\,\big[f'(t) + 2f(t)\big]\,dt = \frac{3}{2}x^2$.

(El segundo miembro se reconstruyó del apunte de clase: es el único que da $3x$ al derivar, como figura en la resolución.)

**Paso 1: derivar los dos miembros (TFC).** $3x\,\big[f'(x) + 2f(x)\big] = 3x$. Para $x \neq 0$ se divide por $3x$:

$$
{\color{RoyalBlue} y' + 2y = 1}
$$

**Paso 2: separar.** $\frac{dy}{dx} = 1 - 2y \Rightarrow \frac{dy}{1 - 2y} = dx$. A la izquierda, $t = 1 - 2y$, $dt = -2\,dy$:

$$
-\frac{1}{2}\ln|1 - 2y| = x + C \quad\Rightarrow\quad |1 - 2y| = e^{-2C}\,e^{-2x} \quad\Rightarrow\quad {\color{RoyalBlue} 1 - 2y = K\,e^{-2x}},\ K \in \mathbb{R}
$$

**Paso 3: el punto.** $1 - 2\cdot 3 = K \Rightarrow K = -5$. Entonces $2y = 1 + 5e^{-2x}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{1}{2} + \tfrac{5}{2}\,e^{-2x}}}$. Verificación: $f(0) = 3$ ✓; $f' + 2f = -5e^{-2x} + 1 + 5e^{-2x} = 1$ ✓.

![](figuras/fig_edo_m.png)

**Otra forma (lineal).** Con $p = 2$, $\mu = e^{2x}$: $(e^{2x}y)' = e^{2x}$, $e^{2x}y = \frac{1}{2}e^{2x} + C$, $y = \frac{1}{2} + C\,e^{-2x}$, y $y(0) = 3$ da $C = \frac{5}{2}$.

> [!CAUTION]
> **Ojo (está en el apunte de clase):** con $|1 - 2y| = K e^{-2x}$ y $K > 0$, el punto da $K = -5$ y parece que no hay solución. Sacando el módulo con $K \in \mathbb{R}$ el problema desaparece.

### E2 · Ej. 5 — f con derivada segunda x/(1 + x²) y la tangente en x = 0
<!-- temas: EDO -->

> Hallar la función $f$ tal que $f''(x) = \dfrac{x}{1+x^2}$ sabiendo que $2y - 3x = 5$ es la ecuación de la recta tangente a la gráfica de $f$ en $x = 0$.

**Datos de la tangente.** $y = \frac{3}{2}x + \frac{5}{2}$: ${\color{RoyalBlue}f'(0) = \frac{3}{2}}$ (pendiente) y ${\color{RoyalBlue}f(0) = \frac{5}{2}}$ (ordenada en $x = 0$).

**Primera integración** (sustitución $u = 1 + x^2$):

$$
f'(x) = \int \frac{x}{1+x^2}\,dx = \frac{1}{2}\ln(1+x^2) + C_1, \qquad f'(0) = C_1 = \frac{3}{2}
$$

**Segunda integración.** $\int \ln(1+x^2)\,dx$ por partes con $u = \ln(1+x^2)$, $dv = dx$:

$$
\int \ln(1+x^2)\,dx = x\ln(1+x^2) - \int \frac{2x^2}{1+x^2}\,dx = x\ln(1+x^2) - 2x + 2\,\mathrm{arctg}\,x
$$

(dividiendo: $\frac{2x^2}{1+x^2} = 2 - \frac{2}{1+x^2}$). Entonces

$$
f(x) = \frac{1}{2}x\ln(1+x^2) - x + \mathrm{arctg}\,x + \frac{3}{2}x + C_2, \qquad f(0) = C_2 = \frac{5}{2}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{1}{2}x\ln(1+x^2) + \mathrm{arctg}\,x + \tfrac{1}{2}x + \tfrac{5}{2}}}$. Coincide con la cátedra.

![](figuras/fig_edo_e2.png)

> [!CAUTION]
> **Ojo:** la recta $2y - 3x = 5$ tiene pendiente $\frac{3}{2}$, no 3: hay que despejar $y$. Y no olvidar sumar el $\frac{3}{2}x$ que viene de integrar $C_1$.

### E5 · Ej. 5 — f con derivada segunda ln x / x y tangente horizontal en (1; 0)
<!-- temas: EDO -->

> Si $f''(x) = \dfrac{\ln x}{x}$, hallar $f$ sabiendo que en el punto $(1;\,0)$ su recta tangente es horizontal.

**Datos.** Pasa por $(1;\,0)$: $f(1) = 0$. Tangente horizontal: $f'(1) = 0$.

**Primera integración** ($t = \ln x$, $dt = \frac{dx}{x}$):

$$
f'(x) = \int \frac{\ln x}{x}\,dx = \frac{\ln^2 x}{2} + C_1, \qquad f'(1) = 0 + C_1 = 0 \Rightarrow C_1 = 0
$$

**Segunda integración.** $\int \ln^2 x\,dx$ por partes con $u = \ln^2 x$, $dv = dx$ ($du = \frac{2\ln x}{x}\,dx$), y otra vez partes para $\int \ln x\,dx = x\ln x - x$:

$$
\int \ln^2 x\,dx = x\ln^2 x - 2\int \ln x\,dx = x\ln^2 x - 2x\ln x + 2x
$$

$$
f(x) = \frac{1}{2}x\ln^2 x - x\ln x + x + C_2, \qquad f(1) = 1 + C_2 = 0 \Rightarrow C_2 = -1
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{1}{2}x\ln^2 x - x\ln x + x - 1}}$, para $x > 0$. Coincide con la cátedra.

![](figuras/fig_edo_e5.png)

> [!CAUTION]
> **Ojo:** el $\frac{1}{2}$ de $f'$ multiplica toda la segunda integral. Y $f(1)$ no es 0 «solo»: el término $x$ deja un 1 que fija $C_2 = -1$.

### E7 · Ej. 2 — (x² + 9) f' − x f = 0 con f(4) = 3
<!-- temas: EDO -->

> Hallar una función $f$ que verifica $(x^2+9)\,f'(x) - x\,f(x) = 0$ y $f(4) = 3$.

**Separar.** $(x^2+9)\,\frac{dy}{dx} = x\,y \Rightarrow \frac{dy}{y} = \frac{x}{x^2+9}\,dx$.

**Integrar** (a la derecha, $u = x^2 + 9$):

$$
\ln|y| = \frac{1}{2}\ln(x^2+9) + C = \ln\sqrt{x^2+9} + C \quad\Rightarrow\quad {\color{RoyalBlue} y = K\sqrt{x^2+9}},\ K \in \mathbb{R}
$$

**Constante.** $f(4) = K\sqrt{25} = 5K = 3 \Rightarrow K = \frac{3}{5}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{3}{5}\sqrt{x^2+9}}}$. Verificación: $f' = \frac{3}{5}\cdot\frac{x}{\sqrt{x^2+9}}$, y $(x^2+9)\,f' = \frac{3}{5}\,x\sqrt{x^2+9} = x\,f$ ✓. Coincide con la cátedra.

![](figuras/fig_edo_e7.png)

**Si cambian los datos.** Con $f(x_0) = y_0$: $K = \frac{y_0}{\sqrt{x_0^2 + 9}}$. Con $(x^2 + a)$ en vez de $(x^2 + 9)$, $y = K\sqrt{x^2 + a}$.

> [!CAUTION]
> **Ojo:** $\frac{1}{2}\ln(x^2+9) = \ln\sqrt{x^2+9}$: la exponencial de eso es la raíz, no $x^2 + 9$.

### I · Ej. 5 — Curva con derivada segunda 3x − 1, por (1; −1) y pendiente 2
<!-- temas: EDO -->

> Determinar la ecuación de la curva que pasa por el punto $(1;\,-1)$ y en el cual la pendiente de la recta tangente es igual a 2, si además $y'' = 3x - 1$ en cualquier punto de la curva.

**Datos.** $y(1) = -1$ y $y'(1) = 2$.

**Primera integración.** $y' = \frac{3}{2}x^2 - x + C_1$; $y'(1) = \frac{3}{2} - 1 + C_1 = 2 \Rightarrow C_1 = \frac{3}{2}$.

**Segunda integración.** $y = \frac{1}{2}x^3 - \frac{1}{2}x^2 + \frac{3}{2}x + C_2$; $y(1) = \frac{1}{2} - \frac{1}{2} + \frac{3}{2} + C_2 = -1 \Rightarrow C_2 = -\frac{5}{2}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{y = \tfrac{1}{2}x^3 - \tfrac{1}{2}x^2 + \tfrac{3}{2}x - \tfrac{5}{2}}}$.

![](figuras/fig_edo_i.png)

> [!CAUTION]
> **Ojo:** «en el cual la pendiente es 2» se refiere al punto $(1;\,-1)$: es $y'(1) = 2$, no $y'' = 2$.

### V3 · Ej. 5 — f² igual a una integral de f
<!-- temas: EDO TFC -->

> Sabiendo que $f: \mathbb{R} \to \mathbb{R}$ es derivable y que satisface $f^2(x) = \displaystyle\int_0^x f(t)\,\frac{\mathrm{sen}\,t}{4 - \cos t}\,dt$, calcular $f(x)$ si se sabe que $\displaystyle\lim_{x \to \pi/2} f(x) = 0$.

**Paso 1: derivar (TFC).** $2f(x)\,f'(x) = f(x)\,\dfrac{\mathrm{sen}\,x}{4 - \cos x}$. Donde $f(x) \neq 0$ se divide por $f(x)$:

$$
f'(x) = \frac{\mathrm{sen}\,x}{2\,(4 - \cos x)}
$$

**Paso 2: integrar** ($u = 4 - \cos x$, $du = \mathrm{sen}\,x\,dx$; $4 - \cos x > 0$ siempre):

$$
f(x) = \frac{1}{2}\ln(4 - \cos x) + C
$$

**Paso 3: la condición.** $f$ es derivable, así que es continua y $f\!\left(\frac{\pi}{2}\right) = \lim_{x\to\pi/2} f(x) = 0$: $\frac{1}{2}\ln 4 + C = 0 \Rightarrow C = -\ln 2$.

> [!TIP]
> **Respuesta esperada:** ${\color{ForestGreen}\boxed{f(x) = \tfrac{1}{2}\ln(4 - \cos x) - \ln 2 = \ln\tfrac{\sqrt{4 - \cos x}}{2}}}$. Es la de la resolución de van Os.

![](figuras/fig_edo_v3.png)

> [!CAUTION]
> **Ojo, el enunciado no es consistente.** Evaluada en $x = 0$, la ecuación original da $f^2(0) = \int_0^0 = 0$, o sea $f(0) = 0$. La respuesta esperada no lo cumple: $f(0) = \ln\frac{\sqrt{3}}{2} \approx -0{,}14$. Con $f(0) = 0$ saldría $f(x) = \frac{1}{2}\ln\frac{4 - \cos x}{3}$, que no tiende a 0 en $\frac{\pi}{2}$. La única función que cumple todo es $f = 0$. En el examen, se resuelve como arriba y se señala la inconsistencia en una línea.
<!-- salto-pagina -->

## Tema 4 — Integral definida y área entre curvas

### Lo que hay que saber

**Regla de Barrow.** Si $F$ es una primitiva de $f$ continua en $[a;\,b]$:

$$
\int_a^b f(x)\,dx = F(b) - F(a) = \Big[F(x)\Big]_a^b
$$

Propiedades que se usan: $\int_a^a f = 0$; $\int_b^a f = -\int_a^b f$; $\int_a^b f = \int_a^c f + \int_c^b f$; la integral de una suma es la suma de las integrales.

**Integrabilidad.** Toda función **continua** en $[a;\,b]$ es integrable. También lo es una función **acotada** con una cantidad finita de discontinuidades (un salto, un punto suelto): la discontinuidad no impide calcular el área.

**Teorema del valor medio del cálculo integral.** Si $f$ es continua en $[a;\,b]$, existe $c \in [a;\,b]$ con $\int_a^b f(x)\,dx = f(c)\,(b - a)$: el valor $f(c)$ es la altura del rectángulo que tiene la misma área.

**Área entre dos curvas.** El método, siempre en este orden:

1. **Intersecciones**: resolver $f(x) = g(x)$. Sus abscisas son los límites de integración (salvo que el enunciado dé una recta vertical $x = c$).
2. **Quién está arriba** en cada tramo: probar un punto del medio, o estudiar el signo de $f - g$.
3. **Integrar «techo menos piso»**: $A = \int_a^b (\text{techo} - \text{piso})\,dx$. Si las curvas se cruzan adentro, se separa en tramos y se suman las áreas, cada una positiva.

Con el eje $x$, el piso o el techo es $y = 0$. Si la función es **impar** y la región simétrica, alcanza con calcular un lado y multiplicar por 2.

**Rectas que suelen aparecer.** Tangente en $x = a$: $y = f(a) + f'(a)(x - a)$. Normal: pasa por el mismo punto con pendiente $-\frac{1}{f'(a)}$. Recta por dos puntos: pendiente $\frac{y_2 - y_1}{x_2 - x_1}$.

**Regiones no acotadas.** Si la región llega al infinito (el área entre una curva y su asíntota, por ejemplo), el área es una **integral impropia** (Tema 6): puede dar un número finito.

**Graficar.** Cuando lo piden, el gráfico suma puntos: las curvas, los puntos de intersección y la región sombreada.

### R · Ej. 3 — Área entre 2/(x + 1), su tangente en x = 0 y x = 1
<!-- temas: AREA -->

> Graficar y calcular el área limitada por la gráfica de $f(x) = \dfrac{2}{x+1}$, su recta tangente en $x = 0$ y la recta $x = 1$.

**Paso 1: la función.** $D_f = \mathbb{R} - \{-1\}$; asíntota vertical $x = -1$ y horizontal $y = 0$; positiva para $x > -1$.

**Paso 2: tangente en $x = 0$.** $f(0) = 2$; $f'(x) = -\frac{2}{(x+1)^2}$, $f'(0) = -2$:

$$
{\color{RoyalBlue} y = 2 - 2x}
$$

**Paso 3: límites y techo.** La tangente toca a $f$ en $x = 0$ y la recta $x = 1$ cierra: se integra de 0 a 1.

$$
f(x) - (2 - 2x) = \frac{2 - (2 - 2x)(x+1)}{x+1} = \frac{2x^2}{x+1} \ge 0 \quad\text{en } [0;\,1]
$$

El techo es $f$.

**Paso 4: área.**

$$
A = \int_0^1 \left(\frac{2}{x+1} - 2 + 2x\right)dx = \Big[2\ln|x+1| - 2x + x^2\Big]_0^1 = 2\ln 2 - 2 + 1 - 0 = {\color{ForestGreen}\boxed{2\ln 2 - 1 \approx 0{,}386}}
$$

> [!TIP]
> **Respuesta:** $A = 2\ln 2 - 1 \approx 0{,}386$.

![](figuras/fig_area_r.png)

**Si cambian los datos.** Con $\frac{k}{x+1}$: tangente $y = k - kx$, área $k\,(\ln 2 - \frac{1}{2})$.

> [!CAUTION]
> **Ojo:** $\int \frac{2}{x+1}\,dx = 2\ln|x+1|$ (sustitución $u = x + 1$), no $2\ln x$.

### M · Ej. 5 (= E1 · Ej. 5) — k < 0 para que el área entre x − x² y kx sea 9/2
<!-- temas: AREA -->

> Hallar $k < 0$ tal que el área encerrada entre $f(x) = x - x^2$ y $g(x) = kx$ sea $\frac{9}{2}$.

**Paso 1: intersecciones.** $x - x^2 = kx \Rightarrow x\,(1 - k - x) = 0 \Rightarrow {\color{RoyalBlue}x = 0 \text{ o } x = 1 - k}$. Con $k < 0$, $1 - k > 1$.

**Paso 2: techo.** En $x = 1$: $f(1) = 0 > g(1) = k$. La parábola está arriba.

**Paso 3: área.** Con $m = 1 - k$, $f - g = m\,x - x^2$:

$$
A = \int_0^m (m\,x - x^2)\,dx = \left[\frac{m x^2}{2} - \frac{x^3}{3}\right]_0^m = \frac{m^3}{2} - \frac{m^3}{3} = {\color{RoyalBlue}\frac{m^3}{6}}
$$

**Paso 4: igualar.** $\frac{(1-k)^3}{6} = \frac{9}{2} \Rightarrow (1-k)^3 = 27 \Rightarrow 1 - k = 3 \Rightarrow k = -2$ (cumple $k < 0$).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{k = -2}}$. Coincide con la cátedra (E1).

![](figuras/fig_area_m.png)

**Si cambian los datos.** Para un área $A$ cualquiera: $(1-k)^3 = 6A$.

> [!CAUTION]
> **Ojo:** el límite superior depende de $k$: no se puede integrar de 0 a 1.

### E2 · Ej. 1a — ¿Discontinua en [a; b] implica no integrable?
<!-- temas: AREA -->

> Verdadero o falso: si $f$ es discontinua en el intervalo $[a;\,b]$, entonces $f$ no es integrable en ese intervalo.

Basta un **contraejemplo**: una función discontinua que sí es integrable. En $[0;\,2]$,

$$
f(x) = \begin{cases} 0 & 0 \le x < 1 \\ 1 & 1 \le x \le 2 \end{cases}
$$

tiene un salto en $x = 1$, pero está acotada y $\int_0^2 f(x)\,dx = \int_0^1 0\,dx + \int_1^2 1\,dx = 1$: el área de un cuadrado de lado 1.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$. La continuidad es condición suficiente, no necesaria: una función acotada con finitas discontinuidades es integrable. Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** lo que impide integrar en sentido común es que la función **no esté acotada** (una asíntota vertical): eso ya es una integral impropia (Tema 6).

### E2 · Ej. 3 — Área entre (x + 3)/(2x − 3) y la recta por (2; f(2)) y (6; f(6))
<!-- temas: AREA -->

> Graficar y calcular el área limitada por la gráfica de $f(x) = \dfrac{x+3}{2x-3}$ y la recta que pasa por los puntos $(2;\,f(2))$ y $(6;\,f(6))$.

**Paso 1: la recta.** $f(2) = \frac{5}{1} = 5$, $f(6) = \frac{9}{9} = 1$. Pendiente $\frac{1-5}{6-2} = -1$: ${\color{RoyalBlue}y = -x + 7}$.

**Paso 2: intersecciones y techo.** $\frac{x+3}{2x-3} = 7 - x \Rightarrow x + 3 = (7-x)(2x-3) \Rightarrow x^2 - 8x + 12 = 0 \Rightarrow x = 2$ o $x = 6$. En $x = 3$: recta $= 4$, $f(3) = 2$. La recta es el techo.

**Paso 3: dividir.** $\frac{x+3}{2x-3} = \frac{1}{2} + \frac{9/2}{2x-3}$ (porque $\frac{1}{2}(2x - 3) = x - \frac{3}{2}$ y faltan $\frac{9}{2}$). Con $u = 2x - 3$:

$$
\int_2^6 \frac{x+3}{2x-3}\,dx = \left[\frac{x}{2} + \frac{9}{4}\ln|2x-3|\right]_2^6 = 2 + \frac{9}{4}\ln 9
$$

**Paso 4: área.** $\int_2^6 (7 - x)\,dx = \left[7x - \frac{x^2}{2}\right]_2^6 = 24 - 12 = 12$:

$$
A = 12 - 2 - \frac{9}{4}\ln 9 = {\color{ForestGreen}\boxed{10 - \tfrac{9}{4}\ln 9 \approx 5{,}06}}
$$

> [!TIP]
> **Respuesta:** $A = 10 - \frac{9}{4}\ln 9 \approx 5{,}06$. Coincide con la cátedra.

![](figuras/fig_area_e2.png)

> [!CAUTION]
> **Ojo:** la asíntota vertical $x = \frac{3}{2}$ queda **fuera** de $[2;\,6]$: por eso la integral es común y no impropia. Comprobarlo siempre.

### E3 · Ej. 3 — Área entre ln x, su normal en x = 1 y x = e
<!-- temas: AREA -->

> Graficar y calcular el área limitada por la gráfica de $f(x) = \ln x$, su recta normal en $x = 1$ y la recta $x = e$.

**Paso 1: la normal.** $f(1) = 0$, $f'(x) = \frac{1}{x}$, $f'(1) = 1$. Pendiente de la normal: $-1$. ${\color{RoyalBlue}y = -(x - 1) = 1 - x}$.

**Paso 2: límites y techo.** La normal corta a $\ln x$ en $x = 1$ y la recta $x = e$ cierra. En $[1;\,e]$, $\ln x \ge 0 \ge 1 - x$: el techo es $\ln x$.

**Paso 3: área.** $\int \ln x\,dx = x\ln x - x$ (partes con $u = \ln x$, $dv = dx$):

$$
\begin{aligned}
A &= \int_1^e \big(\ln x - 1 + x\big)\,dx = \Big[x\ln x - x\Big]_1^e - \left[x - \frac{x^2}{2}\right]_1^e \\
&= \big(0 - (-1)\big) - \left(e - \frac{e^2}{2} - \frac{1}{2}\right) = {\color{ForestGreen}\boxed{\frac{e^2}{2} - e + \frac{3}{2} \approx 2{,}48}}
\end{aligned}
$$

> [!TIP]
> **Respuesta:** $A = \frac{e^2}{2} - e + \frac{3}{2} \approx 2{,}48$. Coincide con la cátedra.

![](figuras/fig_area_e3.png)

**Si cambian los datos.** Con $x = b$ en vez de $x = e$: $A = b\ln b - 2b + \frac{b^2}{2} + \frac{3}{2}$. Con $b = e^2$ es el P · Ej. 2.

> [!CAUTION]
> **Ojo:** la normal tiene pendiente $-\frac{1}{f'(1)}$, no $f'(1)$. Con la tangente ($y = x - 1$) la región sería otra.

### E4 · Ej. 3 — Área entre x³ y x² + 2x
<!-- temas: AREA -->

> Graficar y calcular el área encerrada por las gráficas de $f(x) = x^3$ y $g(x) = x^2 + 2x$.

**Paso 1: intersecciones.** $x^3 - x^2 - 2x = 0 \Rightarrow x\,(x - 2)(x + 1) = 0 \Rightarrow x = -1,\ 0,\ 2$. Hay **dos** regiones.

**Paso 2: techo en cada tramo.** En $x = -\frac{1}{2}$: $f = -\frac{1}{8}$, $g = -\frac{3}{4}$: arriba $f$. En $x = 1$: $f = 1$, $g = 3$: arriba $g$.

**Paso 3: áreas.**

$$
\begin{aligned}
A_1 &= \int_{-1}^0 (x^3 - x^2 - 2x)\,dx = \left[\frac{x^4}{4} - \frac{x^3}{3} - x^2\right]_{-1}^0 = 0 - \left(\frac{1}{4} + \frac{1}{3} - 1\right) = {\color{RoyalBlue}\frac{5}{12}} \\
A_2 &= \int_0^2 (x^2 + 2x - x^3)\,dx = \left[\frac{x^3}{3} + x^2 - \frac{x^4}{4}\right]_0^2 = \frac{8}{3} + 4 - 4 = {\color{RoyalBlue}\frac{8}{3}}
\end{aligned}
$$

$$
A = \frac{5}{12} + \frac{32}{12} = {\color{ForestGreen}\boxed{\frac{37}{12} \approx 3{,}08}}
$$

> [!TIP]
> **Respuesta:** $A = \frac{37}{12}$. Coincide con la cátedra.

![](figuras/fig_area_e4.png)

> [!CAUTION]
> **Ojo:** integrar $f - g$ de $-1$ a 2 de una vez da $\frac{5}{12} - \frac{8}{3} = -\frac{9}{4}$: las áreas se restan entre sí. Cuando las curvas se cruzan, se separa.

### E5 · Ej. 2 — Área entre x/(x² + 1) y la recta por sus extremos
<!-- temas: AREA -->

> Graficar y calcular el área encerrada por el gráfico de $f(x) = \dfrac{x}{x^2+1}$ y la recta que pasa por los extremos de la función.

**Paso 1: extremos.** $f'(x) = \frac{(x^2+1) - 2x^2}{(x^2+1)^2} = \frac{1 - x^2}{(x^2+1)^2} = 0 \Rightarrow x = \pm 1$. Máximo ${\color{RoyalBlue}\left(1;\,\frac{1}{2}\right)}$, mínimo ${\color{RoyalBlue}\left(-1;\,-\frac{1}{2}\right)}$.

**Paso 2: la recta.** Pasa por los dos y por el origen: ${\color{RoyalBlue}y = \frac{x}{2}}$.

**Paso 3: intersecciones.** $\frac{x}{x^2+1} = \frac{x}{2} \Rightarrow x = 0$ o $x^2 + 1 = 2$: $x = -1,\ 0,\ 1$. En $x = \frac{1}{2}$: $f = 0{,}4 > 0{,}25$, arriba $f$. Las dos funciones son impares: las dos regiones tienen la misma área.

**Paso 4: área.** Con $u = x^2 + 1$:

$$
A = 2\int_0^1 \left(\frac{x}{x^2+1} - \frac{x}{2}\right)dx = 2\left[\frac{1}{2}\ln(x^2+1) - \frac{x^2}{4}\right]_0^1 = 2\left(\frac{\ln 2}{2} - \frac{1}{4}\right) = {\color{ForestGreen}\boxed{\ln 2 - \tfrac{1}{2} \approx 0{,}193}}
$$

> [!TIP]
> **Respuesta:** $A = \ln 2 - \frac{1}{2}$. Coincide con la cátedra.

![](figuras/fig_area_e5.png)

> [!CAUTION]
> **Ojo:** $\int_{-1}^1 \left(f - \frac{x}{2}\right)dx = 0$ por simetría, pero el área no es 0: en $[-1;\,0]$ el techo es la recta.

### E6 · Ej. 3 — Área bajo 2x/(5x² + a) en [0; √a]
<!-- temas: AREA -->

> Calcular el área de la región encerrada por el gráfico de $f(x) = \dfrac{2x}{5x^2 + a}$ ($a > 0$) y el eje $X$, en el intervalo $[0;\,\sqrt{a}]$.

En $[0;\,\sqrt{a}]$, $f \ge 0$: el área es la integral. Sustitución $u = 5x^2 + a$, $du = 10x\,dx$ (así $2x\,dx = \frac{du}{5}$):

$$
A = \int_0^{\sqrt{a}} \frac{2x}{5x^2+a}\,dx = \frac{1}{5}\Big[\ln(5x^2 + a)\Big]_0^{\sqrt{a}} = \frac{1}{5}\big(\ln 6a - \ln a\big) = {\color{ForestGreen}\boxed{\tfrac{1}{5}\ln 6}}
$$

> [!TIP]
> **Respuesta:** $A = \frac{1}{5}\ln 6 \approx 0{,}358$, para cualquier $a > 0$. Coincide con la cátedra.

![](figuras/fig_area_e6.png)

> [!CAUTION]
> **Ojo:** $\ln 6a - \ln a = \ln\frac{6a}{a} = \ln 6$: el $a$ desaparece. Si queda $a$ en la respuesta, hay un error.

### E7 · Ej. 3 — Las dos tangentes en P y la curva 3/(2(x + 1)) + 7/2
<!-- temas: AREA -->

> $P$ es el punto de intersección de $f(x) = e^{2(x-1)} + 1$ y $g(x) = e^{-3(x-1)} + 1$. Graficar y calcular el área de la región encerrada en el primer cuadrante entre la recta tangente a $f$ en $P$, la recta tangente a $g$ en $P$ y la curva $y = \frac{3}{2}\cdot\frac{1}{x+1} + \frac{7}{2}$.

**Paso 1: el punto P.** $e^{2(x-1)} = e^{-3(x-1)} \Rightarrow 2(x-1) = -3(x-1) \Rightarrow x = 1$; $P = (1;\,2)$.

**Paso 2: las tangentes.** $f'(x) = 2e^{2(x-1)}$, $f'(1) = 2$: ${\color{RoyalBlue}y = 2x}$. $g'(x) = -3e^{-3(x-1)}$, $g'(1) = -3$: ${\color{RoyalBlue}y = 5 - 3x}$.

**Paso 3: cortes con la curva $h(x) = \frac{3}{2(x+1)} + \frac{7}{2}$.** Multiplicando por $2(x+1)$:

- con $y = 2x$: $3 + 7(x+1) = 4x(x+1) \Rightarrow 4x^2 - 3x - 10 = 0 \Rightarrow x = 2$ (la otra raíz, $-\frac{5}{4}$, no está en el primer cuadrante): punto $(2;\,4)$;
- con $y = 5 - 3x$: $3 + 7(x+1) = 2(5-3x)(x+1) \Rightarrow 6x^2 + 3x = 0 \Rightarrow x = 0$: punto $(0;\,5)$.

**Paso 4: área.** El techo es $h$; el piso, $5 - 3x$ en $[0;\,1]$ y $2x$ en $[1;\,2]$:

$$
\int_0^2 h(x)\,dx = \Big[\tfrac{3}{2}\ln(x+1) + \tfrac{7}{2}x\Big]_0^2 = \tfrac{3}{2}\ln 3 + 7
\qquad \int_0^1 (5-3x)\,dx = \tfrac{7}{2}
\qquad \int_1^2 2x\,dx = 3
$$

$$
A = \tfrac{3}{2}\ln 3 + 7 - \tfrac{7}{2} - 3 = {\color{ForestGreen}\boxed{\tfrac{3}{2}\ln 3 + \tfrac{1}{2} \approx 2{,}15}}
$$

> [!TIP]
> **Respuesta:** $A = \frac{3}{2}\ln 3 + \frac{1}{2}$. Coincide con la cátedra.

![](figuras/fig_area_e7.png)

> [!CAUTION]
> **Ojo:** el piso cambia en $x = 1$ (el punto $P$): una sola integral con un solo piso da otra área.

### H · Ej. 3 — Área entre 2x/(x² + 1)² y el eje x
<!-- temas: AREA IMP -->

> Hallar el área limitada por la curva $y = \dfrac{2x}{(x^2+1)^2}$ y el eje de abscisas.

La curva corta al eje solo en $x = 0$ y se acerca a él cuando $x \to \pm\infty$: la región es **no acotada** y el área es impropia. La función es impar, así que $A = 2\int_0^{\infty}$.

**Primitiva** con $u = x^2 + 1$: $\int \frac{2x}{(x^2+1)^2}\,dx = \int u^{-2}\,du = -\frac{1}{x^2+1}$.

$$
A = 2\lim_{b\to+\infty}\left[-\frac{1}{x^2+1}\right]_0^b = 2\lim_{b\to+\infty}\left(-\frac{1}{b^2+1} + 1\right) = {\color{ForestGreen}\boxed{2}}
$$

> [!TIP]
> **Respuesta:** $A = 2$: la región es infinita pero su área es finita.

![](figuras/fig_area_h.png)

> [!CAUTION]
> **Ojo:** $\int_{-\infty}^{\infty} \frac{2x}{(x^2+1)^2}\,dx = 0$ (se cancelan las dos mitades), pero el área es 2: con el eje hay que integrar $|f|$.

### P · Ej. 2 — Área entre ln x, su normal en (1; 0) y x = e²
<!-- temas: AREA -->

> Calcular el área de la región limitada por $y = \ln x$, su recta normal en el punto $(1;\,0)$ y la recta $x = e^2$. Representar gráficamente la región.

Es el E3 · Ej. 3 con $x = e^2$. Normal: $y = 1 - x$ (pendiente $-1$, porque $f'(1) = 1$). En $[1;\,e^2]$ el techo es $\ln x$:

$$
\begin{aligned}
A &= \int_1^{e^2} (\ln x - 1 + x)\,dx = \Big[x\ln x - x\Big]_1^{e^2} - \left[x - \frac{x^2}{2}\right]_1^{e^2} \\
&= \big(2e^2 - e^2 + 1\big) - \left(e^2 - \frac{e^4}{2} - \frac{1}{2}\right) = {\color{ForestGreen}\boxed{\frac{e^4}{2} + \frac{3}{2} \approx 28{,}8}}
\end{aligned}
$$

> [!TIP]
> **Respuesta:** $A = \frac{e^4}{2} + \frac{3}{2} \approx 28{,}8$.

![](figuras/fig_area_p.png)

> [!CAUTION]
> **Ojo:** $\ln(e^2) = 2$, así que $e^2\ln e^2 = 2e^2$.

### P · Ej. 5b — Si la integral de f(x)/x entre 1 y 4 es 3, ¿existe x con f(x) = x?
<!-- temas: AREA -->

> Verdadero o falso: si $f$ es continua en $[1;\,4]$ y $\displaystyle\int_1^4 \frac{f(x)}{x}\,dx = 3$, entonces existe un $x$ del intervalo que cumple $f(x) = x$.

Se arma una función que se anule justo donde $f(x) = x$: $h(x) = \frac{f(x)}{x} - 1$, continua en $[1;\,4]$ ($x \neq 0$ ahí). Como $\int_1^4 1\,dx = 3$:

$$
\int_1^4 h(x)\,dx = \int_1^4 \frac{f(x)}{x}\,dx - \int_1^4 1\,dx = 3 - 3 = 0
$$

Por el **teorema del valor medio del cálculo integral**, existe $c \in [1;\,4]$ con $h(c)\,(4 - 1) = 0$, o sea $h(c) = 0$: $\frac{f(c)}{c} = 1$, $f(c) = c$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$.

> [!CAUTION]
> **Ojo:** sin la continuidad de $f$ el teorema no se aplica. La idea alternativa: si $h$ fuera siempre positiva (o siempre negativa) la integral no podría ser 0, y por Bolzano cambia de signo.

### I · Ej. 3 — Área entre (x² − 1)/(x² + 1) y su asíntota
<!-- temas: AREA IMP -->

> Hallar el área de la región plana limitada por la gráfica de $g(x) = \dfrac{x^2 - 1}{x^2 + 1}$ y su asíntota. Graficar la región.

**Paso 1: la asíntota.** $\lim_{x\to\pm\infty} g(x) = 1$ (grados iguales): asíntota horizontal ${\color{RoyalBlue}y = 1}$. No hay verticales ($x^2 + 1 \neq 0$).

**Paso 2: posición.** $g(x) = \frac{(x^2+1) - 2}{x^2+1} = 1 - \frac{2}{x^2+1} < 1$: la asíntota es el techo en todo $\mathbb{R}$, y la región es no acotada.

**Paso 3: área impropia.** $1 - g(x) = \frac{2}{x^2+1}$, par:

$$
A = \int_{-\infty}^{\infty} \frac{2}{x^2+1}\,dx = 2\cdot 2\lim_{b\to+\infty}\Big[\mathrm{arctg}\,x\Big]_0^b = 4\cdot\frac{\pi}{2} = {\color{ForestGreen}\boxed{2\pi}}
$$

> [!TIP]
> **Respuesta:** $A = 2\pi \approx 6{,}28$.

![](figuras/fig_area_i.png)

> [!CAUTION]
> **Ojo:** una integral de $-\infty$ a $\infty$ se parte en dos (acá en 0) y **cada mitad** tiene que converger.

### V1 · Ej. 4 — Área entre −x² + 4x + 8 y la tangente a ln(x² − 3) en x = 2
<!-- temas: AREA -->

> Calcular el área limitada por las curvas de $f(x) = -x^2 + 4x + 8$ y la tangente a la curva $y = \ln(x^2 - 3)$ en $x = 2$. Graficar aproximadamente la región.

**Paso 1: la tangente.** $y(2) = \ln 1 = 0$; $y' = \frac{2x}{x^2-3}$, $y'(2) = 4$: ${\color{RoyalBlue}y = 4x - 8}$.

**Paso 2: intersecciones.** $-x^2 + 4x + 8 = 4x - 8 \Rightarrow x^2 = 16 \Rightarrow x = \pm 4$. En $x = 0$: parábola 8, recta $-8$: arriba la parábola.

**Paso 3: área** (el integrando es par):

$$
A = \int_{-4}^4 (16 - x^2)\,dx = 2\left[16x - \frac{x^3}{3}\right]_0^4 = 2\left(64 - \frac{64}{3}\right) = {\color{ForestGreen}\boxed{\frac{256}{3} \approx 85{,}3}}
$$

> [!TIP]
> **Respuesta:** $A = \frac{256}{3}$. Coincide con la resolución de van Os.

![](figuras/fig_area_v1.png)

> [!CAUTION]
> **Ojo:** la tangente es a $\ln(x^2-3)$, no a la parábola. Esa curva solo sirve para sacar la recta.

### V2 · Ej. 4 — Área entre 1 − x², 1 − 4x² y el eje x
<!-- temas: AREA -->

> Encontrar el área limitada por las curvas $C_1: y = 1 - x^2$, $C_2: y = 1 - 4x^2$ y el eje $x$.

Las dos parábolas tienen vértice en $(0;\,1)$; $C_1$ corta al eje en $\pm 1$ y $C_2$ en $\pm\frac{1}{2}$. La región está entre las dos y por encima del eje: es el área bajo $C_1$ menos el área bajo $C_2$. Por simetría, el doble de la mitad derecha:

$$
\int_0^1 (1 - x^2)\,dx = 1 - \frac{1}{3} = {\color{RoyalBlue}\frac{2}{3}}
\qquad
\int_0^{1/2} (1 - 4x^2)\,dx = \frac{1}{2} - \frac{4}{3}\cdot\frac{1}{8} = {\color{RoyalBlue}\frac{1}{3}}
$$

$$
A = 2\left(\frac{2}{3} - \frac{1}{3}\right) = {\color{ForestGreen}\boxed{\frac{2}{3}}}
$$

> [!TIP]
> **Respuesta:** $A = \frac{2}{3}$.
>
> **Discrepancia:** la resolución de van Os plantea bien la resta, pero escribe $2\left(\frac{2}{3} + \frac{1}{3}\right) = 2$. El área total bajo $C_1$ ya es $\frac{4}{3}$, así que la región no puede valer 2.

![](figuras/fig_area_v2.png)

> [!CAUTION]
> **Ojo:** en $\left[\frac{1}{2};\,1\right]$ el piso ya no es $C_2$ sino el eje: por eso se resta el área bajo $C_2$ solo hasta $\frac{1}{2}$.
<!-- salto-pagina -->

## Tema 5 — Teorema fundamental del cálculo: funciones definidas con una integral

### Lo que hay que saber

**El teorema.** Si $f$ es continua, la función $F(x) = \int_a^x f(t)\,dt$ es derivable y

$$
F'(x) = f(x) \qquad\qquad F(a) = \int_a^a f(t)\,dt = 0
$$

Derivar una integral con límite superior $x$ devuelve el integrando evaluado en $x$. La variable de adentro ($t$) es muda: no se deriva.

**Con límites que dependen de $x$** (TFC más regla de la cadena):

$$
\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt = f\big(v(x)\big)\,v'(x) - f\big(u(x)\big)\,u'(x)
$$

Un límite constante aporta 0. Si la $x$ aparece **fuera** de la integral ($x\int_1^x g$), es un producto: regla del producto. Si aparece dentro del integrando como $f(t-1)$, la derivada es $f(x-1)$.

**Para qué se usa en el parcial.**

| Piden | Qué hacer |
|---|---|
| Taylor de $F$ en $x = a$ | elegir el punto donde los límites coinciden ($F(a)$ queda con $\int_c^c = 0$), derivar dos veces, armar $P_2$ |
| recta tangente a $F$ | $F(a)$ y $F'(a)$, con $y = F(a) + F'(a)(x-a)$ |
| crecimiento, concavidad, inflexión | signo de $F'$ (es el integrando) y de $F''$ |
| un límite $\frac{0}{0}$ con una integral | L'Hôpital: la derivada de la integral sale por el TFC |
| una ecuación con $\int_a^x$ | evaluar en $x = a$ y derivar los dos miembros |

**La recta tangente como dato.** «La recta tangente a $g$ en $x = 1$ es $y = mx + b$» da dos números: $g(1) = m + b$ (ordenada) y $g'(1) = m$ (pendiente). Hay que despejar $y$ primero.

**L'Hôpital.** Si $\frac{N(x)}{D(x)}$ da $\frac{0}{0}$ o $\frac{\infty}{\infty}$, el límite es el de $\frac{N'(x)}{D'(x)}$ (si existe). Si vuelve a dar $\frac{0}{0}$, se aplica otra vez.

### R · Ej. 2 — Taylor de grado 2 de 5 + x por la integral de f entre 1 y x² − 3
<!-- temas: TAY TFC -->

> Hallar el polinomio de Taylor de segundo grado en potencias de $(x-2)$ de $F(x) = 5 + x\displaystyle\int_1^{x^2-3} f(t)\,dt$, siendo $y = -2x + 1$ la ecuación de la recta tangente a la gráfica de $f$ en $x = 1$.

(En la hoja la recta figura como «$y = -2 + 1$»; se toma $y = -2x + 1$.)

**Paso 1: por qué $x = 2$.** El límite superior vale $2^2 - 3 = 1$: es el punto donde se conoce $f$, y ahí la integral es $\int_1^1 = 0$.

**Paso 2: datos de $f$.** ${\color{RoyalBlue}f'(1) = -2}$ (pendiente) y ${\color{RoyalBlue}f(1) = -2 + 1 = -1}$.

**Paso 3: la integral.** Con $G(x) = \int_1^{x^2-3} f(t)\,dt$, $F = 5 + x\,G$. TFC con cadena:

$$
G'(x) = 2x\,f(x^2-3) \qquad G''(x) = 2\,f(x^2-3) + 4x^2\,f'(x^2-3)
$$

$$
G(2) = {\color{RoyalBlue}0} \qquad G'(2) = 4f(1) = {\color{RoyalBlue}-4} \qquad G''(2) = 2f(1) + 16f'(1) = {\color{RoyalBlue}-34}
$$

**Paso 4: derivadas de $F$** (producto $x\,G$): $F' = G + xG'$, $F'' = 2G' + xG''$.

$$
F(2) = 5 \qquad F'(2) = 0 + 2(-4) = -8 \qquad F''(2) = 2(-4) + 2(-34) = -76
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{P_2(x) = 5 - 8(x-2) - 38(x-2)^2}}$.

**Si cambian los datos.** Es el mismo esquema del M · Ej. 2 y del E7 · Ej. 5: cambian el producto por $x$ y el límite superior.

> [!CAUTION]
> **Ojo:** (1) el TFC da $f(x^2-3)$ **por** $2x$. (2) $2x\,f(x^2-3)$ es otro producto: $G''$ tiene dos términos. (3) El coeficiente de $(x-2)^2$ es $\frac{F''(2)}{2}$.

### M · Ej. 2 (= E1 · Ej. 3) — Taylor de grado 2 de 2x³ − x por la integral de g entre 1 y x, + x²
<!-- temas: TAY TFC -->

> Hallar el polinomio de Taylor de 2.º grado asociado a $f(x) = 2x^3 - x\displaystyle\int_1^x g(t)\,dt + x^2$ en $x = 1$, siendo $g$ continua en $\mathbb{R}$ y $3y + x = 12$ la recta tangente al gráfico de $g$ en $x = 1$.

**Datos de $g$.** $y = -\frac{1}{3}x + 4$: ${\color{RoyalBlue}g'(1) = -\frac{1}{3}}$, ${\color{RoyalBlue}g(1) = \frac{11}{3}}$.

**Derivadas.** $\int_1^1 g = 0$; el término $x\int_1^x g$ es un producto:

$$
\begin{aligned}
f(1) &= 2 - 0 + 1 = {\color{RoyalBlue}3} \\
f'(x) &= 6x^2 - \Big[\int_1^x g(t)\,dt + x\,g(x)\Big] + 2x & f'(1) &= 6 - \tfrac{11}{3} + 2 = {\color{RoyalBlue}\tfrac{13}{3}} \\
f''(x) &= 12x - 2g(x) - x\,g'(x) + 2 & f''(1) &= 12 - \tfrac{22}{3} + \tfrac{1}{3} + 2 = {\color{RoyalBlue}7}
\end{aligned}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{P_2(x) = 3 + \tfrac{13}{3}(x-1) + \tfrac{7}{2}(x-1)^2}}$. Coincide con la cátedra (E1).

> [!CAUTION]
> **Ojo:** la pendiente de $3y + x = 12$ es $-\frac{1}{3}$: despejar $y$ antes de leerla. Y $\frac{d}{dx}\big[x\int_1^x g\big]$ tiene dos términos.

### E2 · Ej. 2 — Recta tangente a f, con f(x) + 3x² − 1 igual a la integral de t f(t) entre 2 y x
<!-- temas: TFC -->

> Hallar la ecuación de la recta tangente a $f$ en $x = 2$ sabiendo que $f$ es derivable en $\mathbb{R}$ y que $f(x) + 3x^2 - 1 = \displaystyle\int_2^x t\,f(t)\,dt$.

**$f(2)$: evaluar en $x = 2$.** La integral vale 0: $f(2) + 12 - 1 = 0 \Rightarrow {\color{RoyalBlue}f(2) = -11}$.

**$f'(2)$: derivar los dos miembros (TFC).** $f'(x) + 6x = x\,f(x)$. En $x = 2$: $f'(2) + 12 = 2\cdot(-11) \Rightarrow {\color{RoyalBlue}f'(2) = -34}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{y = -34\,(x-2) - 11}}$. Coincide con la cátedra.

**Si cambian los datos.** Siempre igual: el límite inferior de la integral es el punto donde se evalúa, y la derivada sale del TFC sin resolver ninguna ecuación diferencial.

> [!CAUTION]
> **Ojo:** no hace falta hallar $f$: alcanza con $f(2)$ y $f'(2)$.

### E3 · Ej. 1b — Límite en 0 de la integral de 1 − e^t entre 0 y 3x, sobre x sen x
<!-- temas: TFC -->

> Verdadero o falso: $\displaystyle\lim_{x\to 0} \frac{\int_0^{3x} (1 - e^t)\,dt}{x\,\mathrm{sen}\,x} = -\frac{9}{2}$.

Al reemplazar, arriba queda $\int_0^0 = 0$ y abajo 0: es $\frac{0}{0}$. **L'Hôpital**, derivando el numerador con el TFC y la cadena:

$$
\lim_{x\to 0} \frac{3\,(1 - e^{3x})}{\mathrm{sen}\,x + x\cos x} \quad \text{(otra vez } \tfrac{0}{0}\text{)}
\quad = \lim_{x\to 0} \frac{-9\,e^{3x}}{2\cos x - x\,\mathrm{sen}\,x} = \frac{-9}{2}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_tfc_e3.png)

**Otra forma.** La integral se puede calcular: $\int_0^{3x}(1 - e^t)\,dt = 3x - e^{3x} + 1$, y después L'Hôpital dos veces igual.

> [!CAUTION]
> **Ojo:** al derivar $\int_0^{3x}$ se multiplica por 3 (derivada del límite superior). Sin ese 3 sale $-\frac{3}{2}$.

### E4 · Ej. 4 — Recta tangente en x = 1 a la integral de t³/(t^4 + 1) entre −1 y x
<!-- temas: TFC -->

> Determinar la ecuación de la recta tangente al gráfico de $F(x) = \displaystyle\int_{-1}^x \frac{t^3}{t^4+1}\,dt$ en $x = 1$.

**$F(1)$.** $\int_{-1}^1 \frac{t^3}{t^4+1}\,dt$: el integrando es **impar** y el intervalo simétrico, así que ${\color{RoyalBlue}F(1) = 0}$. (Con la primitiva: $\frac{1}{4}\ln(t^4+1)\Big|_{-1}^1 = \frac{1}{4}(\ln 2 - \ln 2) = 0$.)

**$F'(1)$.** TFC: $F'(x) = \frac{x^3}{x^4+1}$, ${\color{RoyalBlue}F'(1) = \frac{1}{2}}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{y = \tfrac{1}{2}(x-1)}}$. Coincide con la cátedra.

![](figuras/fig_tfc_e4.png)

> [!CAUTION]
> **Ojo:** $F(1)$ no es 0 porque «el límite es 1»: es 0 porque las dos mitades del intervalo se cancelan. Con límite inferior 0 habría dado $\frac{1}{4}\ln 2$.

### E5 · Ej. 4 — Taylor de grado 2 de 2x³ + 1 menos la integral de f(t − 1) entre 1 y x
<!-- temas: TAY TFC -->

> Indicar el polinomio de Taylor de grado 2 asociado a $F(x) = 2x^3 + 1 - \displaystyle\int_1^x f(t-1)\,dt$ en $x = 1$, sabiendo que $P(x) = \frac{1}{2} + x - 3x^2$ es el polinomio de Mac Laurin de segundo grado de $f$.

**Datos de $f$ en 0** (leídos del polinomio): ${\color{RoyalBlue}f(0) = \frac{1}{2}}$, ${\color{RoyalBlue}f'(0) = 1}$, ${\color{RoyalBlue}f''(0) = 2\cdot(-3) = -6}$ (este no se usa).

**Derivadas de $F$.** El TFC da $f(x - 1)$, que en $x = 1$ es $f(0)$:

$$
\begin{aligned}
F(1) &= 2 + 1 - 0 = {\color{RoyalBlue}3} \\
F'(x) &= 6x^2 - f(x-1) & F'(1) &= 6 - \tfrac{1}{2} = {\color{RoyalBlue}\tfrac{11}{2}} \\
F''(x) &= 12x - f'(x-1) & F''(1) &= 12 - 1 = {\color{RoyalBlue}11}
\end{aligned}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{P_2(x) = 3 + \tfrac{11}{2}(x-1) + \tfrac{11}{2}(x-1)^2}}$. Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** el polinomio de $f$ está centrado en 0, y el de $F$ en 1: el $f(x-1)$ es justamente el puente. Usar $f(1)$ en vez de $f(0)$ es el error típico.

### E6 · Ej. 4 — Crecimiento y concavidad de la integral de 1/(t² + 2) entre x² y 4
<!-- temas: TFC -->

> Indicar los intervalos de crecimiento, decrecimiento, concavidad positiva y concavidad negativa de $F(x) = \displaystyle\int_{x^2}^4 \frac{1}{t^2+2}\,dt$.

**$F'$.** El límite variable es el **inferior**: lleva signo menos.

$$
F'(x) = -\frac{1}{(x^2)^2 + 2}\cdot 2x = {\color{RoyalBlue}-\frac{2x}{x^4+2}}
$$

El denominador es siempre positivo: $F' > 0$ si $x < 0$ y $F' < 0$ si $x > 0$.

**$F''$** (cociente):

$$
F''(x) = -\frac{2\,(x^4+2) - 2x\cdot 4x^3}{(x^4+2)^2} = \frac{6x^4 - 4}{(x^4+2)^2}
$$

$F'' > 0 \iff x^4 > \frac{2}{3} \iff |x| > \sqrt[4]{2/3}$.

> [!TIP]
> **Respuesta:** crece en ${\color{ForestGreen}\boxed{(-\infty;\,0)}}$ y decrece en ${\color{ForestGreen}\boxed{(0;\,+\infty)}}$ (máximo en $x = 0$); cóncava positiva en $\left(-\infty;\,-\sqrt[4]{2/3}\right) \cup \left(\sqrt[4]{2/3};\,+\infty\right)$ y negativa en $\left(-\sqrt[4]{2/3};\,\sqrt[4]{2/3}\right)$. Coincide con la cátedra.

![](figuras/fig_tfc_e6.png)

> [!CAUTION]
> **Ojo:** $\int_{x^2}^4 = -\int_4^{x^2}$: con el límite variable abajo, la derivada cambia de signo. Olvidarlo invierte crecimiento y decrecimiento.

### E7 · Ej. 5 — Taylor de grado 2 de la integral de t f(t) entre 4 y x² + 3
<!-- temas: TAY TFC -->

> Calcular el polinomio de Taylor de segundo grado en potencias de $(x-1)$ asociado a $G(x) = \displaystyle\int_4^{x^2+3} t\,f(t)\,dt$, sabiendo que $y = 5x - 18$ es la recta tangente a $f$ en $x = 4$.

**Datos de $f$.** ${\color{RoyalBlue}f'(4) = 5}$, ${\color{RoyalBlue}f(4) = 20 - 18 = 2}$. En $x = 1$ el límite superior vale $1 + 3 = 4$.

**Nombrar el integrando.** $h(t) = t\,f(t)$: $h(4) = 8$, $h'(t) = f(t) + t\,f'(t)$, $h'(4) = 2 + 20 = 22$.

**Derivadas de $G$.**

$$
G'(x) = h(x^2+3)\cdot 2x \qquad G''(x) = h'(x^2+3)\cdot 4x^2 + 2\,h(x^2+3)
$$

$$
G(1) = 0 \qquad G'(1) = 8 \cdot 2 = {\color{RoyalBlue}16} \qquad G''(1) = 22\cdot 4 + 2 \cdot 8 = {\color{RoyalBlue}104}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{P_2(x) = 16\,(x-1) + 52\,(x-1)^2}}$. Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** el integrando es $t\,f(t)$, no $f(t)$: al evaluar se multiplica por el 4 ($h(4) = 4 \cdot 2$), y su derivada lleva regla del producto.

### H · Ej. 5a — ¿1 + 5(x − 1) + 10(x − 1)² aproxima a x más una integral entre x y x²?
<!-- temas: TAY TFC -->

> Verdadero o falso: $F(x) = x + \displaystyle\int_x^{x^2}\big(e^{t-1} + 3t\big)\,dt$ puede aproximarse en un entorno de $x_0 = 1$ mediante $P(x) = 1 + 5(x-1) + 10(x-1)^2$.

Hay que ver si $P$ es el polinomio de Taylor de grado 2 de $F$ en 1. Con $h(t) = e^{t-1} + 3t$ ($h(1) = 4$, $h'(t) = e^{t-1} + 3$, $h'(1) = 4$):

$$
\begin{aligned}
F(1) &= 1 + \int_1^1 = {\color{RoyalBlue}1} \\
F'(x) &= 1 + h(x^2)\cdot 2x - h(x) & F'(1) &= 1 + 8 - 4 = {\color{RoyalBlue}5} \\
F''(x) &= h'(x^2)\cdot 4x^2 + 2\,h(x^2) - h'(x) & F''(1) &= 16 + 8 - 4 = {\color{RoyalBlue}20}
\end{aligned}
$$

$P_2(x) = 1 + 5(x-1) + \frac{20}{2}(x-1)^2 = 1 + 5(x-1) + 10(x-1)^2$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: es el polinomio de Taylor de grado 2 de $F$ en $x = 1$.

![](figuras/fig_tfc_h.png)

> [!CAUTION]
> **Ojo:** con los dos límites variables, la derivada tiene dos términos, y el de abajo resta: $h(x^2)\cdot 2x - h(x)\cdot 1$.

### P · Ej. 5c — Límite en 0 de una integral hasta ln(1 + x²), sobre e^(x²) − 1
<!-- temas: TFC -->

> Verdadero o falso: $\displaystyle\lim_{x\to 0} \frac{\int_0^{\ln(1+x^2)} \sqrt{1+t^2}\,dt}{e^{x^2} - 1} = 0$.

Es $\frac{0}{0}$ (arriba $\int_0^0$, abajo $e^0 - 1$). **L'Hôpital** con el TFC y la cadena (la derivada de $\ln(1+x^2)$ es $\frac{2x}{1+x^2}$):

$$
\lim_{x\to 0} \frac{\sqrt{1 + \ln^2(1+x^2)}\cdot\frac{2x}{1+x^2}}{2x\,e^{x^2}} = \lim_{x\to 0} \frac{\sqrt{1 + \ln^2(1+x^2)}}{(1+x^2)\,e^{x^2}} = \frac{1}{1\cdot 1} = 1
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: el límite vale 1.

![](figuras/fig_tfc_p.png)

> [!CAUTION]
> **Ojo:** el $2x$ se simplifica antes de reemplazar; si se reemplaza primero, vuelve a quedar $\frac{0}{0}$.

### P · Ej. 5d — ¿La integral de ln t entre 1 y x³ es ≈ 9/2 (x − 1)² + 6 (x − 1)³?
<!-- temas: TAY TFC -->

> Verdadero o falso: en un entorno de $x = 1$ se cumple $\displaystyle\int_1^{x^3} \ln t\,dt \cong \frac{9}{2}(x-1)^2 + 6(x-1)^3$.

Se calcula el polinomio de Taylor de grado 3 de $G(x) = \int_1^{x^3}\ln t\,dt$ en 1:

$$
\begin{aligned}
G(1) &= 0 \\
G'(x) &= \ln(x^3)\cdot 3x^2 = 9x^2\ln x & G'(1) &= 0 \\
G''(x) &= 18x\ln x + 9x & G''(1) &= {\color{RoyalBlue}9} \\
G'''(x) &= 18\ln x + 18 + 9 & G'''(1) &= {\color{RoyalBlue}27}
\end{aligned}
$$

$$
P_3(x) = \frac{9}{2}(x-1)^2 + \frac{27}{6}(x-1)^3 = \frac{9}{2}(x-1)^2 + \frac{9}{2}(x-1)^3
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: el coeficiente de $(x-1)^3$ es $\frac{9}{2}$, no 6. (Hasta grado 2 coincide.)

![](figuras/fig_tfc_p5d.png)

> [!CAUTION]
> **Ojo:** $\ln(x^3) = 3\ln x$; con el $3x^2$ de la cadena queda $9x^2\ln x$. El coeficiente de grado 3 es $\frac{G'''(1)}{3!}$.

### I · Ej. 1a — Punto de inflexión de 3 menos la integral de e^(−t²) entre x y 0
<!-- temas: TFC -->

> Verdadero o falso: la función $F(x) = 3 - \displaystyle\int_x^0 e^{-t^2}\,dt$ presenta un punto de inflexión en $x = 0$.

Se invierten los límites para tener la $x$ arriba: $F(x) = 3 + \int_0^x e^{-t^2}\,dt$.

$$
F'(x) = e^{-x^2} \qquad F''(x) = -2x\,e^{-x^2}
$$

$F''(0) = 0$ y **cambia de signo**: $F'' > 0$ si $x < 0$ y $F'' < 0$ si $x > 0$ ($e^{-x^2}$ es siempre positiva). $F$ es continua en 0: hay inflexión.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: la concavidad pasa de positiva a negativa en $(0;\,3)$.

![](figuras/fig_tfc_i.png)

> [!CAUTION]
> **Ojo:** $F''(0) = 0$ solo no alcanza para decir inflexión: hay que mostrar el **cambio de signo** de $F''$.

### V1 · Ej. 1a — −x/5 más la integral de √(1 + f²) entre 0 y x³ + x es creciente
<!-- temas: TFC -->

> Sea $f$ continua. Verdadero o falso: si $G(x) = -\frac{1}{5}x + \displaystyle\int_0^{x^3+x}\sqrt{1 + f^2(t)}\,dt$, entonces $G$ es estrictamente creciente.

TFC con cadena:

$$
G'(x) = -\frac{1}{5} + \underbrace{\sqrt{1 + f^2(x^3+x)}}_{\ge\, 1}\cdot\underbrace{(3x^2 + 1)}_{\ge\, 1} \ge 1 - \frac{1}{5} = \frac{4}{5} > 0
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: $G' > 0$ para todo $x$. Coincide con la resolución de van Os.

> [!CAUTION]
> **Ojo:** no se conoce $f$: la clave es acotar. $\sqrt{1 + f^2} \ge 1$ porque $f^2 \ge 0$.

### V2 · Ej. 1b — Límite en 0 de la integral de e^(−t³) entre x² y x² − x, sobre sen x
<!-- temas: TFC -->

> Verdadero o falso: $\displaystyle\lim_{x\to 0}\left[\frac{1}{\mathrm{sen}\,x}\int_{x^2}^{x^2-x} e^{-t^3}\,dt\right] = 1$.

En $x = 0$ los dos límites valen 0: es $\frac{0}{0}$. **L'Hôpital** con los dos límites variables:

$$
\lim_{x\to 0} \frac{e^{-(x^2-x)^3}\,(2x - 1) - e^{-x^6}\cdot 2x}{\cos x} = \frac{1\cdot(-1) - 1\cdot 0}{1} = -1
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: el límite vale $-1$. Coincide con la resolución de van Os.

![](figuras/fig_tfc_v2.png)

> [!CAUTION]
> **Ojo:** el límite superior $x^2 - x$ es **menor** que el inferior para $x$ chico positivo: por eso el resultado es negativo.
<!-- salto-pagina -->

## Tema 6 — Integrales impropias

### Lo que hay que saber

**Cuándo una integral es impropia.** Barrow pide una función continua en un intervalo **cerrado y acotado**. La integral es impropia si falla alguna de las dos cosas:

- **un límite es infinito**: $\int_a^{\infty}$, $\int_{-\infty}^b$, $\int_{-\infty}^{\infty}$;
- **el integrando no está acotado** en un extremo: el denominador se anula ($\frac{1}{x\ln^3 x}$ en $x = 1$, $\frac{1}{\sqrt{5-x}}$ en $x = 5$) o aparece $\ln x$ en $x = 0$.

Mirar siempre si el denominador se anula **dentro** de $[a;\,b]$: es el error más común, y la calculadora lo «avisa» con un error.

**Cómo se calcula.** Se reemplaza el extremo problemático por una letra y se toma límite:

$$
\int_a^{\infty} f = \lim_{b\to+\infty}\int_a^b f \qquad\qquad \int_a^b f = \lim_{\varepsilon\to a^+}\int_{\varepsilon}^b f \quad (f \text{ no acotada en } a)
$$

Si el límite es un número, la integral **converge** y vale ese número; si es infinito o no existe, **diverge**. Con $\int_{-\infty}^{\infty}$ se parte en dos (por ejemplo en 0) y **cada mitad** tiene que converger.

**Las de referencia** (todas las demás se llevan a estas con una sustitución):

$$
\int_1^{\infty}\frac{dx}{x^p} \;\text{converge} \iff p > 1 \;\Big(\text{vale } \tfrac{1}{p-1}\Big)
\qquad\qquad
\int_0^1 \frac{dx}{x^p} \;\text{converge} \iff p < 1 \;\Big(\text{vale } \tfrac{1}{1-p}\Big)
$$

Con $p = 1$ divergen las dos ($\ln x$ no tiene límite finito ni en $\infty$ ni en $0^+$).

**Límites que aparecen** (salen con L'Hôpital): $x\,e^{-x} \to 0$ cuando $x \to +\infty$; $x\ln x \to 0$ cuando $x \to 0^+$; $\mathrm{arctg}\,x \to \frac{\pi}{2}$ cuando $x \to +\infty$; $e^b\cdot(\text{acotada}) \to 0$ cuando $b \to -\infty$.

**Para el V o F.** «Converge» o «diverge» se justifica **calculando el límite** (o comparando con una de referencia). Decir «la calculadora da error» no justifica.

### R · Ej. 1a y E5 · Ej. 1b — Integrales de 1/(x ln³ x) y de 1/(x ln² x) entre 1 y e
<!-- temas: IMP -->

> **R:** Verdadero o falso: $\displaystyle\int_1^e \frac{dx}{x\ln^3 x}$ es divergente.
>
> **E5:** Verdadero o falso: $\displaystyle\int_1^e \frac{dx}{x\ln^2 x}$ es convergente.

**Paso 1: es impropia.** En $x = 1$, $\ln 1 = 0$: el integrando no está acotado.

**Paso 2: primitiva** con $u = \ln x$, $du = \frac{dx}{x}$: $\int u^{-3}\,du = {\color{RoyalBlue}-\frac{1}{2\ln^2 x}}$ (R) e $\int u^{-2}\,du = {\color{RoyalBlue}-\frac{1}{\ln x}}$ (E5).

**Paso 3: límite.** Con $\ln e = 1$:

$$
\text{R:}\ \lim_{a\to 1^+}\left(-\frac{1}{2} + \frac{1}{2\ln^2 a}\right) = +\infty
\qquad\qquad
\text{E5:}\ \lim_{a\to 1^+}\left(-1 + \frac{1}{\ln a}\right) = +\infty
$$

porque $\ln a \to 0^+$.

> [!TIP]
> **Respuesta:** R: ${\color{ForestGreen}\boxed{\text{Verdadero}}}$ (diverge). E5: ${\color{ForestGreen}\boxed{\text{Falso}}}$ (también diverge). El E5 coincide con la cátedra.

![](figuras/fig_imp_r.png)

**Si cambian los datos.** Con la sustitución queda $\int_0^1 \frac{du}{u^p}$: diverge si $p \ge 1$ y converge si $p < 1$. Con $\frac{1}{x\sqrt{\ln x}}$ ($p = \frac{1}{2}$) converge y vale 2.

> [!CAUTION]
> **Ojo:** el error de la calculadora indica que es impropia, no que diverja: $\int_0^1 \frac{dx}{\sqrt{x}} = 2$ tiene el mismo problema y converge.

### E2 · Ej. 1b — Integral de x/(x² − 1)² entre 1 y 2
<!-- temas: IMP -->

> Verdadero o falso: $\displaystyle\int_1^2 \frac{x}{(x^2-1)^2}\,dx$ es convergente.

En $x = 1$ el denominador vale 0. Sustitución $u = x^2 - 1$, $du = 2x\,dx$: primitiva $\frac{1}{2}\int u^{-2}\,du = -\frac{1}{2(x^2-1)}$.

$$
\lim_{a\to 1^+}\left[-\frac{1}{2(x^2-1)}\right]_a^2 = -\frac{1}{6} + \lim_{a\to 1^+}\frac{1}{2(a^2-1)} = +\infty
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: diverge. Coincide con la cátedra.

![](figuras/fig_imp_e2.png)

> [!CAUTION]
> **Ojo:** con la sustitución, los límites pasan a $u = 0$ y $u = 3$: es $\frac{1}{2}\int_0^3 \frac{du}{u^2}$, con $p = 2 \ge 1$.

### E4 · Ej. 1a — Integral de ln x / x entre 0 y 1
<!-- temas: IMP -->

> Verdadero o falso: $\displaystyle\int_0^1 \frac{\ln x}{x}\,dx$ es convergente.

En $x = 0$ el integrando no está acotado ($\ln x \to -\infty$ y $\frac{1}{x} \to +\infty$). Primitiva con $u = \ln x$: $\frac{\ln^2 x}{2}$.

$$
\lim_{a\to 0^+}\left[\frac{\ln^2 x}{2}\right]_a^1 = 0 - \lim_{a\to 0^+}\frac{\ln^2 a}{2} = -\infty
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: diverge. Coincide con la cátedra.

![](figuras/fig_imp_e4.png)

> [!CAUTION]
> **Ojo:** $\ln^2 a = (\ln a)^2 \to +\infty$ aunque $\ln a \to -\infty$: el cuadrado es positivo.

### E6 · Ej. 1b — Integral de 1/√(5 − x) entre 0 y 5
<!-- temas: IMP -->

> Verdadero o falso: $\displaystyle\int_0^5 \frac{dx}{\sqrt{5-x}}$ es divergente.

En $x = 5$ el denominador vale 0. Con $u = 5 - x$, $du = -dx$: primitiva $-2\sqrt{5-x}$.

$$
\lim_{b\to 5^-}\Big[-2\sqrt{5-x}\Big]_0^b = \lim_{b\to 5^-}\left(-2\sqrt{5-b}\right) + 2\sqrt{5} = 2\sqrt{5}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: converge y vale $2\sqrt{5}$. Coincide con la cátedra.

![](figuras/fig_imp_e6.png)

> [!CAUTION]
> **Ojo:** el signo de $du = -dx$: sin él, la primitiva sale $+2\sqrt{5-x}$ y el resultado, $-2\sqrt{5}$, negativo, imposible para un integrando positivo.

### E7 · Ej. 4 — Integral de ln x entre 0 y r, con r el radio de una serie de potencias
<!-- temas: IMP POT -->

> Analizar la convergencia de $\displaystyle\int_0^r \ln x\,dx$, siendo $r$ el radio de convergencia de $\displaystyle\sum_{n=0}^{\infty}\frac{n+1}{e^n}\,(x-2)^n$.

**El radio** (D'Alembert, Tema 8):

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{n+2}{e^{n+1}}\cdot\frac{e^n}{n+1}\,|x-2| = \frac{n+2}{n+1}\cdot\frac{|x-2|}{e} \;\to\; \frac{|x-2|}{e} < 1 \iff |x-2| < e
$$

${\color{RoyalBlue}r = e}$.

**La integral.** En $x = 0$, $\ln x \to -\infty$: impropia. $\int \ln x\,dx = x\ln x - x$ (partes):

$$
\lim_{a\to 0^+}\Big[x\ln x - x\Big]_a^e = (e - e) - \lim_{a\to 0^+}(a\ln a - a) = 0 - 0 = 0
$$

usando $a\ln a \to 0$ (L'Hôpital en $\frac{\ln a}{1/a}$).

> [!TIP]
> **Respuesta:** $r = e$; la integral ${\color{ForestGreen}\boxed{\text{converge y vale } 0}}$. Coincide con la cátedra.

![](figuras/fig_imp_e7.png)

> [!CAUTION]
> **Ojo:** que valga 0 no significa que no haya área: la parte negativa ($\int_0^1 \ln x = -1$) y la positiva ($\int_1^e \ln x = 1$) se cancelan.

### P · Ej. 5a — Integral de x e^(−x) entre 0 e ∞ y el intervalo de una serie
<!-- temas: IMP POT -->

> Verdadero o falso: la integral $\displaystyle\int_0^{+\infty} x\,e^{-x}\,dx$ converge a un valor $k$ real que pertenece al intervalo de convergencia de $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n+1}(x-1)^n}{n}$.

**La integral.** Partes con $u = x$, $dv = e^{-x}\,dx$: $\int x\,e^{-x}\,dx = -x\,e^{-x} - e^{-x}$.

$$
k = \lim_{b\to+\infty}\Big[-x\,e^{-x} - e^{-x}\Big]_0^b = \lim_{b\to+\infty}\left(-b\,e^{-b} - e^{-b}\right) - (0 - 1) = {\color{RoyalBlue}1}
$$

**El intervalo.** D'Alembert: $\frac{n}{n+1}\,|x - 1| \to |x-1| < 1$, o sea $0 < x < 2$. Extremos:

- $x = 2$: $\sum\frac{(-1)^{n+1}}{n}$, armónica alternada: converge (Leibniz).
- $x = 0$: $(-1)^{n+1}(-1)^n = -1$: $-\sum\frac{1}{n}$, diverge.

Intervalo ${\color{RoyalBlue}(0;\,2]}$, y $k = 1$ está adentro (es el centro).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: $k = 1 \in (0;\,2]$.

![](figuras/fig_imp_p.png)

> [!CAUTION]
> **Ojo:** $b\,e^{-b} \to 0$ se justifica con L'Hôpital en $\frac{b}{e^b}$. Y para este V o F alcanza con el intervalo abierto $(0;\,2)$, porque $k$ es el centro; los extremos se estudian igual para dar el intervalo completo.

### V1 · Ej. 1b — Integral de e^x sen(2x) entre −∞ y 0
<!-- temas: IMP -->

> Verdadero o falso: $\displaystyle\int_{-\infty}^0 e^x\,\mathrm{sen}(2x)\,dx$ es convergente.

**Primitiva: partes cíclica.** Con $I = \int e^x\,\mathrm{sen}(2x)\,dx$, partes dos veces ($dv = e^x\,dx$ en las dos):

$$
I = e^x\,\mathrm{sen}(2x) - 2\int e^x\cos(2x)\,dx = e^x\,\mathrm{sen}(2x) - 2\Big[e^x\cos(2x) + 2I\Big]
$$

$$
5I = e^x\big(\mathrm{sen}(2x) - 2\cos(2x)\big) \quad\Rightarrow\quad I = {\color{RoyalBlue}\frac{e^x}{5}\big(\mathrm{sen}(2x) - 2\cos(2x)\big)}
$$

**Límite.** En 0 vale $\frac{1}{5}(0 - 2) = -\frac{2}{5}$. Cuando $b \to -\infty$, $e^b \to 0$ y el paréntesis está acotado (entre $-3$ y 3): tiende a 0.

$$
\int_{-\infty}^0 e^x\,\mathrm{sen}(2x)\,dx = -\frac{2}{5} - 0 = -\frac{2}{5}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: converge a $-\frac{2}{5}$. Coincide con la resolución de van Os.

![](figuras/fig_imp_v1.png)

> [!CAUTION]
> **Ojo:** $\lim_{b\to-\infty}\mathrm{sen}(2b)$ no existe, pero no hace falta: «acotada por algo que tiende a 0» tiende a 0.

### V2 · Ej. 3b — Integral de 1/(3 + x²) entre 0 e ∞
<!-- temas: IMP -->

> Calcular sin usar tablas $\displaystyle\int_0^{+\infty}\frac{dx}{3 + x^2}$.

Se saca el 3 para llegar a $\frac{1}{1 + z^2}$: $\frac{1}{3 + x^2} = \frac{1}{3}\cdot\frac{1}{1 + (x/\sqrt{3})^2}$. Con $z = \frac{x}{\sqrt{3}}$, $dx = \sqrt{3}\,dz$:

$$
\int\frac{dx}{3 + x^2} = \frac{\sqrt{3}}{3}\,\mathrm{arctg}\frac{x}{\sqrt{3}} + C
\qquad
\lim_{b\to+\infty}\frac{\sqrt{3}}{3}\left(\mathrm{arctg}\frac{b}{\sqrt{3}} - 0\right) = \frac{\sqrt{3}}{3}\cdot\frac{\pi}{2}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\tfrac{\sqrt{3}\,\pi}{6} \approx 0{,}907}}$. Coincide con la resolución de van Os.

![](figuras/fig_imp_v2.png)

> [!CAUTION]
> **Ojo:** el factor $\sqrt{3}$ del $dx$: sin él queda $\frac{1}{3}\cdot\frac{\pi}{2}$.

### V3 · Ej. 1b — Integral de 1/√(1 − x²) entre 0 y 1
<!-- temas: IMP -->

> Verdadero o falso: $\displaystyle\int_0^1\frac{dx}{\sqrt{1-x^2}}$ es divergente.

En $x = 1$ el denominador vale 0. La primitiva es inmediata, $\mathrm{arcsen}\,x$:

$$
\lim_{\varepsilon\to 0^+}\Big[\mathrm{arcsen}\,x\Big]_0^{1-\varepsilon} = \mathrm{arcsen}\,1 - 0 = \frac{\pi}{2}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: converge a $\frac{\pi}{2}$. Coincide con la resolución de van Os.

![](figuras/fig_imp_v3.png)

> [!CAUTION]
> **Ojo:** que sea impropia no la hace divergente. Acá $\mathrm{arcsen}$ es continua en 1 y el límite es un número.
<!-- salto-pagina -->

## Tema 7 — Sucesiones y series numéricas

### Lo que hay que saber

**Sucesiones.** Una sucesión $(a_n)$ es una lista infinita de números; interesa su límite cuando $n \to \infty$. Herramientas:

- **Encaje (sándwich):** si $b_n \le a_n \le c_n$ y $b_n$, $c_n$ tienden al mismo $L$, entonces $a_n \to L$.
- **Órdenes de infinito:** $\ln n \ll n^p \ll a^n \ll n! \ll n^n$ (cada uno «gana» al anterior). Por eso $\frac{2^n}{n!} \to 0$ y $\frac{n}{3^n} \to 0$. También $\sqrt[n]{n} \to 1$.
- Que una sucesión sea **decreciente no implica** que tienda a $-\infty$: $\frac{1}{n}$ decrece y tiende a 0. (Decreciente y acotada inferiormente $\Rightarrow$ converge.)

**Series.** Una serie $\sum a_n$ **converge** si la sucesión de **sumas parciales** $S_n = a_1 + \dots + a_n$ tiene límite finito $S$, que es la suma. Al revés, $a_n = S_n - S_{n-1}$.

**Condición necesaria.** Si $\sum a_n$ converge, entonces $a_n \to 0$. Se usa al revés: **si $a_n \not\to 0$, la serie diverge**. Pero $a_n \to 0$ no alcanza: $\sum\frac{1}{n}$ diverge.

**Las de referencia.**

| Serie | Converge si | Suma |
|---|---|---|
| geométrica $\sum_{n=k}^{\infty} a\,r^n$ | $\lvert r\rvert < 1$ | $\dfrac{\text{primer término}}{1 - r}$ |
| telescópica $\sum (b_n - b_{n+1})$ | $b_n$ tiene límite | $b_1 - \lim b_n$ |
| $p$-serie $\sum \frac{1}{n^p}$ | $p > 1$ | — |

Para llevar a geométrica se separan las potencias: $\frac{2^{n+1}}{5^n} = 2\left(\frac{2}{5}\right)^n$, $\frac{(-2)^n}{5^{n+1}} = \frac{1}{5}\left(-\frac{2}{5}\right)^n$. El «primer término» es el de la $n$ donde **empieza** la suma.

**Criterios para series de términos positivos.**

| Criterio | Cómo | Conclusión |
|---|---|---|
| comparación en el límite | $\lim\frac{a_n}{b_n} = L$, con $0 < L < \infty$ | $\sum a_n$ y $\sum b_n$ hacen lo mismo |
| D'Alembert (cociente) | $L = \lim\frac{a_{n+1}}{a_n}$ | $L < 1$ converge; $L > 1$ diverge; $L = 1$ no decide |
| Cauchy (raíz) | $L = \lim\sqrt[n]{a_n}$ | igual que D'Alembert |

D'Alembert conviene con factoriales y potencias $a^n$; la comparación en el límite, con cocientes de potencias de $n$ (se compara con $\frac{1}{n^p}$, con $p$ = grado de abajo menos grado de arriba).

**Series alternadas.** $\sum(-1)^n b_n$ con $b_n > 0$. **Leibniz:** si $b_n$ decrece y $b_n \to 0$, converge. Si además $\sum b_n$ converge, la convergencia es **absoluta**; si $\sum b_n$ diverge, es **condicional**. Toda serie absolutamente convergente converge.

**Para el V o F.** Nombrar el criterio, mostrar la cuenta (la razón, el límite, la comparación) y concluir. «Sumé muchos términos con la calculadora» no justifica.

### R · Ej. 1b — Suma de una geométrica de razón −2/5 desde n = 2
<!-- temas: SER -->

> Verdadero o falso: $\displaystyle\sum_{n=2}^{\infty}\frac{(-2)^n}{5^{n+1}} = \frac{1}{7}$.

**Paso 1: forma geométrica.** $\frac{(-2)^n}{5^{n+1}} = \frac{1}{5}\left(-\frac{2}{5}\right)^n$: razón ${\color{RoyalBlue}r = -\frac{2}{5}}$, $|r| < 1$, **converge**.

**Paso 2: suma.** Empieza en $n = 2$:

$$
\text{primer término} = \frac{1}{5}\cdot\frac{4}{25} = {\color{RoyalBlue}\frac{4}{125}}
\qquad 1 - r = \frac{7}{5}
\qquad S = \frac{4}{125}\cdot\frac{5}{7} = {\color{ForestGreen}\boxed{\frac{4}{175}}}
$$

> [!TIP]
> **Respuesta:** **Falso**: converge, pero suma $\frac{4}{175}$.

![](figuras/fig_ser_r.png)

**Si cambian los datos.** $\frac{1}{7}$ es la suma desde $n = 0$: $\frac{1/5}{7/5}$. Desde $n = 1$ sería $-\frac{2}{25}\cdot\frac{5}{7} = -\frac{2}{35}$.

> [!CAUTION]
> **Ojo:** la trampa es usar $\frac{a}{1 - r}$ con el término de $n = 0$ cuando la serie empieza en otro $n$. Y en el parcial hay que escribir la razón y $|r| < 1$: sin eso, el «Falso» no vale.

### M · Ej. 6 — Serie de integrales: telescópica
<!-- temas: SER -->

> Verdadero o falso: $\displaystyle\sum_{n=1}^{\infty}\int_n^{n+1}\frac{dx}{x^5}$ converge y su suma es $\frac{1}{4}$.

**Paso 1: cada término (Barrow).**

$$
\int_n^{n+1} x^{-5}\,dx = \left[-\frac{1}{4x^4}\right]_n^{n+1} = {\color{RoyalBlue}\frac{1}{4}\left[\frac{1}{n^4} - \frac{1}{(n+1)^4}\right]}
$$

Es telescópica con $b_n = \frac{1}{n^4}$.

**Paso 2: suma parcial y límite.**

$$
S_N = \frac{1}{4}\left[1 - \frac{1}{(N+1)^4}\right] \;\xrightarrow[N\to\infty]{}\; \frac{1}{4}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$: converge y suma $\frac{1}{4}$.

![](figuras/fig_ser_m.png)

**Otra forma.** Sumar las integrales sobre $[1;\,2]$, $[2;\,3]$, … es integrar sobre $[1;\,\infty)$: $\int_1^{\infty}x^{-5}\,dx = \frac{1}{4}$.

> [!CAUTION]
> **Ojo:** el término general es la **integral**, no $\frac{1}{n^5}$. En el apunte, $\sum\left[\frac{1}{(n+1)^4} - \frac{1}{n^4}\right] = -1$ se multiplica por el $-\frac{1}{4}$ de afuera: cuidado con los signos.

### E1 · Ej. 1a — Una sucesión encerrada entre dos que tienden a 2
<!-- temas: SER -->

> Verdadero o falso: si $\forall n \in \mathbb{N}$: $\dfrac{5n}{3+2n} - \dfrac{2+n}{2n} \le a_n \le \sqrt{n(n+4)} - n$, entonces $\sum a_n$ no es convergente.

**Cota inferior.** $\frac{5n}{3+2n} \to \frac{5}{2}$ y $\frac{2+n}{2n} \to \frac{1}{2}$: tiende a ${\color{RoyalBlue}2}$.

**Cota superior** (conjugado):

$$
\sqrt{n^2+4n} - n = \frac{(n^2 + 4n) - n^2}{\sqrt{n^2+4n} + n} = \frac{4n}{\sqrt{n^2+4n} + n} = \frac{4}{\sqrt{1 + 4/n} + 1} \to {\color{RoyalBlue}2}
$$

**Encaje:** $a_n \to 2 \neq 0$. Por la condición necesaria, $\sum a_n$ **diverge**.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_ser_e1.png)

> [!CAUTION]
> **Ojo:** las cotas son de $a_n$, no de $S_n$: lo que se concluye es el límite del término general.

### E3 · Ej. 1a — ¿Estrictamente decreciente implica que tiende a −∞?
<!-- temas: SER -->

> Verdadero o falso: si $(a_n)$ es estrictamente decreciente, entonces $\lim a_n = -\infty$.

Contraejemplo: $a_n = \frac{1}{n}$ es estrictamente decreciente ($\frac{1}{n+1} < \frac{1}{n}$) y $\lim\frac{1}{n} = 0$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$. Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** el contraejemplo tiene que cumplir la hipótesis (decreciente) y no la tesis. Mostrar las dos cosas.

### E4 · Ej. 1b — Dos veces la geométrica de razón 3/4 desde n = 2
<!-- temas: SER -->

> Verdadero o falso: $2\displaystyle\sum_{n=2}^{\infty}\left(\frac{3}{4}\right)^n = 8$.

Geométrica con $r = \frac{3}{4} < 1$: converge. Primer término ($n = 2$): $\frac{9}{16}$.

$$
2\cdot\frac{9/16}{1 - 3/4} = 2\cdot\frac{9}{16}\cdot 4 = {\color{ForestGreen}\boxed{\frac{9}{2}}}
$$

> [!TIP]
> **Respuesta:** **Falso**: vale $\frac{9}{2}$. (8 sería la suma desde $n = 0$.) Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** el mismo error que en el R · Ej. 1b: el primer término es el de $n = 2$.

### E5 · Ej. 1a — El cociente a(n+1)/a(n) encerrado entre dos que tienden a 3/2
<!-- temas: SER -->

> Verdadero o falso: si $\forall n \in \mathbb{N}$: $\dfrac{n^3 + 3n^2\sqrt{n^6}}{3 + 2n^5} \le \dfrac{a_{n+1}}{a_n} \le \dfrac{3\sqrt[n]{e^n\cdot n}}{2e}$, entonces $\sum a_n$ es convergente.

**Cota inferior.** $\sqrt{n^6} = n^3$, así que el numerador es $n^3 + 3n^5$:

$$
\frac{n^3 + 3n^5}{3 + 2n^5} \to {\color{RoyalBlue}\frac{3}{2}} \quad\text{(grados iguales)}
$$

**Cota superior.** $\sqrt[n]{e^n\cdot n} = e\,\sqrt[n]{n}$:

$$
\frac{3\,e\,\sqrt[n]{n}}{2e} = \frac{3}{2}\sqrt[n]{n} \to {\color{RoyalBlue}\frac{3}{2}}
$$

**Encaje y D'Alembert.** $\frac{a_{n+1}}{a_n} \to \frac{3}{2} > 1$: la serie **diverge**.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: $\sum a_n$ diverge. Coincide con la cátedra.

![](figuras/fig_ser_e5.png)

> [!CAUTION]
> **Ojo:** el texto copiado del PDF pierde la raíz y parece decir $n^3 + 3n^2 + \dots$; con eso la cota inferior tendería a 0 y no se podría concluir. Leer el enunciado en la imagen.

### E6 · Ej. 1a — Una alternada con (2n + 1)! converge absolutamente
<!-- temas: SER -->

> Verdadero o falso: $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{(2n+1)!}$ es absolutamente convergente.

Se estudia la serie de los valores absolutos, $\sum\frac{1}{(2n+1)!}$, con **D'Alembert**:

$$
\frac{a_{n+1}}{a_n} = \frac{(2n+1)!}{(2n+3)!} = \frac{1}{(2n+2)(2n+3)} \to 0 < 1
$$

Converge, así que la alternada converge absolutamente.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

> [!CAUTION]
> **Ojo:** $(2n+3)! = (2n+3)(2n+2)(2n+1)!$: el factorial «salta» dos factores, no uno.

### E7 · Ej. 1b — Suma de dos geométricas, de razones 2/5 y 3/5
<!-- temas: SER -->

> Verdadero o falso: $\displaystyle\sum_{n=0}^{\infty}\frac{2^{n+1} + 3^{n-1}}{5^n}$ es convergente y su suma es $\frac{25}{6}$.

Se separa en dos geométricas, las dos con $|r| < 1$:

$$
\sum_{n=0}^{\infty} 2\left(\frac{2}{5}\right)^n = \frac{2}{1 - 2/5} = {\color{RoyalBlue}\frac{10}{3}}
\qquad
\sum_{n=0}^{\infty}\frac{1}{3}\left(\frac{3}{5}\right)^n = \frac{1/3}{1 - 3/5} = {\color{RoyalBlue}\frac{5}{6}}
$$

$\frac{10}{3} + \frac{5}{6} = \frac{25}{6}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_ser_e7.png)

> [!CAUTION]
> **Ojo:** separar una serie en dos vale si **las dos** convergen. $3^{n-1} = \frac{1}{3}\cdot 3^n$.

### H · Ej. 5b — 1 + 2/3 + 3/9 + 4/27 + … es divergente
<!-- temas: SER -->

> Verdadero o falso: la serie $1 + \frac{2}{3} + \frac{3}{9} + \frac{4}{27} + \frac{5}{81} + \cdots$ es divergente.

**Término general.** El numerador es $n$ y el denominador $3^{n-1}$: $a_n = \frac{n}{3^{n-1}}$, $n \ge 1$.

**D'Alembert.**

$$
\frac{a_{n+1}}{a_n} = \frac{n+1}{3^n}\cdot\frac{3^{n-1}}{n} = \frac{n+1}{3n} \to \frac{1}{3} < 1
$$

Converge.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: converge. (Su suma es $\frac{9}{4}$.)

![](figuras/fig_ser_h.png)

> [!CAUTION]
> **Ojo:** en una serie dada por sus primeros términos, lo primero es escribir el término general y comprobarlo con dos o tres términos.

### P · Ej. 3 — Un límite con el término general, conocida la suma parcial
<!-- temas: SER -->

> La serie $\sum_{n\ge 1} a_n$, con $a_n > 0$, tiene suma parcial $S_n = \left(\dfrac{3n^2 + n - 6}{2n^2 - 2n + 1}\right)^2$. Calcular $\displaystyle\lim_{n\to+\infty}\left(3a_n + 6\,\frac{1 - \cos 4n}{n^2+1}\right)$.

**La serie converge.** $S_n \to \left(\frac{3}{2}\right)^2 = {\color{RoyalBlue}\frac{9}{4}}$ (grados iguales). Por la **condición necesaria**, ${\color{RoyalBlue}a_n \to 0}$. (También: $a_n = S_n - S_{n-1} \to \frac{9}{4} - \frac{9}{4} = 0$.)

**El segundo término.** $0 \le 1 - \cos 4n \le 2$ (acotada) y $\frac{1}{n^2+1} \to 0$: acotada por infinitésimo, tiende a 0.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{0}}$.

![](figuras/fig_ser_p.png)

> [!CAUTION]
> **Ojo:** no hace falta calcular $a_n$. Y $\lim\cos 4n$ no existe: no se puede separar el límite del producto.
>
> **Detalle del enunciado:** con esa $S_n$ la hipótesis $a_n > 0$ no se cumple: $S_n$ baja hacia $\frac{9}{4}$ desde arriba, así que $a_n = S_n - S_{n-1} < 0$ desde $n = 4$ (ver la figura). La respuesta no cambia, porque solo usa que $S_n$ converge.

### I · Ej. 1b — ¿La sucesión 2 a la n sobre n! no converge?
<!-- temas: SER -->

> Verdadero o falso: la sucesión de término general $\left\{\frac{2^n}{n!}\right\}_{n\in\mathbb{N}}$ no converge.

Se escribe como producto: $\frac{2^n}{n!} = \frac{2}{1}\cdot\frac{2}{2}\cdot\frac{2}{3}\cdots\frac{2}{n}$. Desde el tercero, cada factor es $\le \frac{2}{3}$:

$$
0 < \frac{2^n}{n!} \le 2\cdot 1\cdot\left(\frac{2}{3}\right)^{n-2} \;\to\; 0
$$

Por **encaje**, $\frac{2^n}{n!} \to 0$: converge.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: converge a 0.

![](figuras/fig_ser_i1.png)

**Otra forma.** $\sum\frac{2^n}{n!}$ converge por D'Alembert ($\frac{2}{n+1} \to 0$), así que su término general tiende a 0.

> [!CAUTION]
> **Ojo:** es una **sucesión**, no una serie: se pregunta por el límite de $a_n$.

### I · Ej. 4 — Alternada con √(n + 2): ¿absoluta o condicional?
<!-- temas: SER -->

> Analizar si la serie $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{\sqrt{n+2}}$ es, o no, convergente; si lo es, determinar si su convergencia es absoluta o condicional.

**Leibniz.** $b_n = \frac{1}{\sqrt{n+2}} > 0$, decrece (el denominador crece) y tiende a 0: **converge**.

**Valores absolutos.** $\sum\frac{1}{\sqrt{n+2}}$: comparación en el límite con $\frac{1}{\sqrt{n}}$, una $p$-serie con $p = \frac{1}{2} \le 1$ que diverge:

$$
\lim\frac{1/\sqrt{n+2}}{1/\sqrt{n}} = \lim\sqrt{\frac{n}{n+2}} = 1
$$

Diverge.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{converge condicionalmente}}}$.

![](figuras/fig_ser_i4.png)

> [!CAUTION]
> **Ojo:** las tres condiciones de Leibniz se escriben ($b_n > 0$, decreciente, $\to 0$). Y «condicional» exige mostrar que la de valores absolutos **diverge**.

### V2 · Ej. 1a — Una geométrica de razón 2/5 desde n = 3
<!-- temas: SER -->

> Verdadero o falso: la serie $\displaystyle\sum_{n=3}^{\infty}\frac{2^{n+2}}{5^{n-2}}$ es convergente y su suma vale $\frac{500}{3}$.

$\frac{2^{n+2}}{5^{n-2}} = \frac{4\cdot 2^n}{5^n/25} = 100\left(\frac{2}{5}\right)^n$: geométrica con $r = \frac{2}{5}$, converge. Primer término ($n = 3$): $100\cdot\frac{8}{125} = \frac{32}{5}$.

$$
S = \frac{32/5}{3/5} = {\color{ForestGreen}\boxed{\frac{32}{3}}}
$$

> [!TIP]
> **Respuesta:** **Falso**: converge, pero suma $\frac{32}{3}$. ($\frac{500}{3}$ es la suma desde $n = 0$.) Coincide con la resolución de van Os.

> [!CAUTION]
> **Ojo:** $5^{n-2}$ en el denominador da $25$ en el **numerador**.

### V2 · Ej. 2 — Sumas parciales entre dos cotas: acotadas y con suma 1/2
<!-- temas: SER -->

> La sucesión de sumas parciales $(s_n)$ de la serie de términos positivos $\sum a_n$ cumple, $\forall n \in \mathbb{N}$: $\dfrac{1 + 2n^3}{4n^3 - 1} \le s_n \le \dfrac{3 + n^2}{n^2 + 1} - \dfrac{1}{2}$. Verificar que $(s_n)$ está acotada y calcular la suma de la serie.

**Acotada.** La inferior es positiva. La superior: $\frac{3 + n^2}{n^2+1} = 1 + \frac{2}{n^2+1} \le 2$, así que $s_n \le 2 - \frac{1}{2} = \frac{3}{2}$. Entonces $0 < s_n \le \frac{3}{2}$.

**Límite.** $\frac{1 + 2n^3}{4n^3 - 1} \to \frac{1}{2}$ y $\frac{3 + n^2}{n^2+1} - \frac{1}{2} \to 1 - \frac{1}{2} = \frac{1}{2}$. Por **encaje**, $s_n \to \frac{1}{2}$.

> [!TIP]
> **Respuesta:** $0 < s_n \le \frac{3}{2}$; la serie converge y su suma es ${\color{ForestGreen}\boxed{\tfrac{1}{2}}}$. Coincide con la resolución de van Os.

![](figuras/fig_ser_v2.png)

> [!CAUTION]
> **Ojo:** la suma de una serie es el **límite de las sumas parciales**: con las cotas de $s_n$ no hace falta conocer $a_n$.
<!-- salto-pagina -->

## Tema 8 — Series de potencias

### Lo que hay que saber

**Qué es.** Una serie de potencias centrada en $x_0$ es $\sum c_n\,(x - x_0)^n$: para cada $x$ es una serie numérica, que puede converger o no. Siempre converge en el centro. Hay un **radio** $R$ tal que converge (absolutamente) si $|x - x_0| < R$ y diverge si $|x - x_0| > R$. En los **extremos** $x_0 \pm R$ puede pasar cualquier cosa: se estudian aparte.

**El método, siempre en cuatro pasos.**

1. **D'Alembert con la $x$ adentro**: $L(x) = \lim\left|\frac{a_{n+1}}{a_n}\right|$, con $a_n$ = el término **completo**, $x$ incluida. Las potencias se simplifican y queda algo como $\frac{|x - x_0|}{k}$ o $\frac{x^2}{k}$.
2. **$L(x) < 1$** y despejar hasta $|x - x_0| < R$. Con $(3x - 2)^n$: $|3x - 2| < 3 \iff \left|x - \frac{2}{3}\right| < 1$ (centro $\frac{2}{3}$, radio 1). Con $x^{2n}$: $x^2 < k \iff |x| < \sqrt{k}$.
3. **Extremos**: reemplazar cada uno en la serie y estudiar la serie numérica (Tema 7). Casi siempre sale una de estas:

| En el extremo queda | Qué hacer |
|---|---|
| $\sum\frac{(-1)^n}{\text{algo que crece}}$ | Leibniz: converge (absoluta o condicional según la de valores absolutos) |
| $\sum\frac{1}{n^p}$ o parecida | $p$-serie o comparación en el límite: converge si $p > 1$ |
| un término que no tiende a 0 | diverge (condición necesaria) |

4. **Escribir el intervalo** con corchete donde converge y paréntesis donde diverge.

**Los dos extremos dan series distintas** cuando la potencia es impar: en uno $(x - x_0)^n = R^n$ y en el otro $(-R)^n = (-1)^n R^n$, que agrega un signo alternado. Con $x^{2n}$ los dos dan lo mismo.

**Serie de Mac Laurin desde la geométrica.** $\frac{1}{1 - u} = \sum_{n=0}^{\infty} u^n$ si $|u| < 1$. Reemplazando $u$ por otra cosa se obtienen desarrollos sin derivar: $\frac{1}{1 + x^2} = \sum(-1)^n x^{2n}$ ($|x| < 1$), $\frac{1}{2 - 3x} = \frac{1}{2}\cdot\frac{1}{1 - \frac{3x}{2}}$. La función es igual a su serie **solo dentro** del intervalo de convergencia.

**Con un parámetro.** Si piden $k$ para que el radio sea un número, el radio sale en función de $k$ en el paso 2 y se iguala.

### R · Ej. 4 y E3 · Ej. 4 — Intervalo de convergencia con (3x − 2) a la n
<!-- temas: POT -->

> **R:** Determinar el intervalo de convergencia de $\displaystyle\sum_{n=0}^{\infty}\frac{(3x-2)^n}{(2n+1)\cdot 3^n}$.
>
> **E3:** lo mismo con $(n+1)$ en vez de $(2n+1)$.

**Paso 1: D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{|3x-2|^{n+1}}{(2n+3)\,3^{n+1}}\cdot\frac{(2n+1)\,3^n}{|3x-2|^n} = \frac{|3x-2|}{3}\cdot\frac{2n+1}{2n+3} \;\to\; {\color{RoyalBlue}\frac{|3x-2|}{3}}
$$

**Paso 2: $L < 1$.** $|3x - 2| < 3 \Rightarrow -1 < 3x < 5 \Rightarrow {\color{RoyalBlue}-\frac{1}{3} < x < \frac{5}{3}}$ (centro $\frac{2}{3}$, radio 1).

**Paso 3: extremos.**

- $x = \frac{5}{3}$: $3x - 2 = 3$, queda $\sum\frac{1}{2n+1}$. Comparación en el límite con $\frac{1}{n}$: $\lim\frac{n}{2n+1} = \frac{1}{2}$. La armónica diverge: **diverge**.
- $x = -\frac{1}{3}$: $3x - 2 = -3$, queda $\sum\frac{(-1)^n}{2n+1}$. Leibniz ($\frac{1}{2n+1}$ positiva, decreciente, $\to 0$): **converge** (condicionalmente).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{I = \left[-\tfrac{1}{3};\,\tfrac{5}{3}\right)}}$ para los dos. El E3 coincide con la cátedra.

![](figuras/fig_pot_r.png)

**E3.** Con $(n+1)$: el cociente es $\frac{|3x-2|}{3}\cdot\frac{n+1}{n+2}$, mismo límite; los extremos dan $\sum\frac{1}{n+1}$ (armónica, diverge) y $\sum\frac{(-1)^n}{n+1}$ (Leibniz, converge). Mismo intervalo.

> [!CAUTION]
> **Ojo:** el radio en $x$ es $\frac{3}{3} = 1$, no 3: hay que despejar $x$. Y los dos extremos dan series distintas: no alcanza con probar uno.

### M · Ej. 7 — k para que el radio sea 2; intervalo
<!-- temas: POT -->

> Hallar $k > 0$ tal que $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n\,x^{2n}}{n\,k^n}$ tenga radio de convergencia $R = 2$. Para ese $k$, hallar el intervalo de convergencia.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{x^{2n+2}}{(n+1)\,k^{n+1}}\cdot\frac{n\,k^n}{x^{2n}} = \frac{x^2}{k}\cdot\frac{n}{n+1} \;\to\; {\color{RoyalBlue}\frac{x^2}{k}}
$$

$\frac{x^2}{k} < 1 \iff |x| < \sqrt{k}$: ${\color{RoyalBlue}R = \sqrt{k} = 2 \Rightarrow k = 4}$.

**Extremos** $x = \pm 2$: $x^{2n} = 4^n$ en los dos, queda $\sum\frac{(-1)^n}{n}$, armónica alternada: converge por Leibniz (condicionalmente).

> [!TIP]
> **Respuesta:** $k = 4$; ${\color{ForestGreen}\boxed{I = [-2;\,2]}}$.

![](figuras/fig_pot_m.png)

> [!CAUTION]
> **Ojo:** con solo potencias pares, la fórmula $R = \lim\left|\frac{c_n}{c_{n+1}}\right|$ no sirve: usar el cociente con la $x$ adentro.

### E1 · Ej. 2 — Radio e intervalo con potencias pares de x y (−4) a la n + 1
<!-- temas: POT -->

> Determinar el radio y el intervalo de convergencia de $\displaystyle\sum_{n=0}^{\infty}\frac{(-4)^{n+1}\,x^{2n}}{2n+3}$.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{4^{n+2}\,x^{2n+2}}{2n+5}\cdot\frac{2n+3}{4^{n+1}\,x^{2n}} = 4x^2\cdot\frac{2n+3}{2n+5} \;\to\; 4x^2
$$

$4x^2 < 1 \iff |x| < \frac{1}{2}$: ${\color{RoyalBlue}R = \frac{1}{2}}$.

**Extremos** $x = \pm\frac{1}{2}$: $x^{2n} = \frac{1}{4^n}$ y $(-4)^{n+1} = (-1)^{n+1}4^{n+1}$, queda $\sum\frac{4\,(-1)^{n+1}}{2n+3}$. Leibniz: converge (condicionalmente).

> [!TIP]
> **Respuesta:** $R = \frac{1}{2}$; ${\color{ForestGreen}\boxed{I = \left[-\tfrac{1}{2};\,\tfrac{1}{2}\right]}}$. Coincide con la cátedra.

![](figuras/fig_pot_e1.png)

> [!CAUTION]
> **Ojo:** el $(-4)^{n+1}$ no es solo un signo: su módulo $4^{n+1}$ entra en el radio.

### E2 · Ej. 4 — k para que el radio sea 2, centro 4
<!-- temas: POT -->

> a) Hallar $k > 0$ para que $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n\,2^n}{k^{2n}\,(n+1)^2}\,(x-4)^n$ tenga radio 2. b) Para ese $k$, indicar el intervalo de convergencia.

**a)**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{2}{k^2}\cdot\frac{(n+1)^2}{(n+2)^2}\,|x - 4| \;\to\; \frac{2\,|x-4|}{k^2} < 1 \iff |x - 4| < \frac{k^2}{2}
$$

$R = \frac{k^2}{2} = 2 \Rightarrow k^2 = 4 \Rightarrow {\color{RoyalBlue}k = 2}$.

**b)** Converge en $(2;\,6)$. Con $k = 2$, $\frac{2^n}{4^n} = \frac{1}{2^n}$:

- $x = 6$: $(x-4)^n = 2^n$, queda $\sum\frac{(-1)^n}{(n+1)^2}$: converge absolutamente ($p = 2$).
- $x = 2$: $(-2)^n = (-1)^n 2^n$, queda $\sum\frac{1}{(n+1)^2}$: converge.

> [!TIP]
> **Respuesta:** a) $k = 2$; b) ${\color{ForestGreen}\boxed{I = [2;\,6]}}$. Coincide con la cátedra.

![](figuras/fig_pot_e2.png)

> [!CAUTION]
> **Ojo:** $k^{2n} = (k^2)^n$: en el cociente queda $k^2$, no $k$.

### E4 · Ej. 2 — Intervalo de convergencia con (√n + 1)/(2n³ + 3), centro 1
<!-- temas: POT -->

> Determinar el intervalo de convergencia de $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n(\sqrt{n}+1)(x-1)^n}{2n^3+3}$.

**D'Alembert.** Los factores con $n$ tienden a 1:

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{\sqrt{n+1}+1}{\sqrt{n}+1}\cdot\frac{2n^3+3}{2(n+1)^3+3}\cdot|x-1| \;\to\; |x - 1|
$$

$R = 1$: converge en $(0;\,2)$.

**Extremos.** En $x = 2$ queda $\sum\frac{(-1)^n(\sqrt{n}+1)}{2n^3+3}$; en $x = 0$, $(-1)^n(-1)^n = 1$ y queda $\sum\frac{\sqrt{n}+1}{2n^3+3}$. En los dos, la serie de valores absolutos se compara con $\frac{1}{n^{5/2}}$ (grado de abajo 3, de arriba $\frac{1}{2}$):

$$
\lim\frac{(\sqrt{n}+1)/(2n^3+3)}{1/n^{5/2}} = \lim\frac{n^3 + n^{5/2}}{2n^3 + 3} = \frac{1}{2}
$$

$p = \frac{5}{2} > 1$: convergen (absolutamente).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{I = [0;\,2]}}$. Coincide con la cátedra.

![](figuras/fig_pot_e4.png)

> [!CAUTION]
> **Ojo:** el $p$ de la comparación es grado de abajo menos grado de arriba: $3 - \frac{1}{2} = \frac{5}{2}$.

### E5 · Ej. 3 — Un límite con integrales da el centro a; intervalo de convergencia
<!-- temas: TFC POT -->

> Si $a = \displaystyle\lim_{x\to\pi/2}\frac{\int_0^{\cos x} t\,dt}{\int_{\pi/2}^x \mathrm{sen}\,t\,dt}$, hallar el intervalo de convergencia de $\displaystyle\sum_{n=1}^{\infty}\frac{2^n(n-1)}{n^3+n}\,(x-a)^n$.

**El límite.** Las dos integrales se calculan: $\int_0^{\cos x} t\,dt = \frac{\cos^2 x}{2}$ e $\int_{\pi/2}^x \mathrm{sen}\,t\,dt = -\cos x + \cos\frac{\pi}{2} = -\cos x$. Es $\frac{0}{0}$, pero se simplifica:

$$
a = \lim_{x\to\pi/2}\frac{\cos^2 x / 2}{-\cos x} = \lim_{x\to\pi/2}\left(-\frac{\cos x}{2}\right) = {\color{RoyalBlue}0}
$$

(Con L'Hôpital y el TFC: $\frac{\cos x\cdot(-\mathrm{sen}\,x)}{\mathrm{sen}\,x} = -\cos x \to 0$.)

**D'Alembert** (el término $n = 1$ vale 0 y no cambia nada):

$$
\left|\frac{a_{n+1}}{a_n}\right| = 2|x|\cdot\frac{n}{n-1}\cdot\frac{n^3+n}{(n+1)^3+(n+1)} \;\to\; 2|x| < 1 \iff |x| < \frac{1}{2}
$$

**Extremos.** En $x = \frac{1}{2}$ queda $\sum\frac{n-1}{n^3+n}$; en $x = -\frac{1}{2}$, $\sum\frac{(-1)^n(n-1)}{n^3+n}$. Comparación en el límite con $\frac{1}{n^2}$: $\lim\frac{n^3 - n^2}{n^3 + n} = 1$, y $\sum\frac{1}{n^2}$ converge: las dos convergen (absolutamente).

> [!TIP]
> **Respuesta:** $a = 0$; ${\color{ForestGreen}\boxed{I = \left[-\tfrac{1}{2};\,\tfrac{1}{2}\right]}}$.
>
> **Discrepancia:** la cátedra da $\left[-\frac{1}{2};\,\frac{1}{2}\right)$. En $x = \frac{1}{2}$ la serie es $\sum\frac{n-1}{n^3+n}$, que se comporta como $\sum\frac{1}{n^2}$ y converge: el extremo derecho entra.

![](figuras/fig_pot_e5.png)

> [!CAUTION]
> **Ojo:** $\int_{\pi/2}^x \mathrm{sen}\,t\,dt = -\cos x$, con signo menos; el límite vale 0 igual, pero el signo importa si el ejercicio cambia.

### E6 · Ej. 5 — Intervalo de convergencia con potencias pares de x y 9 a la n
<!-- temas: POT -->

> Determinar el intervalo de convergencia de $\displaystyle\sum_{n=1}^{\infty}\frac{\sqrt{n}+1}{9^n\,(n+1)}\,x^{2n}$.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{x^2}{9}\cdot\frac{\sqrt{n+1}+1}{\sqrt{n}+1}\cdot\frac{n+1}{n+2} \;\to\; \frac{x^2}{9} < 1 \iff |x| < 3
$$

**Extremos** $x = \pm 3$: $x^{2n} = 9^n$ en los dos, queda $\sum\frac{\sqrt{n}+1}{n+1}$. Comparación con $\frac{1}{\sqrt{n}}$: $\lim\frac{n + \sqrt{n}}{n+1} = 1$, y $p = \frac{1}{2} \le 1$: **diverge**.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{I = (-3;\,3)}}$. Coincide con la cátedra.

![](figuras/fig_pot_e6.png)

> [!CAUTION]
> **Ojo:** el radio es $\sqrt{9} = 3$, no 9: la potencia es $x^{2n}$.

### H · Ej. 4 — Radio e intervalo con 5 a la n y raíz cúbica de n + 1, centro 2
<!-- temas: POT -->

> Hallar radio e intervalo de convergencia de $\displaystyle\sum_{n=0}^{\infty}\frac{(x-2)^n}{5^n\sqrt[3]{n+1}}$.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{|x-2|}{5}\cdot\sqrt[3]{\frac{n+1}{n+2}} \;\to\; \frac{|x-2|}{5} < 1 \iff |x - 2| < 5
$$

${\color{RoyalBlue}R = 5}$: converge en $(-3;\,7)$.

**Extremos.**

- $x = 7$: $\sum\frac{1}{\sqrt[3]{n+1}}$, como $\frac{1}{n^{1/3}}$ con $p = \frac{1}{3} \le 1$: **diverge**.
- $x = -3$: $(x - 2)^n = (-5)^n$, queda $\sum\frac{(-1)^n}{\sqrt[3]{n+1}}$: Leibniz, **converge** (condicionalmente).

> [!TIP]
> **Respuesta:** $R = 5$; ${\color{ForestGreen}\boxed{I = [-3;\,7)}}$.

![](figuras/fig_pot_h.png)

> [!CAUTION]
> **Ojo:** el centro es 2, no 0: el intervalo va de $2 - 5$ a $2 + 5$.

### P · Ej. 4 — Desarrollo de Mac Laurin de 1/(2 − 3x) e intervalo
<!-- temas: POT -->

> Hallar el desarrollo de Mac Laurin de $f(x) = \dfrac{1}{2 - 3x}$ e indicar su intervalo de convergencia.

**Llevarla a la geométrica.** Se saca el 2 de factor común:

$$
\frac{1}{2 - 3x} = \frac{1}{2}\cdot\frac{1}{1 - \frac{3x}{2}} = \frac{1}{2}\sum_{n=0}^{\infty}\left(\frac{3x}{2}\right)^n = {\color{RoyalBlue}\sum_{n=0}^{\infty}\frac{3^n}{2^{n+1}}\,x^n}
$$

válido si $\left|\frac{3x}{2}\right| < 1 \iff |x| < \frac{2}{3}$.

**Extremos.** En $x = \pm\frac{2}{3}$ el término general es $\frac{1}{2}$ o $\frac{(-1)^n}{2}$: no tiende a 0, **diverge**.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\frac{1}{2-3x} = \sum_{n=0}^{\infty}\frac{3^n}{2^{n+1}}\,x^n = \frac{1}{2} + \frac{3}{4}x + \frac{9}{8}x^2 + \dots}}$, con intervalo $\left(-\frac{2}{3};\,\frac{2}{3}\right)$.

![](figuras/fig_pot_p.png)

**Otra forma.** Derivando: $f^{(n)}(x) = \frac{n!\,3^n}{(2-3x)^{n+1}}$, $\frac{f^{(n)}(0)}{n!} = \frac{3^n}{2^{n+1}}$. Sale lo mismo con más cuentas.

> [!CAUTION]
> **Ojo:** la geométrica necesita la forma $\frac{1}{1 - u}$: primero hay que hacer aparecer el 1.

### V1 · Ej. 3 — Convergencia absoluta con (−2/7) a la n, centro −1, y extremos
<!-- temas: POT -->

> Determinar el intervalo de convergencia absoluta de $\displaystyle\sum_{n=0}^{\infty}\frac{(-2)^n}{7^n\sqrt{n+1}}\,(x+1)^n$ y estudiar la convergencia en los extremos.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{2}{7}\,|x+1|\cdot\sqrt{\frac{n+1}{n+2}} \;\to\; \frac{2}{7}|x+1| < 1 \iff |x + 1| < \frac{7}{2}
$$

Convergencia absoluta en ${\color{RoyalBlue}\left(-\frac{9}{2};\,\frac{5}{2}\right)}$.

**Extremos.**

- $x = \frac{5}{2}$: $x + 1 = \frac{7}{2}$, $(-2)^n\left(\frac{7}{2}\right)^n = (-7)^n$: queda $\sum\frac{(-1)^n}{\sqrt{n+1}}$, Leibniz: **converge condicionalmente**.
- $x = -\frac{9}{2}$: $x + 1 = -\frac{7}{2}$, $(-2)^n\left(-\frac{7}{2}\right)^n = 7^n$: queda $\sum\frac{1}{\sqrt{n+1}}$, $p = \frac{1}{2}$: **diverge**.

> [!TIP]
> **Respuesta:** absoluta en $\left(-\frac{9}{2};\,\frac{5}{2}\right)$; intervalo de convergencia ${\color{ForestGreen}\boxed{\left(-\tfrac{9}{2};\,\tfrac{5}{2}\right]}}$. Coincide con la resolución de van Os.

![](figuras/fig_pot_v1.png)

> [!CAUTION]
> **Ojo:** el $(-2)^n$ del coeficiente se combina con el signo de $(x + 1)$: en el extremo **positivo** queda la alternada.

### V1 · Ej. 5 — Mac Laurin de 1/(4 + (2x)²) desde la geométrica; ¿converge en x = 2?
<!-- temas: POT -->

> Se sabe que $\frac{1}{1-x} = \sum_{n=0}^{\infty}x^n$ si $x \in (-1;\,1)$. Hallar el desarrollo de Mac Laurin de $g(x) = \frac{1}{4 + (2x)^2}$ a partir de esa serie. Luego, analizar si es correcto afirmar que para $x = 2$ la serie hallada converge a $g(2)$.

$$
g(x) = \frac{1}{4 + 4x^2} = \frac{1}{4}\cdot\frac{1}{1 - (-x^2)} = \frac{1}{4}\sum_{n=0}^{\infty}(-x^2)^n = {\color{RoyalBlue}\sum_{n=0}^{\infty}\frac{(-1)^n\,x^{2n}}{4}}
$$

válido si $|-x^2| < 1 \iff |x| < 1$. En $x = \pm 1$ el término $\frac{(-1)^n}{4}$ no tiende a 0: diverge. Intervalo $(-1;\,1)$.

**En $x = 2$** el término general es $\frac{(-1)^n 4^n}{4}$, que no tiende a 0: la serie diverge, aunque $g(2) = \frac{1}{20}$ exista.

> [!TIP]
> **Respuesta:** $g(x) = \sum\frac{(-1)^n x^{2n}}{4}$ en $(-1;\,1)$; la afirmación es ${\color{ForestGreen}\boxed{\text{incorrecta}}}$: $2 \notin (-1;\,1)$. Coincide con la resolución de van Os.

![](figuras/fig_pot_v1b.png)

> [!CAUTION]
> **Ojo:** que la función esté definida en un punto no significa que su serie converja ahí. Fuera del intervalo, la serie no representa a la función.

### V3 · Ej. 3 — Intervalo de convergencia con (2/3) a la n, centro 1
<!-- temas: POT -->

> a) Encontrar el intervalo de convergencia de $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}\,2^n}{n\cdot 3^n}\,(x-1)^n$. b) Analizar la convergencia en los extremos.

**D'Alembert.**

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{2}{3}\,|x - 1|\cdot\frac{n}{n+1} \;\to\; \frac{2}{3}|x-1| < 1 \iff |x - 1| < \frac{3}{2}
$$

Converge en ${\color{RoyalBlue}\left(-\frac{1}{2};\,\frac{5}{2}\right)}$.

**Extremos.**

- $x = \frac{5}{2}$: $\frac{2^n}{3^n}\left(\frac{3}{2}\right)^n = 1$, queda $\sum\frac{(-1)^{n-1}}{n}$: armónica alternada, **converge** (condicionalmente).
- $x = -\frac{1}{2}$: $(x - 1)^n = \left(-\frac{3}{2}\right)^n$, queda $\sum\frac{(-1)^{n-1}(-1)^n}{n} = -\sum\frac{1}{n}$: **diverge**.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{I = \left(-\tfrac{1}{2};\,\tfrac{5}{2}\right]}}$. Coincide con la resolución de van Os.

![](figuras/fig_pot_v3.png)

> [!CAUTION]
> **Ojo:** $(-1)^{n-1}\cdot(-1)^n = (-1)^{2n-1} = -1$: el signo queda fijo y la serie es una armónica (negativa), que diverge.
<!-- salto-pagina -->

## Apéndice A — Hoja de fórmulas

**Taylor.** $P_n(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k$; $f^{(k)}(a) = k!\cdot\text{coeficiente}$. Resto: $R_n = \frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$, $c$ entre $a$ y $x$; se acota $\lvert f^{(n+1)}\rvert$ por su máximo. Mac Laurin: $e^x = \sum\frac{x^n}{n!}$; $\mathrm{sen}\,x = x - \frac{x^3}{3!} + \dots$; $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$; $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots$; $\frac{1}{1-x} = \sum x^n$.

**Primitivas.** $\int x^n = \frac{x^{n+1}}{n+1}$; $\int\frac{dx}{x} = \ln\lvert x\rvert$; $\int e^{kx} = \frac{e^{kx}}{k}$; $\int\frac{dx}{x^2+a^2} = \frac{1}{a}\,\mathrm{arctg}\frac{x}{a}$; $\int\frac{dx}{\sqrt{1-x^2}} = \mathrm{arcsen}\,x$; $\int\ln x = x\ln x - x$; $\int x\,e^x = e^x(x-1)$. Sustitución $t = u(x)$, $dt = u'\,dx$; con $\sqrt{x}$: $x = t^2$, $dx = 2t\,dt$. Partes: $\int u\,dv = uv - \int v\,du$ ($u$: log, arco, polinomio, trig., exp.).

**Ecuaciones diferenciales.** $y'' = g$: integrar dos veces, $C_1$ con $y'(x_0)$. Separables: $\frac{dy}{q(y)} = p(x)\,dx$; $\ln\lvert y\rvert = h + C \Rightarrow y = K e^{h}$, $K \in \mathbb{R}$. Lineal $y' + p\,y = q$: $\mu = e^{\int p}$, $(\mu y)' = \mu q$.

**Integral definida y área.** Barrow: $\int_a^b f = F(b) - F(a)$. Área $= \int(\text{techo} - \text{piso})$, separando donde se cruzan. Continua $\Rightarrow$ integrable; acotada con finitas discontinuidades $\Rightarrow$ integrable. Valor medio: $\int_a^b f = f(c)(b-a)$. Tangente $y = f(a) + f'(a)(x-a)$; normal: pendiente $-\frac{1}{f'(a)}$.

**TFC.** $\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt = f(v)\,v' - f(u)\,u'$; $\int_a^a = 0$. L'Hôpital: $\frac{0}{0} \Rightarrow \lim\frac{N}{D} = \lim\frac{N'}{D'}$.

**Impropias.** $\int_a^{\infty} = \lim_{b\to\infty}\int_a^b$; integrando no acotado en $a$: $\lim_{\varepsilon\to a^+}\int_\varepsilon^b$. $\int_1^{\infty}\frac{dx}{x^p}$ converge si $p > 1$; $\int_0^1\frac{dx}{x^p}$ converge si $p < 1$. $x\,e^{-x} \to 0$ ($x \to \infty$); $x\ln x \to 0$ ($x \to 0^+$).

**Series.** Converge si $S_n \to S$. $a_n \not\to 0 \Rightarrow$ diverge. Geométrica: $\frac{\text{primer término}}{1-r}$ si $\lvert r\rvert < 1$. $\sum\frac{1}{n^p}$ converge si $p > 1$. Comparación en el límite: $\lim\frac{a_n}{b_n} = L \in (0;\,\infty)$. D'Alembert y Cauchy: $L < 1$ converge, $L > 1$ diverge. Leibniz: $b_n \downarrow 0 \Rightarrow \sum(-1)^n b_n$ converge; absoluta si $\sum b_n$ converge, si no condicional. $\frac{2^n}{n!} \to 0$, $\sqrt[n]{n} \to 1$.

**Series de potencias.** D'Alembert con la $x$: $L(x) < 1 \Rightarrow \lvert x - x_0\rvert < R$; extremos aparte; con $x^{2n}$, $x^2 < k$. $\frac{1}{1-u} = \sum u^n$ si $\lvert u\rvert < 1$.

<!-- salto-pagina -->

## Apéndice B — Frecuencia de temas

En cuántas de las 15 hojas (R, M, E1–E7, H, P, I y V1–V3) aparece cada tema, leído de las marcas de cada ejercicio de este documento. Un ejercicio puede tener dos temas (un Taylor de una función con integral cuenta para el 1 y el 5).

![](figuras/fig_frecuencia_temas.png)

Lo que cae siempre: un **área**, una **serie de potencias**, un **Taylor o una función con integral** y una **primitiva o ecuación diferencial**, más el V o F de **series e impropias**.

<!-- salto-pagina -->

## Apéndice C — Resultados por examen

Para autocorregirse. «V» y «F»: verdadero y falso. En las filas M, H y P el número antes de los dos puntos es el del ejercicio, porque no siguen el formato de cinco con V o F primero.

**Formato actual.**

| Examen | Ej. 1 | Ej. 2 | Ej. 3 | Ej. 4 | Ej. 5 |
|---|---|---|---|---|---|
| R | a) V (diverge); b) F ($\frac{4}{175}$) | $5 - 8(x-2) - 38(x-2)^2$ | $2\ln 2 - 1$ | $\left[-\frac{1}{3};\frac{5}{3}\right)$ | $y = \frac{4}{1 - 4\ln(x^2+1)}$ |
| M | 1: F ($-4736$); 2: $3 + \frac{13}{3}(x-1) + \frac{7}{2}(x-1)^2$ | 3: $(\pm 2;\,8)$ | 4: $\frac{1}{2} + \frac{5}{2}e^{-2x}$ | 5: $k = -2$; 6: V | 7: $k = 4$, $[-2;2]$ |
| E1 | a) V; b) F (128) | $R = \frac{1}{2}$, $\left[-\frac{1}{2};\frac{1}{2}\right]$ | $3 + \frac{13}{3}(x-1) + \frac{7}{2}(x-1)^2$ | $2\sqrt{x} - 4\,\mathrm{arctg}\frac{\sqrt{x}}{2} + 2$ | $k = -2$ |
| E2 | a) F; b) F (diverge) | $y = -34(x-2) - 11$ | $10 - \frac{9}{4}\ln 9$ | $k = 2$, $[2;6]$ | $\frac{1}{2}x\ln(1+x^2) + \mathrm{arctg}\,x + \frac{x}{2} + \frac{5}{2}$ |
| E3 | a) F; b) V | $a = 6$, $b = \frac{17}{4}$ | $\frac{e^2}{2} - e + \frac{3}{2}$ | $\left[-\frac{1}{3};\frac{5}{3}\right)$ | $-e^{2x}\cos e^x + 2e^x\mathrm{sen}\,e^x + 2\cos e^x + C$ |
| E4 | a) F (diverge); b) F ($\frac{9}{2}$) | $[0;2]$ | $\frac{37}{12}$ | $y = \frac{1}{2}(x-1)$ | $xe^x - e^x + \frac{2}{3}x - \frac{7}{9}\ln\lvert 3x+2\rvert + \frac{7}{9}\ln 2$ |
| E5 | a) F; b) F (diverge) | $\ln 2 - \frac{1}{2}$ | $a = 0$, $\left[-\frac{1}{2};\frac{1}{2}\right]$ (clave: abierto) | $3 + \frac{11}{2}(x-1) + \frac{11}{2}(x-1)^2$ | $\frac{1}{2}x\ln^2 x - x\ln x + x - 1$ |
| E6 | a) V; b) F ($2\sqrt{5}$) | $\frac{1}{3}xe^{3x} - \frac{1}{9}e^{3x} - \frac{1}{6}\ln^3(3x) + 1$ | $\frac{1}{5}\ln 6$ | crece en $x < 0$; conc. $>0$ si $\lvert x\rvert > \sqrt[4]{2/3}$ | $(-3;3)$ |
| E7 | a) F; b) V | $\frac{3}{5}\sqrt{x^2+9}$ | $\frac{3}{2}\ln 3 + \frac{1}{2}$ | $r = e$; converge a 0 | $16(x-1) + 52(x-1)^2$ |

<!-- salto-pagina -->

**Las demás hojas.**

| Examen | Ej. 1 | Ej. 2 | Ej. 3 | Ej. 4 | Ej. 5 |
|---|---|---|---|---|---|
| H | 1: $\frac{1}{2}\ln(x^4+a^2)$ | 2: $\ln 1{,}1 \approx 0{,}095\,308$, error $< 2\cdot 10^{-6}$ | 3: 2 | 4: $R = 5$, $[-3;7)$ | 5: a) V; b) F |
| P | 1: $P_3$; error $< \frac{1}{24}$ | 2: $\frac{e^4}{2} + \frac{3}{2}$ | 3: 0 | 4: $\sum\frac{3^n}{2^{n+1}}x^n$, $\left(-\frac{2}{3};\frac{2}{3}\right)$ | 5: a) V; b) V; c) F (1); d) F |
| I | a) V; b) F (tiende a 0) | error $< 3{,}1\cdot 10^{-5}$ | $2\pi$ | condicional | $y = \frac{1}{2}x^3 - \frac{1}{2}x^2 + \frac{3}{2}x - \frac{5}{2}$ |
| V1 | a) V; b) V ($-\frac{2}{5}$) | $-u\cos u + \mathrm{sen}\,u + C$, $u = \ln(2x)$ | $\left(-\frac{9}{2};\frac{5}{2}\right]$ | $\frac{256}{3}$ | $\sum\frac{(-1)^n x^{2n}}{4}$; F en $x = 2$ |
| V2 | a) F ($\frac{32}{3}$); b) F ($-1$) | $S = \frac{1}{2}$ | a) $\frac{\pi}{4}$; b) $\frac{\sqrt{3}\pi}{6}$ | $\frac{2}{3}$ | $1 - 2x + \frac{4}{3}x^3$; $f(\frac{1}{4}) \approx 0{,}52$ |
| V3 | a) F; b) F ($\frac{\pi}{2}$) | $\sqrt[3]{e} \approx 1{,}395$, error $< 0{,}001$ | $\left(-\frac{1}{2};\frac{5}{2}\right]$ | (tachado) | $\ln\frac{\sqrt{4 - \cos x}}{2}$ (enunciado inconsistente) |

<!-- solo-md -->

---

## Fuentes

- `../fuentes/examen_consignas_20261129.jpg`: consignas del parcial rendido el 29/11/2026; su resolución completa está en `../examen/Resolucion_2do_Parcial.md`.
- `../fuentes/ej1_…jpeg` a `ej7_…jpeg`: apunte de la clase de repaso con el modelo M; resuelto también en `../modelo/Modelo_2do_Parcial.md`.
- `../fuentes/modelo_ejemplo_1.pdf` … `modelo_ejemplo_7.pdf`: «Segundo Parcial – Ejemplo N», modelos del campus con respuestas.
- `../fuentes/repaso_2do_parcial_20261107.pdf` (H), `../fuentes/practica_2do_parcial_2026.pdf` (P) y `../fuentes/modelo_impreso_20261128.jpeg` (I).
- `../fuentes/2016-11-08_o1021_parcial_resolucion_van_os.pdf`, `2017-11-16_k1024_…` y `2017-11-18_k1026_…`: V1, V2 y V3, con la resolución de B. van Os.
- `../../material_catedra/cronograma_2026.pdf`: unidades del 2do parcial (Taylor a series de potencias).

<!-- /solo-md -->
