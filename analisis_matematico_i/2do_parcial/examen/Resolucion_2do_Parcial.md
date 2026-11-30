# 2do parcial de Análisis Matemático I — resolución

Los cinco ejercicios del parcial rendido el 29/11/2026, resueltos con los procedimientos de la cursada y justificados como se piden en el examen.

| Ej. | Tema | Qué se pide | Respuesta |
|---|---|---|---|
| 1a | Integral impropia | V o F: $\int_1^e \frac{dx}{x\ln^3 x}$ diverge | Verdadero |
| 1b | Serie geométrica | V o F: $\sum_{n=2}^\infty \frac{(-2)^n}{5^{n+1}} = \frac{1}{7}$ | Falso (suma $\frac{4}{175}$) |
| 2 | Taylor + TFC | $P_2$ de $F$ en $x = 2$ | $5 - 8(x-2) - 38(x-2)^2$ |
| 3 | Área entre curvas | Área entre $f$, su tangente en $x = 0$ y $x = 1$ | $2\ln 2 - 1 \approx 0{,}386$ |
| 4 | Series de potencias | Intervalo de convergencia | $\left[-\frac{1}{3};\,\frac{5}{3}\right)$ |
| 5 | Ecuación diferencial | Solución particular con $y(0) = 4$ | $y = \dfrac{4}{1 - 4\ln(x^2+1)}$ |

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.

<!-- salto-pagina -->

## Ejercicio 1 — Verdadero o falso (justificar)

### a) $\displaystyle\int_1^e \frac{1}{x\,\ln^3 x}\,dx$ es divergente

**Paso 1: es impropia.** En $x = 1$, $\ln 1 = 0$: el denominador se anula y el integrando no está acotado. Se reemplaza el extremo problemático por $a$ y se toma límite:

$$
\int_1^e \frac{dx}{x\,\ln^3 x} = \lim_{a \to 1^+} \int_a^e \frac{dx}{x\,\ln^3 x}
$$

**Paso 2: primitiva por sustitución.** $u = \ln x$, $du = \frac{1}{x}\,dx$: el $\frac{1}{x}$ del integrando es justo el $du$.

$$
\int \frac{dx}{x\,\ln^3 x} = \int u^{-3}\,du = \frac{u^{-2}}{-2} + C = {\color{RoyalBlue} -\frac{1}{2\ln^2 x}} + C
$$

**Paso 3: Barrow y límite.** Con $\ln e = 1$:

$$
\lim_{a \to 1^+} \left[-\frac{1}{2\ln^2 x}\right]_a^e
= \lim_{a \to 1^+} \left(-\frac{1}{2} + \frac{1}{2\ln^2 a}\right) = -\frac{1}{2} + \frac{1}{0^+} = {\color{ForestGreen}\boxed{+\infty}}
$$

> [!TIP]
> **Respuesta:** **Verdadero**: el límite es infinito, la integral diverge. (Con la sustitución queda $\int_0^1 \frac{du}{u^3}$, una $\int_0^1 \frac{du}{u^p}$ con $p = 3 \ge 1$: diverge.)

> [!CAUTION]
> **Ojo:** el «error» de la calculadora es la señal de que la integral es impropia (divide por cero en $x = 1$), pero no prueba que diverja: hay que plantear el límite. Una impropia puede tener integrando no acotado y converger igual (por ejemplo $\int_0^1 \frac{dx}{\sqrt{x}} = 2$).

<!-- salto-pagina -->

### b) $\displaystyle\sum_{n=2}^\infty \frac{(-2)^n}{5^{n+1}} = \frac{1}{7}$

**Paso 1: llevarla a forma geométrica.** Separo $5^{n+1} = 5 \cdot 5^n$:

$$
\frac{(-2)^n}{5^{n+1}} = \frac{1}{5} \cdot \frac{(-2)^n}{5^n} = \frac{1}{5}\left(-\frac{2}{5}\right)^n
$$

Es geométrica de razón ${\color{RoyalBlue} r = -\frac{2}{5}}$; como $|r| = \frac{2}{5} < 1$, **converge**.

**Paso 2: suma.** Para una geométrica, $\text{suma} = \dfrac{\text{primer término}}{1 - r}$. La serie empieza en $n = 2$:

$$
\text{primer término} = \frac{1}{5}\left(-\frac{2}{5}\right)^2 = \frac{1}{5}\cdot\frac{4}{25} = {\color{RoyalBlue}\frac{4}{125}}
\qquad 1 - r = 1 + \frac{2}{5} = \frac{7}{5}
$$

$$
\sum_{n=2}^\infty \frac{(-2)^n}{5^{n+1}} = \frac{4/125}{7/5} = \frac{4}{125}\cdot\frac{5}{7} = {\color{ForestGreen}\boxed{\frac{4}{175}}}
$$

> [!TIP]
> **Respuesta:** **Falso**: la serie converge pero suma $\frac{4}{175} \neq \frac{1}{7}$.

> [!CAUTION]
> **Ojo:** el $\frac{1}{7}$ del enunciado es la suma **desde $n = 0$**: $\frac{1/5}{7/5} = \frac{1}{7}$. La trampa es usar $\frac{a}{1-r}$ con el término de $n = 0$ cuando la serie arranca en $n = 2$. Sumar 1000 términos con la calculadora da el valor correcto, pero no justifica: hay que mostrar la razón, $|r| < 1$ y la fórmula.

<!-- salto-pagina -->

## Ejercicio 2 — Taylor de una función definida con una integral

> Hallar el polinomio de Taylor de segundo grado en potencias de $(x - 2)$ de
> $$F(x) = 5 + x\int_1^{x^2-3} f(t)\,dt$$
> siendo $y = -2x + 1$ la ecuación de la recta tangente a la gráfica de $f$ en $x = 1$.

(En la hoja de consignas la recta figura como «$y = -2 + 1$»; se toma $y = -2x + 1$.)

**Paso 1: qué hace falta.** $P_2(x) = F(2) + F'(2)(x-2) + \dfrac{F''(2)}{2}(x-2)^2$. El punto $x = 2$ está elegido para que el límite superior valga $2^2 - 3 = 1$, el punto donde se conoce $f$.

**Paso 2: datos de $f$.** De la recta tangente en $x = 1$: pendiente ${\color{RoyalBlue} f'(1) = -2}$; ordenada ${\color{RoyalBlue} f(1) = -2\cdot 1 + 1 = -1}$.

**Paso 3: nombrar la integral.** $G(x) = \int_1^{x^2-3} f(t)\,dt$, así $F(x) = 5 + x\,G(x)$. Por el TFC con regla de la cadena (límite superior $x^2 - 3$, su derivada es $2x$):

$$
G'(x) = f(x^2-3)\cdot 2x
\qquad\qquad
G''(x) = 2\,f(x^2-3) + 2x \cdot f'(x^2-3)\cdot 2x = 2\,f(x^2-3) + 4x^2 f'(x^2-3)
$$

Evaluados en $x = 2$ (adentro queda $f(1)$, $f'(1)$):

$$
G(2) = \int_1^1 f(t)\,dt = {\color{RoyalBlue} 0}
\qquad
G'(2) = 4\,f(1) = {\color{RoyalBlue} -4}
\qquad
G''(2) = 2\,f(1) + 16\,f'(1) = -2 - 32 = {\color{RoyalBlue} -34}
$$

**Paso 4: derivadas de $F$.** $x\,G(x)$ es un producto:

$$
\begin{aligned}
F'(x) &= G(x) + x\,G'(x) \\
F''(x) &= G'(x) + G'(x) + x\,G''(x) = 2\,G'(x) + x\,G''(x)
\end{aligned}
$$

$$
F(2) = 5 + 2\cdot 0 = {\color{RoyalBlue} 5}
\qquad
F'(2) = 0 + 2\cdot(-4) = {\color{RoyalBlue} -8}
\qquad
F''(2) = 2\cdot(-4) + 2\cdot(-34) = {\color{RoyalBlue} -76}
$$

**Paso 5: armar el polinomio.**

$$
P_2(x) = 5 - 8(x-2) + \frac{-76}{2}(x-2)^2 = {\color{ForestGreen}\boxed{5 - 8(x-2) - 38(x-2)^2}}
$$

> [!TIP]
> **Respuesta:** $P_2(x) = 5 - 8(x-2) - 38(x-2)^2$.

> [!CAUTION]
> **Ojo:** (1) Al derivar la integral, el TFC da $f(\text{límite superior})$ **por la derivada del límite superior** ($2x$); olvidar ese $2x$ cambia todo. (2) En $G''$ hay regla del producto: $f(x^2-3)\cdot 2x$ da dos términos. (3) El coeficiente de $(x-2)^2$ es $\frac{F''(2)}{2}$, no $F''(2)$.

<!-- salto-pagina -->

## Ejercicio 3 — Gráfico y área

> Graficar y calcular el área limitada por la gráfica de $f: D_f \to \mathbb{R} \,/\, f(x) = \dfrac{2}{x+1}$, su recta tangente en $x = 0$ y la recta $x = 1$.

**Paso 1: la función.** $D_f = \mathbb{R} - \{-1\}$. Es una hipérbola: asíntota vertical $x = -1$ ($\lim_{x\to -1^\pm} f = \pm\infty$) y asíntota horizontal $y = 0$ ($\lim_{x\to\pm\infty} f = 0$). Sin raíces; positiva para $x > -1$.

**Paso 2: recta tangente en $x = 0$.**

$$
f(0) = \frac{2}{1} = 2
\qquad
f'(x) = -\frac{2}{(x+1)^2} \;\Rightarrow\; f'(0) = -2
$$

$$
y = f(0) + f'(0)(x - 0) \;\Rightarrow\; {\color{RoyalBlue} y = 2 - 2x}
$$

<!-- salto-pagina -->

**Paso 3: límites de integración y quién está arriba.** La tangente toca a $f$ en $x = 0$ y la recta $x = 1$ cierra la región: se integra de 0 a 1. Para ver quién es el techo, resto:

$$
f(x) - (2 - 2x) = \frac{2 - (2 - 2x)(x+1)}{x+1} = \frac{2 - 2x - 2 + 2x^2 + 2x}{x+1} = \frac{2x^2}{x+1} \ge 0 \quad\text{en } [0;\,1]
$$

Techo: $f$; piso: la tangente (en $x = 0{,}5$: $f \approx 1{,}33$, tangente $= 1$).

**Paso 4: área.**

$$
\begin{aligned}
A &= \int_0^1 \left(\frac{2}{x+1} - 2 + 2x\right) dx = \Big[\,2\ln|x+1| - 2x + x^2\,\Big]_0^1 \\
&= (2\ln 2 - 2 + 1) - (2\ln 1 - 0 + 0) = {\color{ForestGreen}\boxed{2\ln 2 - 1 \approx 0{,}386}}
\end{aligned}
$$

> [!TIP]
> **Respuesta:** $A = 2\ln 2 - 1 \approx 0{,}386$ (unidades de área).

![](figuras/fig_ej3_area.png)

> [!CAUTION]
> **Ojo:** $\int \frac{2}{x+1}\,dx = 2\ln|x+1|$ (sustitución $u = x + 1$), no $\frac{2}{x+1}\cdot x$ ni $2\ln x$. Si techo y piso se invierten, el resultado sale negativo: la resta del Paso 3 lo evita.

<!-- salto-pagina -->

## Ejercicio 4 — Intervalo de convergencia

> Determinar el intervalo de convergencia de $\displaystyle\sum_{n=0}^\infty \frac{(3x-2)^n}{(2n+1)\cdot 3^n}$.

**Paso 1: D'Alembert con la $x$ adentro.** $a_n = \dfrac{(3x-2)^n}{(2n+1)\,3^n}$, $a_{n+1} = \dfrac{(3x-2)^{n+1}}{(2n+3)\,3^{n+1}}$:

$$
\left|\frac{a_{n+1}}{a_n}\right| = \frac{|3x-2|^{n+1}}{(2n+3)\,3^{n+1}}\cdot\frac{(2n+1)\,3^n}{|3x-2|^n} = \frac{|3x-2|}{3}\cdot\frac{2n+1}{2n+3}
$$

$$
L = \lim_{n\to\infty} \frac{|3x-2|}{3}\cdot\frac{2n+1}{2n+3} = \frac{|3x-2|}{3}\cdot 1 = {\color{RoyalBlue}\frac{|3x-2|}{3}}
$$

**Paso 2: condición $L < 1$.**

$$
|3x - 2| < 3 \;\Rightarrow\; -3 < 3x - 2 < 3 \;\Rightarrow\; -1 < 3x < 5 \;\Rightarrow\; {\color{RoyalBlue} -\tfrac{1}{3} < x < \tfrac{5}{3}}
$$

Centro $x_0 = \frac{2}{3}$, radio $R = 1$ (dividiendo por 3: $\left|x - \frac{2}{3}\right| < 1$). En los extremos $L = 1$: D'Alembert no decide, se prueban aparte.

<!-- salto-pagina -->

**Paso 3: extremo $x = \frac{5}{3}$.** $3x - 2 = 3$:

$$
\sum_{n=0}^\infty \frac{3^n}{(2n+1)\,3^n} = \sum_{n=0}^\infty \frac{1}{2n+1}
$$

Comparación en el límite con la armónica $\sum \frac{1}{n}$ (desde $n = 1$): $\lim \dfrac{1/(2n+1)}{1/n} = \lim \dfrac{n}{2n+1} = \frac{1}{2}$, finito y distinto de 0, así que se comportan igual. La armónica diverge: **diverge**.

**Paso 4: extremo $x = -\frac{1}{3}$.** $3x - 2 = -3$, y $(-3)^n = (-1)^n 3^n$:

$$
\sum_{n=0}^\infty \frac{(-1)^n\,3^n}{(2n+1)\,3^n} = \sum_{n=0}^\infty \frac{(-1)^n}{2n+1}
$$

Alternada con $b_n = \frac{1}{2n+1}$ positiva, decreciente y $\lim b_n = 0$: por **Leibniz, converge** (condicionalmente: en valor absoluto es la del Paso 3, que diverge).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{I = \left[-\tfrac{1}{3};\,\tfrac{5}{3}\right)}}$: absoluta en $\left(-\frac{1}{3};\,\frac{5}{3}\right)$, condicional en $x = -\frac{1}{3}$, diverge en $x = \frac{5}{3}$.

![](figuras/fig_ej4_intervalo.png)

> [!CAUTION]
> **Ojo:** (1) Despejar bien $|3x - 2| < 3$: el radio en $x$ es $\frac{3}{3} = 1$, no 3. (2) Los dos extremos dan series distintas (una alternada, la otra no): no alcanza con probar uno.

<!-- salto-pagina -->

## Ejercicio 5 — Ecuación diferencial

> Hallar la solución particular de $(x^2 + 1)\,y' = 2x\,y^2$ que satisface la condición inicial $y(0) = 4$.

**Paso 1: separar variables.** Con $y' = \frac{dy}{dx}$, paso las $y$ a un lado y las $x$ al otro (dividiendo por $y^2$, válido porque $y(0) = 4 \neq 0$, y por $x^2 + 1$, que nunca se anula):

$$
\frac{dy}{y^2} = \frac{2x}{x^2+1}\,dx
$$

**Paso 2: integrar los dos miembros.**

- Izquierda: $\displaystyle\int y^{-2}\,dy = \frac{y^{-1}}{-1} = {\color{RoyalBlue} -\frac{1}{y}}$.
- Derecha: sustitución $u = x^2 + 1$, $du = 2x\,dx$: $\displaystyle\int \frac{du}{u} = \ln|u| = {\color{RoyalBlue}\ln(x^2+1)}$ (sin módulo: $x^2 + 1 > 0$).

$$
-\frac{1}{y} = \ln(x^2+1) + C
$$

**Paso 3: condición inicial.** $x = 0$, $y = 4$:

$$
-\frac{1}{4} = \ln 1 + C = 0 + C \;\Rightarrow\; {\color{RoyalBlue} C = -\tfrac{1}{4}}
$$

**Paso 4: despejar $y$.**

$$
-\frac{1}{y} = \ln(x^2+1) - \frac{1}{4} \;\Rightarrow\; \frac{1}{y} = \frac{1}{4} - \ln(x^2+1) = \frac{1 - 4\ln(x^2+1)}{4}
\;\Rightarrow\; {\color{ForestGreen}\boxed{y = \frac{4}{1 - 4\ln(x^2+1)}}}
$$

**Verificación.** $y(0) = \frac{4}{1 - 0} = 4$ ✓. Derivando, $y' = \dfrac{4\cdot 4\cdot\frac{2x}{x^2+1}}{\big(1 - 4\ln(x^2+1)\big)^2} = \dfrac{2x}{x^2+1}\cdot y^2$ ✓, que es la ecuación.

La solución vale mientras el denominador no se anule: $\ln(x^2+1) < \frac{1}{4} \Leftrightarrow |x| < \sqrt{e^{1/4} - 1} \approx 0{,}533$.

> [!TIP]
> **Respuesta:** $y = \dfrac{4}{1 - 4\ln(x^2+1)}$, para $|x| < \sqrt{e^{1/4}-1}$.

![](figuras/fig_ej5_solucion.png)

> [!CAUTION]
> **Ojo:** (1) No es lineal ($y' + p(x)\,y = q(x)$) por el $y^2$: no se usa factor integrante, se separan variables. (2) La primitiva de $y^{-2}$ es $-\frac{1}{y}$, con signo menos. (3) La constante se calcula **antes** de despejar $y$, cuando la expresión es más simple; y no se puede escribir $\frac{1}{y} = -\ln(x^2+1) + C$ e invertir término a término ($\frac{1}{a + b} \neq \frac{1}{a} + \frac{1}{b}$).

<!-- solo-md -->

---

**Fuentes:** consignas del parcial del 29/11/2026 (`../fuentes/examen_consignas_20261129.jpg`, foto local); procedimientos y formato de `../modelo/Modelo_2do_Parcial.md`; `../../material_catedra/formulas.pdf`.

<!-- /solo-md -->
