# 1er parcial de Análisis Matemático I — por tema, con la teoría

Para el **recuperatorio del 1er parcial (sábado 5 de diciembre de 2026)**. Este documento junta el parcial rendido el 17 de octubre, los ocho modelos del campus y el parcial de 2023, todos resueltos y agrupados **por tema**. Cada tema empieza con la teoría **desde cero**, la justa para resolver los ejercicios, y sigue con todos los ejercicios de ese tema: primero el rendido y después los demás.

**Cómo es el parcial.** Son cinco ejercicios en 2 horas y no se permite calculadora graficadora. Se aprueba con el 50 % bien resuelto (6 puntos) y se promociona con el 70 % (8 puntos). Todas las respuestas tienen que estar justificadas. El **Ej. 1 es siempre un verdadero o falso con dos ítems**. Los ejercicios 2 a 5 salen casi siempre de cuatro temas: estudio de funciones, optimización, recta tangente y continuidad o derivabilidad en un punto.

| Tema | Qué piden | En cuántos de los 9 modelos |
|---|---|:---:|
| 1. Límites | V o F entre dos límites; hallar $k$ para que un límite valga un número | 4 |
| 2. Asíntotas | dominio y asíntotas verticales, horizontales y oblicuas, a veces con un parámetro | 5 |
| 3. Bolzano | V o F: «la ecuación tiene al menos una solución» | 5 |
| 4. Continuidad y derivabilidad en un punto | función por tramos: discontinuidad evitable, hallar $a$ y $b$ para que sea derivable | 8 |
| 5. Recta tangente | derivada implícita, tangentes desde un punto exterior, tangente paralela o común, derivada logarítmica | 9 |
| 6. Rolle y Lagrange | V o F sobre las hipótesis; verificar las hipótesis en un intervalo | 2 |
| 7. Estudio de funciones | dominio, crecimiento, concavidad, extremos e inflexión | 9 |
| 8. Optimización | áreas, volúmenes y distancias máximas o mínimas | 9 |

Los «9 modelos» son E1 a E8 y el parcial de 2023 (T1 y T2 cuentan como uno). El rendido coincide con el E3 salvo en el Ej. 2.

| Código | Fecha | Qué es | Nombre original |
|---|---|---|---|
| R | 17/10/2026 | **parcial rendido**: Ej. 1, 3, 4 y 5 iguales al E3; Ej. 2 distinto (distancia mínima a una hipérbola) | — |
| E1 … E8 | sin fecha | modelos del campus, con las respuestas de la cátedra | «1ºparcial - Ejemplo N.pdf» |
| T1, T2 | 07/08/2023 | parcial del curso K1021, temas 1 y 2 | «1ºparcial 2023-08-07 T1.pdf», «… T2.pdf» |

En la carpeta `fuentes/` los modelos se llaman `modelo_ejemplo_N.pdf`, y el parcial de 2023, `2023-08-07_k1021_parcial_temaN.pdf`. Los E6, E7 y E8 no traen el número en el encabezado, así que conservan el número del campus. El T2 es el mismo examen que el T1 con otros números: va abreviado al final de cada ejercicio del T1. Los ejercicios se citan como «E6 · Ej. 1b».

Hay una **versión corta** con solo los cuatro temas que caen siempre (4, 5, 7 y 8) y un plan de estudio hasta el sábado: `prioritarios/build/Prioritarios_1er_Parcial.pdf`.

Las cuentas están hechas a mano, como en el examen. Cada resultado se comparó con las respuestas de la cátedra, y las discrepancias se señalan donde aparecen.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.

<!-- salto-pagina -->

## Tema 1 — Límites

### Lo que hay que saber

**Qué es un límite.** $\lim_{x \to a} f(x) = L$ significa que $f(x)$ se acerca tanto como se quiera a $L$ cuando $x$ se acerca a $a$, **sin llegar a valer $a$**. Lo que pasa justo en $x = a$ no importa: $f$ puede no estar definida ahí. Por eso se puede simplificar un factor $(x - a)$: mientras $x \neq a$, ese factor no es cero.

**Límites laterales.** $\lim_{x \to a^-}$ es el límite acercándose por izquierda y $\lim_{x \to a^+}$, por derecha. El límite existe si y solo si los dos laterales existen y son iguales.

**Primer paso, siempre: reemplazar.** Si al reemplazar sale un número, ese es el límite. Si sale una de estas expresiones, es una **indeterminación** y hay que transformar la expresión antes de volver a reemplazar:

$$
\frac{0}{0} \qquad \frac{\infty}{\infty} \qquad \infty - \infty \qquad 0 \cdot \infty \qquad 1^{\infty}
$$

En cambio, $\frac{k}{0}$ con $k \neq 0$ **no** es indeterminación: da $\pm\infty$ (hay una asíntota vertical, ver Tema 2). Y $\frac{0}{k}$ vale 0.

**Técnicas, según lo que aparezca.**

| Aparece | Técnica | Por qué funciona |
|---|---|---|
| $\frac{0}{0}$ con polinomios | factorizar y simplificar $(x - a)$ | si $p(a) = 0$, entonces $(x - a)$ divide a $p$ |
| $\frac{0}{0}$ o $\infty - \infty$ con raíces | multiplicar y dividir por el **conjugado** | $(\sqrt{A} - B)(\sqrt{A} + B) = A - B^2$: la raíz desaparece |
| $\frac{0}{0}$ con $\mathrm{sen}$ o $\mathrm{tg}$ | límite notable | $\lim_{u \to 0} \frac{\mathrm{sen}\, u}{u} = 1$, $\lim_{u \to 0} \frac{\mathrm{tg}\, u}{u} = 1$ |
| $\frac{\infty}{\infty}$ con $x \to \infty$ | dividir por la mayor potencia | $\frac{1}{x^n} \to 0$ |
| $1^{\infty}$ | fórmula del número $e$ | ver abajo |
| algo acotado por algo que tiende a 0 | **acotada por infinitésimo** | ver abajo |

**Conjugado.** El conjugado de $\sqrt{A} - B$ es $\sqrt{A} + B$. Se multiplica arriba y abajo por él y en el factor de la resta queda $A - B^2$, sin raíz. Ese factor suele contener el $(x - a)$ que se simplifica. El factor con la suma, $\sqrt{A} + B$, ya no da problemas: al reemplazar no vale 0.

**Límites notables.** Con $u \to 0$:

$$
\frac{\mathrm{sen}\, u}{u} \to 1 \qquad \frac{\mathrm{tg}\, u}{u} \to 1 \qquad \frac{1 - \cos u}{u^2} \to \frac{1}{2} \qquad \frac{\ln(1 + u)}{u} \to 1 \qquad \frac{e^u - 1}{u} \to 1
$$

El $u$ puede ser cualquier expresión que tienda a 0, por ejemplo $\frac{\mathrm{sen}(3x)}{3x} \to 1$. Para eso hay que **armar** el mismo $u$ abajo: $\frac{\mathrm{sen}(3x)}{x} = 3 \cdot \frac{\mathrm{sen}(3x)}{3x} \to 3$.

**Acotada por infinitésimo.** Si $g$ está acotada ($|g(x)| \le M$) y $h(x) \to 0$, entonces $g(x) \cdot h(x) \to 0$. Las acotadas típicas son $\mathrm{sen}(\ldots)$ y $\cos(\ldots)$ de **cualquier** cosa, incluso de algo que no tiene límite, como $\cos\frac{1}{x}$ cuando $x \to 0$. Se usa porque no se puede escribir «$\lim (g \cdot h) = \lim g \cdot \lim h$» cuando $\lim g$ no existe.

**Indeterminación $1^{\infty}$.** Si $f(x) \to 1$ y $g(x) \to \infty$:

$$
\lim f(x)^{g(x)} = e^{\,\lim\, g(x)\,\cdot\,[f(x) - 1]}
$$

Sale de $\lim_{u \to 0} (1 + u)^{1/u} = e$ con $u = f - 1$. En la práctica: se calcula $f - 1$, se multiplica por el exponente y se toma el límite de ese producto. El resultado es $e$ elevado a ese límite.

**Con $x \to \pm\infty$.** Dos datos que se usan siempre: $e^{-x} \to 0$ cuando $x \to +\infty$, y en un cociente de polinomios manda el grado. Si el numerador tiene menor grado, el cociente tiende a 0; con grados iguales, al cociente de los coeficientes principales.

**«Existe $k$ tal que el límite vale $L$».** Se calcula el límite **dejando $k$ como letra**. Queda una expresión en $k$, se la iguala a $L$ y se despeja. Si la ecuación tiene solución, la proposición es verdadera.

**L'Hôpital.** Una vez vistas las derivadas (Tema 4), los $\frac{0}{0}$ y $\frac{\infty}{\infty}$ también se resuelven derivando numerador y denominador por separado. Con las técnicas de arriba alcanza para todos los ejercicios de este tema.

### E1 · Ej. 1b — Dos límites en x → 0 con raíces y con cos(1/x)
<!-- temas: LIM -->

> Indicar si es verdadera o falsa: $\displaystyle \lim_{x \to 0} \frac{\sqrt{1 + \mathrm{sen}\, x} - \sqrt{1 - \mathrm{sen}\, x}}{x} = \lim_{x \to 0} \frac{x^2 \cos\frac{1}{x}}{\mathrm{tg}\, x}$

Se calcula cada límite por separado y se comparan.

**Primer miembro.** Al reemplazar queda $\frac{\sqrt{1} - \sqrt{1}}{0} = \frac{0}{0}$. Hay una resta de raíces: se multiplica arriba y abajo por el conjugado $\sqrt{1 + \mathrm{sen}\, x} + \sqrt{1 - \mathrm{sen}\, x}$:

$$
\begin{aligned}
\frac{\sqrt{1 + \mathrm{sen}\, x} - \sqrt{1 - \mathrm{sen}\, x}}{x}
&= \frac{(1 + \mathrm{sen}\, x) - (1 - \mathrm{sen}\, x)}{x\,\big(\sqrt{1 + \mathrm{sen}\, x} + \sqrt{1 - \mathrm{sen}\, x}\big)} \\
&= \frac{2\,\mathrm{sen}\, x}{x\,\big(\sqrt{1 + \mathrm{sen}\, x} + \sqrt{1 - \mathrm{sen}\, x}\big)}
= 2 \cdot {\color{RoyalBlue}\frac{\mathrm{sen}\, x}{x}} \cdot \frac{1}{\sqrt{1 + \mathrm{sen}\, x} + \sqrt{1 - \mathrm{sen}\, x}}
\end{aligned}
$$

El cociente azul es el límite notable y tiende a 1. El último factor tiende a $\frac{1}{1 + 1} = \frac{1}{2}$. Entonces el primer límite vale $2 \cdot 1 \cdot \frac{1}{2} = {\color{RoyalBlue}1}$.

**Segundo miembro.** Al reemplazar queda $\frac{0 \cdot \cos(\text{?})}{0}$, y además $\cos\frac{1}{x}$ **no tiene límite** cuando $x \to 0$: oscila entre $-1$ y $1$. No se puede separar en límites. Se reagrupa para que quede una acotada por algo que tiende a 0:

$$
\frac{x^2 \cos\frac{1}{x}}{\mathrm{tg}\, x} = \underbrace{x\,\cos\tfrac{1}{x}}_{\text{acotada} \,\cdot\, \text{infinitésimo}} \cdot \underbrace{\frac{x}{\mathrm{tg}\, x}}_{\to\, 1}
$$

$\big|x \cos\frac{1}{x}\big| \le |x| \to 0$, así que el primer factor tiende a 0. El segundo es la inversa del límite notable $\frac{\mathrm{tg}\, x}{x} \to 1$. El segundo límite vale $0 \cdot 1 = {\color{RoyalBlue}0}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: el primer límite vale 1 y el segundo, 0. Coincide con la respuesta de la cátedra.

![](figuras/fig_lim_e1.png)

**Si cambian los datos.** Con $\sqrt{1 + \mathrm{sen}(ax)} - \sqrt{1 - \mathrm{sen}(ax)}$ arriba, el conjugado deja $2\,\mathrm{sen}(ax)$ y el límite vale $a$. Con $x^n \cos\frac{1}{x}$ y $n \ge 2$, el segundo sigue valiendo 0. Con $n = 1$, en cambio, queda $\cos\frac{1}{x} \cdot \frac{x}{\mathrm{tg}\, x}$, que **no tiene límite**: ya no hay infinitésimo que lo «apague».

> [!CAUTION]
> **Ojo:** escribir $\lim x^2 \cdot \lim \cos\frac{1}{x}$ es un error, porque el segundo límite no existe. Hay que decir «acotada por infinitésimo». Tampoco sirve reemplazar $\cos\frac{1}{0}$.

### E6 · Ej. 1b — Hallar k para que un límite con raíz valga 2
<!-- temas: LIM -->

> Indicar si es verdadera o falsa: $\displaystyle \exists\, k \in \mathbb{R}$ tal que $\displaystyle \lim_{x \to 0} \frac{\sqrt{x^2 + kx + 9} - 3}{2x} = 2$

Al reemplazar queda $\frac{\sqrt{9} - 3}{0} = \frac{0}{0}$, sea cual sea $k$. Se multiplica arriba y abajo por el conjugado $\sqrt{x^2 + kx + 9} + 3$:

$$
\begin{aligned}
\frac{\sqrt{x^2 + kx + 9} - 3}{2x}
&= \frac{(x^2 + kx + 9) - 9}{2x\,\big(\sqrt{x^2 + kx + 9} + 3\big)}
= \frac{x\,(x + k)}{2x\,\big(\sqrt{x^2 + kx + 9} + 3\big)} \\
&= \frac{x + k}{2\,\big(\sqrt{x^2 + kx + 9} + 3\big)}
\;\xrightarrow[x \to 0]{}\; \frac{0 + k}{2\,(3 + 3)} = {\color{RoyalBlue}\frac{k}{12}}
\end{aligned}
$$

Se iguala al valor pedido: $\frac{k}{12} = 2 \Rightarrow k = 24$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero, } k = 24}}$. Coincide con la cátedra.

![](figuras/fig_lim_e6.png)

**Si cambian los datos.** Con $\frac{\sqrt{x^2 + kx + c^2} - c}{m\,x} = L$ siempre queda $\frac{k}{2cm} = L$, o sea $k = 2cmL$. Si el término independiente no fuera el cuadrado del número que se resta (por ejemplo $\sqrt{x^2 + kx + 10} - 3$), al reemplazar quedaría $\frac{\sqrt{10} - 3}{0}$, que no es indeterminación: el límite sería infinito para todo $k$ y la proposición, falsa.

> [!CAUTION]
> **Ojo:** el $x$ que se simplifica sale de **sacar factor común** $x^2 + kx = x(x + k)$. Si se olvida el $kx$ al restar el 9, queda $x^2$ arriba y el límite da 0 para todo $k$.

### E7 · Ej. 1b — Un límite en x → 4 igual a un ∞ − ∞ con parámetro
<!-- temas: LIM -->

> Indicar si es verdadera o falsa:
>
> $$\exists\, k \in \mathbb{R} \text{ tal que } \lim_{x \to 4} \frac{3\sqrt{1 + 2x} - 9}{2 - \sqrt{x}} = \lim_{x \to +\infty} \big(x + k - \sqrt{x^2 + 1}\big)$$

**Primer miembro.** Al reemplazar queda $\frac{3 \cdot 3 - 9}{2 - 2} = \frac{0}{0}$. Primero se saca el 3 de factor común arriba: $3\sqrt{1 + 2x} - 9 = 3\,(\sqrt{1 + 2x} - 3)$. Hay **dos** restas con raíz, así que se usan los dos conjugados a la vez, $\sqrt{1 + 2x} + 3$ y $2 + \sqrt{x}$:

$$
\begin{aligned}
\frac{3\,(\sqrt{1 + 2x} - 3)}{2 - \sqrt{x}}
&= \frac{3\,\big[(1 + 2x) - 9\big]}{\sqrt{1 + 2x} + 3} \cdot \frac{2 + \sqrt{x}}{4 - x}
= \frac{3 \cdot 2\,(x - 4)\,(2 + \sqrt{x})}{(\sqrt{1 + 2x} + 3)\,(4 - x)} \\
&= \frac{-6\,(2 + \sqrt{x})}{\sqrt{1 + 2x} + 3}
\;\xrightarrow[x \to 4]{}\; \frac{-6 \cdot 4}{3 + 3} = {\color{RoyalBlue}-4}
\end{aligned}
$$

El paso clave es $\frac{x - 4}{4 - x} = -1$: son el mismo factor con el signo cambiado.

**Segundo miembro.** $x - \sqrt{x^2 + 1}$ es $\infty - \infty$. El $k$ es una constante y se deja aparte. Se multiplica por el conjugado $x + \sqrt{x^2 + 1}$:

$$
x - \sqrt{x^2 + 1} = \frac{x^2 - (x^2 + 1)}{x + \sqrt{x^2 + 1}} = \frac{-1}{x + \sqrt{x^2 + 1}} \;\xrightarrow[x \to +\infty]{}\; 0
$$

El segundo límite vale ${\color{RoyalBlue}k + 0 = k}$. Igualando los dos miembros, $k = -4$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero, } k = -4}}$. Coincide con la cátedra.

![](figuras/fig_lim_e7.png)

**Si cambian los datos.** $\lim_{x \to +\infty}\big(x - \sqrt{x^2 + c}\big) = 0$ para cualquier $c$. Pero $\lim_{x \to +\infty}\big(x - \sqrt{x^2 + bx}\big) = -\frac{b}{2}$: el término lineal bajo la raíz sí deja un número. Con $bx$ adentro, el segundo miembro vale $k - \frac{b}{2}$.

> [!CAUTION]
> **Ojo:** al multiplicar por $2 + \sqrt{x}$, el denominador queda $4 - x$ y **no** $x - 4$. Si se pierde ese signo, sale $k = 4$.

### T1 · Ej. 1b — Una indeterminación «1 elevado a infinito» contra una acotada por infinitésimo
<!-- temas: LIM -->

> Indicar si es verdadera o falsa: $\displaystyle \lim_{x \to +\infty} \left(\frac{x^2 + 1}{x^2 - 1}\right)^{x} = \lim_{x \to +\infty} e^{-x}\,\mathrm{sen}(2x)$

**Primer miembro.** La base tiende a 1 (grados iguales, coeficientes principales $\frac{1}{1}$) y el exponente a $+\infty$: es $1^{\infty}$. Se calcula $f - 1$:

$$
\frac{x^2 + 1}{x^2 - 1} - 1 = \frac{x^2 + 1 - (x^2 - 1)}{x^2 - 1} = {\color{RoyalBlue}\frac{2}{x^2 - 1}}
$$

Se multiplica por el exponente y se toma el límite:

$$
\lim_{x \to +\infty} x \cdot \frac{2}{x^2 - 1} = \lim_{x \to +\infty} \frac{2x}{x^2 - 1} = 0 \qquad (\text{grado } 1 < \text{grado } 2)
$$

El primer límite vale $e^{0} = {\color{RoyalBlue}1}$.

**Segundo miembro.** $e^{-x} \to 0$ y $|\mathrm{sen}(2x)| \le 1$: es una acotada por infinitésimo. Vale ${\color{RoyalBlue}0}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: el primero vale 1 y el segundo, 0. Coincide con la cátedra.

**T2 · Ej. 1a** (abreviado). Es $\lim_{x \to +\infty} \left(\frac{x^2 + 2}{x^2 - 2}\right)^{x} = \lim_{x \to +\infty} e^{-x}\,\mathrm{sen}(3x)$. Ahora $f - 1 = \frac{4}{x^2 - 2}$ y $x \cdot \frac{4}{x^2 - 2} \to 0$, así que el primero vale $e^0 = 1$. El segundo vale 0 por la misma razón. ${\color{ForestGreen}\boxed{\text{Falso}}}$, igual que la cátedra.

![](figuras/fig_lim_t1.png)

**Si cambian los datos.** Lo que decide es el grado de $g \cdot (f - 1)$. Con exponente $x$ y $f - 1 = \frac{c}{x^2 + \ldots}$, el producto tiende a 0 y el límite vale 1. Con exponente $x^2$, en cambio, $x^2 \cdot \frac{2}{x^2 - 1} \to 2$ y el límite sería $e^2$. Con $f - 1 = \frac{c}{x + \ldots}$ y exponente $x$, el límite vale $e^c$.

> [!CAUTION]
> **Ojo:** «la base tiende a 1, entonces todo tiende a 1» es falso en general: $1^{\infty}$ es una indeterminación. Acá da 1 porque $g\,(f - 1) \to 0$, y eso hay que mostrarlo.

<!-- salto-pagina -->

## Tema 2 — Asíntotas

### Lo que hay que saber

Una **asíntota** es una recta a la que la gráfica se acerca indefinidamente. Hay tres tipos y cada una se define con un límite.

| Tipo | Ecuación | Condición | Dónde buscarla |
|---|---|---|---|
| Vertical | $x = a$ | $\lim_{x \to a^{\pm}} f(x) = \pm\infty$ (alcanza con un lateral) | puntos que no están en el dominio: denominador nulo, borde del dominio de un $\ln$ |
| Horizontal | $y = L$ | $\lim_{x \to +\infty} f(x) = L$ o $\lim_{x \to -\infty} f(x) = L$ | con $x \to +\infty$ y con $x \to -\infty$, **por separado** |
| Oblicua | $y = mx + n$ | $m = \lim \frac{f(x)}{x}$ finito y $\neq 0$; $n = \lim\, [f(x) - mx]$ finito | igual que la horizontal, por separado en cada sentido |

**Vertical: no alcanza con que el denominador se anule.** Si en $x = a$ el límite da un número (porque también se anula el numerador y el $\frac{0}{0}$ se levanta), hay una **discontinuidad evitable**, no una asíntota. Siempre hay que calcular el límite.

**Horizontal y oblicua no conviven en el mismo sentido.** Si hacia $+\infty$ hay asíntota horizontal, hacia $+\infty$ no hay oblicua. Hacia $-\infty$ puede haber otra cosa. Se analiza cada sentido aparte.

**Atajo con cocientes de polinomios.** Si el numerador tiene menor grado que el denominador, la asíntota horizontal es $y = 0$. Con grados iguales es $y = \frac{\text{coef. principal de arriba}}{\text{coef. principal de abajo}}$. Si el numerador tiene un grado más, hay oblicua, la misma en los dos sentidos.

**Raíces con $x \to -\infty$.** $\sqrt{x^2} = |x|$, y si $x < 0$, $|x| = -x$. Por eso, para $x \to -\infty$:

$$
\frac{\sqrt{x^2 + c}}{x} = \frac{|x|\sqrt{1 + c/x^2}}{x} = -\sqrt{1 + c/x^2} \;\to\; -1
$$

Este signo es el que hace que una función con raíz tenga asíntotas **distintas** hacia cada lado.

**Asíntotas con un parámetro.** Se calcula $m$ y $n$ con la letra, se iguala a lo pedido y se despeja. Si el dato es un punto crítico, se deriva $f$ con la letra y se iguala $f'$ a cero en ese punto.

### R · Ej. 1b (= E3 · Ej. 1b) — Hallar a y b para una asíntota oblicua dada
<!-- temas: ASI -->

> Indicar si es verdadera o falsa: $\exists\, a, b \in \mathbb{R}$ tal que $y = \frac{x}{3} + 2$ es la ecuación de la asíntota oblicua al gráfico de $f(x) = \dfrac{3x^2 - 10}{ax + b}$.

**Pendiente.** Se divide $f$ por $x$:

$$
m = \lim_{x \to \infty} \frac{f(x)}{x} = \lim_{x \to \infty} \frac{3x^2 - 10}{x\,(ax + b)} = \lim_{x \to \infty} \frac{3x^2 - 10}{ax^2 + bx} = {\color{RoyalBlue}\frac{3}{a}}
$$

Igualando a la pendiente de la recta dada: $\frac{3}{a} = \frac{1}{3} \Rightarrow {\color{RoyalBlue}a = 9}$.

**Ordenada al origen.** Se resta $mx$ y se saca común denominador:

$$
\begin{aligned}
n = \lim_{x \to \infty} \left[\frac{3x^2 - 10}{9x + b} - \frac{x}{3}\right]
&= \lim_{x \to \infty} \frac{3\,(3x^2 - 10) - x\,(9x + b)}{3\,(9x + b)} \\
&= \lim_{x \to \infty} \frac{9x^2 - 30 - 9x^2 - bx}{27x + 3b}
= \lim_{x \to \infty} \frac{-bx - 30}{27x + 3b} = {\color{RoyalBlue}-\frac{b}{27}}
\end{aligned}
$$

Igualando: $-\frac{b}{27} = 2 \Rightarrow b = -54$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero, } a = 9,\ b = -54}}$: $f(x) = \dfrac{3x^2 - 10}{9x - 54}$ tiene asíntota oblicua $y = \frac{x}{3} + 2$ (y vertical $x = 6$). Coincide con la cátedra.

![](figuras/fig_asi_r.png)

**Si cambian los datos.** Con $f = \frac{px^2 + q}{ax + b}$ y asíntota $y = Mx + N$: $m = \frac{p}{a} = M$ y $n = -\frac{pb}{a^2} = N$. El término independiente $q$ del numerador **no** influye en la asíntota.

> [!CAUTION]
> **Ojo:** en el parcial rendido este inciso quedó sin responder por no saber plantear $m = \lim \frac{f(x)}{x}$ y $n = \lim\,[f(x) - mx]$. Son dos fórmulas para memorizar; el resto es álgebra de límites al infinito.

### E1 · Ej. 3 — Dominio y asíntotas de una función con raíz en el denominador
<!-- temas: ASI -->

> Indicar el dominio y las ecuaciones de las asíntotas lineales de $f(x) = \dfrac{2x^2}{\sqrt{x^2 - 1}}$.

**Dominio.** La raíz está en el denominador: hace falta $x^2 - 1 > 0$ (estricto). Entonces $|x| > 1$ y ${\color{RoyalBlue}D_f = (-\infty;\,-1) \cup (1;\,+\infty)}$.

**Verticales.** Los candidatos son los bordes $x = \pm 1$. Allí el numerador vale 2 y el denominador tiende a $0^+$:

$$
\lim_{x \to 1^+} \frac{2x^2}{\sqrt{x^2 - 1}} = \frac{2}{0^+} = +\infty \qquad \lim_{x \to -1^-} \frac{2x^2}{\sqrt{x^2 - 1}} = +\infty
$$

Hay asíntotas verticales $x = 1$ y $x = -1$.

**Horizontales.** El numerador crece como $x^2$ y el denominador como $|x|$: $f \to +\infty$ en los dos sentidos. No hay.

**Oblicuas.** Con $\sqrt{x^2 - 1} = |x|\sqrt{1 - 1/x^2}$:

$$
m = \lim_{x \to \pm\infty} \frac{2x^2}{x\sqrt{x^2 - 1}} = \lim_{x \to \pm\infty} \frac{2x}{|x|\sqrt{1 - 1/x^2}} = \begin{cases} 2 & x \to +\infty \\ -2 & x \to -\infty \end{cases}
$$

Para $x \to +\infty$, con el conjugado de $x - \sqrt{x^2 - 1}$:

$$
n = \lim_{x \to +\infty} \left[\frac{2x^2}{\sqrt{x^2 - 1}} - 2x\right] = \lim_{x \to +\infty} \frac{2x\,\big(x - \sqrt{x^2 - 1}\big)}{\sqrt{x^2 - 1}} = \lim_{x \to +\infty} \frac{2x}{\sqrt{x^2 - 1}\,\big(x + \sqrt{x^2 - 1}\big)} = 0
$$

(arriba grado 1, abajo grado 2). Como $f$ es par, hacia $-\infty$ también $n = 0$.

> [!TIP]
> **Respuesta:** $D_f = (-\infty;\,-1) \cup (1;\,+\infty)$. ${\color{ForestGreen}\boxed{\text{AV: } x = -1,\ x = 1}}$; ${\color{ForestGreen}\boxed{\text{AO: } y = 2x \ (x \to +\infty),\ \ y = -2x \ (x \to -\infty)}}$. Coincide con la cátedra.

![](figuras/fig_asi_e1.png)

**Si cambian los datos.** Con $\frac{c\,x^2}{\sqrt{x^2 - k^2}}$ las asíntotas son $x = \pm k$ e $y = \pm c\,x$. Si la raíz estuviera en el numerador ($\sqrt{x^2 - 1}$ arriba), el dominio incluiría $x = \pm 1$ y no habría verticales.

> [!CAUTION]
> **Ojo:** $\frac{2x}{\sqrt{x^2 - 1}} \to 2$ solo hacia $+\infty$; hacia $-\infty$ tiende a $-2$, porque $\sqrt{x^2} = |x| = -x$. Si se toma $\sqrt{x^2} = x$ en los dos sentidos, se pierde la segunda asíntota.

### E2 · Ej. 2 — Asíntotas de una resta con raíz
<!-- temas: ASI -->

> Hallar las ecuaciones de las asíntotas lineales de $f(x) = \sqrt{1 + x^2} - x$.

**Verticales.** $1 + x^2 > 0$ siempre: $D_f = \mathbb{R}$ y $f$ es continua. No hay asíntotas verticales.

**Hacia $+\infty$.** Es $\infty - \infty$. Con el conjugado:

$$
\sqrt{1 + x^2} - x = \frac{(1 + x^2) - x^2}{\sqrt{1 + x^2} + x} = \frac{1}{\sqrt{1 + x^2} + x} \;\xrightarrow[x \to +\infty]{}\; 0
$$

Asíntota horizontal ${\color{RoyalBlue}y = 0}$ hacia $+\infty$.

**Hacia $-\infty$.** Ahora $-x \to +\infty$ y las dos partes suman: $f \to +\infty$. No hay horizontal; se busca oblicua. Con $x < 0$, $\sqrt{1 + x^2} = -x\sqrt{1 + 1/x^2}$:

$$
m = \lim_{x \to -\infty} \frac{\sqrt{1 + x^2} - x}{x} = \lim_{x \to -\infty} \left(-\sqrt{\tfrac{1}{x^2} + 1} - 1\right) = -1 - 1 = {\color{RoyalBlue}-2}
$$

$$
n = \lim_{x \to -\infty} \big[\sqrt{1 + x^2} - x + 2x\big] = \lim_{x \to -\infty} \big[\sqrt{1 + x^2} + x\big] = \lim_{x \to -\infty} \frac{1}{\sqrt{1 + x^2} - x} = 0
$$

(el denominador es una suma de dos términos que tienden a $+\infty$).

> [!TIP]
> **Respuesta:** sin asíntotas verticales; ${\color{ForestGreen}\boxed{y = 0 \ (x \to +\infty)}}$ y ${\color{ForestGreen}\boxed{y = -2x \ (x \to -\infty)}}$. Coincide con la cátedra.

![](figuras/fig_asi_e2.png)

**Si cambian los datos.** Con $\sqrt{c + x^2} + x$ se invierten los papeles: $y = 0$ hacia $-\infty$ e $y = 2x$ hacia $+\infty$. Con $\sqrt{x^2 + bx} - x$, hacia $+\infty$ la horizontal es $y = \frac{b}{2}$.

> [!CAUTION]
> **Ojo:** «$\sqrt{1 + x^2} \approx x$, así que $f \to 0$ en los dos sentidos» es falso: hacia $-\infty$, $\sqrt{1 + x^2} \approx -x$ y $f \approx -2x$.

### E5 · Ej. 4 — Dominio, discontinuidades y asíntotas
<!-- temas: ASI CONT -->

> Hallar el dominio, clasificar las discontinuidades e indicar las ecuaciones de las asíntotas lineales de $f(x) = \dfrac{3 - \sqrt{x + 5}}{x - 4}$.

**Dominio.** $x + 5 \ge 0$ y $x \neq 4$: ${\color{RoyalBlue}D_f = [-5;\,4) \cup (4;\,+\infty)}$.

**En $x = 4$.** Al reemplazar, $\frac{3 - 3}{0} = \frac{0}{0}$. Con el conjugado:

$$
\frac{3 - \sqrt{x + 5}}{x - 4} = \frac{9 - (x + 5)}{(x - 4)\big(3 + \sqrt{x + 5}\big)} = \frac{-(x - 4)}{(x - 4)\big(3 + \sqrt{x + 5}\big)} = \frac{-1}{3 + \sqrt{x + 5}} \;\xrightarrow[x \to 4]{}\; -\frac{1}{6}
$$

El límite existe y es finito: **discontinuidad evitable** en $x = 4$ (se evitaría definiendo $f(4) = -\frac{1}{6}$). No hay asíntota vertical. En $x = -5$, $f(-5) = \frac{3}{-9} = -\frac{1}{3}$: es el borde del dominio y $f$ es continua por derecha.

**Hacia $+\infty$.** Con la forma simplificada, $\frac{-1}{3 + \sqrt{x + 5}} \to 0$: asíntota horizontal $y = 0$. Hacia $-\infty$ no hay nada que analizar, porque el dominio termina en $-5$. Tampoco hay oblicua.

> [!TIP]
> **Respuesta:** $D_f = [-5;\,4) \cup (4;\,+\infty)$; ${\color{ForestGreen}\boxed{\text{evitable en } x = 4}}$; sin asíntotas verticales ni oblicuas; ${\color{ForestGreen}\boxed{\text{AH: } y = 0 \ (x \to +\infty)}}$. Coincide con la cátedra.

![](figuras/fig_asi_e5.png)

**Si cambian los datos.** Con $\frac{c - \sqrt{x + k}}{x - a}$ la discontinuidad es evitable solo si $c^2 = a + k$, o sea si el numerador se anula en $a$. Si no, al reemplazar queda $\frac{\text{número}}{0}$ y en $x = a$ hay asíntota vertical.

> [!CAUTION]
> **Ojo:** «el denominador se anula en 4, entonces $x = 4$ es asíntota vertical» es el error típico. Hay que calcular el límite.

### T1 · Ej. 3 — Asíntotas con un parámetro dado por un punto crítico
<!-- temas: ASI -->

> Indicar las ecuaciones de las asíntotas a la gráfica de $f(x) = \dfrac{x^2}{ax + 1}$ sabiendo que $f$ tiene un punto crítico en $x = \frac{1}{2}$.

**Hallar $a$.** Por la regla del cociente:

$$
f'(x) = \frac{2x\,(ax + 1) - a\,x^2}{(ax + 1)^2} = \frac{ax^2 + 2x}{(ax + 1)^2} = \frac{x\,(ax + 2)}{(ax + 1)^2}
$$

Los puntos críticos son $x = 0$ y $x = -\frac{2}{a}$. Se pide $-\frac{2}{a} = \frac{1}{2}$, así que ${\color{RoyalBlue}a = -4}$ y $f(x) = \dfrac{x^2}{1 - 4x}$ (y $x = \frac{1}{2}$ está en el dominio).

**Vertical.** $1 - 4x = 0$ en $x = \frac{1}{4}$, donde el numerador vale $\frac{1}{16} \neq 0$: el límite es infinito. Asíntota $x = \frac{1}{4}$.

**Oblicua.** Grado de arriba = grado de abajo + 1:

$$
m = \lim_{x \to \infty} \frac{x^2}{x\,(1 - 4x)} = \lim_{x \to \infty} \frac{x}{1 - 4x} = -\frac{1}{4}
$$

$$
n = \lim_{x \to \infty} \left[\frac{x^2}{1 - 4x} + \frac{x}{4}\right] = \lim_{x \to \infty} \frac{4x^2 + x\,(1 - 4x)}{4\,(1 - 4x)} = \lim_{x \to \infty} \frac{x}{4 - 16x} = -\frac{1}{16}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = -4;\ \text{AV: } x = \tfrac{1}{4};\ \text{AO: } y = -\tfrac{1}{4}x - \tfrac{1}{16}}}$ (la misma hacia los dos lados). Coincide con la cátedra.

**T2 · Ej. 4** (abreviado). $f(x) = \frac{x^2}{ax - 1}$ con punto crítico en $x = \frac{1}{4}$. Ahora $f'(x) = \frac{x\,(ax - 2)}{(ax - 1)^2}$, el crítico no nulo es $\frac{2}{a} = \frac{1}{4}$ y $a = 8$. Con $f = \frac{x^2}{8x - 1}$: AV $x = \frac{1}{8}$; $m = \frac{1}{8}$; $n = \lim \frac{x}{64x - 8} = \frac{1}{64}$. ${\color{ForestGreen}\boxed{a = 8;\ x = \tfrac{1}{8};\ y = \tfrac{1}{8}x + \tfrac{1}{64}}}$, igual que la cátedra.

![](figuras/fig_asi_t1.png)

**Si cambian los datos.** Para $f = \frac{x^2}{ax + b}$: punto crítico no nulo en $-\frac{2b}{a}$, AV $x = -\frac{b}{a}$, AO $y = \frac{1}{a}x - \frac{b}{a^2}$.

> [!CAUTION]
> **Ojo:** $x = 0$ también anula $f'$; el dato $x = \frac{1}{2}$ tiene que salir del **otro** factor. Y en la resta para $n$, el signo: $f - mx = f - \left(-\frac{1}{4}\right)x = f + \frac{x}{4}$.

<!-- salto-pagina -->

## Tema 3 — Teorema de Bolzano

### Lo que hay que saber

**Teorema de Bolzano.** Si $f$ es **continua** en el intervalo cerrado $[a;\,b]$ y $f(a)$ y $f(b)$ tienen **signos opuestos**, entonces existe al menos un $c \in (a;\,b)$ con $f(c) = 0$.

Sirve para probar que una ecuación tiene solución sin resolverla. El esquema de respuesta tiene siempre los mismos pasos:

1. **Pasar todo a un miembro.** «$g(x) = h(x)$ tiene solución» equivale a «$f(x) = g(x) - h(x)$ tiene una raíz».
2. **Dominio y continuidad.** Decir dónde es continua $f$ (suma, producto o composición de continuas: polinomios, $e^x$, $a^x$, $\mathrm{sen}$, $\cos$ en todo $\mathbb{R}$; $\ln$ en $x > 0$) y elegir $[a;\,b]$ **dentro** del dominio.
3. **Evaluar en los extremos** y mostrar los signos.
4. **Concluir** citando el teorema.

**Elegir puntos que se calculen a mano.** No hay calculadora graficadora y conviene no depender de ninguna. Los puntos útiles son los que anulan o simplifican lo difícil: $x = 1$ (donde $\ln 1 = 0$), $x = e^{k}$ (donde $\ln e^k = k$), $x = 0$ y $x = \frac{\pi}{2}$ (con $\mathrm{sen}$ y $\cos$ conocidos). Además alcanza con **acotar**, no hace falta el valor exacto:

- $0 < \ln 2 < 1$ (porque $1 < 2 < e$) y $1 < \ln 3 < 2$ (porque $e < 3 < e^2 \approx 7{,}4$);
- $e^{-k} < 1$ para $k > 0$, y $e > 2$, así que $e^{-4} < \frac{1}{16}$;
- $|\mathrm{sen}\, x| \le 1$ y $|\cos x| \le 1$.

**Unicidad.** Bolzano asegura «al menos una» raíz. Para probar que es **única** en el intervalo, se muestra que $f$ es estrictamente monótona ahí, por ejemplo con $f' > 0$: una función que siempre crece cruza el cero una sola vez.

### R · Ej. 1a (= E3 · Ej. 1a) — Raíz de 3x² + ln x
<!-- temas: BOL -->

> Indicar si es verdadera o falsa: $f(x) = 3x^2 + \ln x$ tiene al menos una raíz en su dominio.

$D_f = (0;\,+\infty)$ por el logaritmo. En el dominio $f$ es continua, por ser la suma de un polinomio y un logaritmo.

Con puntos que se calculan sin calculadora, como en la respuesta de la cátedra, se toma $[e^{-2};\,1]$:

$$
\begin{aligned}
f(1) &= 3 + \ln 1 = 3 > 0 \\
f(e^{-2}) &= 3\,e^{-4} + \ln e^{-2} = 3\,e^{-4} - 2 < \tfrac{3}{16} - 2 < 0 \qquad (e > 2 \Rightarrow e^{-4} < \tfrac{1}{16})
\end{aligned}
$$

$f$ es continua en $[e^{-2};\,1]$ y cambia de signo: por Bolzano existe $c \in (e^{-2};\,1)$ con $f(c) = 0$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_bol_r.png)

**Si cambian los datos.** Con $k\,x^2 + \ln x$ ($k > 0$) el mismo intervalo sirve mientras $k\,e^{-4} < 2$. Con $-3x^2 + \ln x$, en cambio, no hay raíz: $\ln x \le x - 1 < 3x^2$ para todo $x > 0$, así que $f < 0$ siempre y la proposición sería falsa. Sin cambio de signo, Bolzano no dice nada y hay que argumentar de otra forma.

> [!CAUTION]
> **Ojo:** en el parcial se usó $[0{,}4;\,0{,}5]$. Es correcto, pero $\ln 0{,}4 \approx -0{,}92$ requiere calculadora. Con $x = 1$ y $x = e^{-2}$ todo sale exacto. Y siempre hay que decir **por qué** $f$ es continua en el intervalo elegido.

### E2 · Ej. 1a — Raíz única de un polinomio en (1; 2)
<!-- temas: BOL -->

> Indicar si es verdadera o falsa: $f(x) = x^5 + x^3 + x - 8$ tiene una única raíz en el intervalo $(1;\,2)$.

**Existencia.** $f$ es un polinomio, continuo en $[1;\,2]$:

$$
f(1) = 1 + 1 + 1 - 8 = -5 < 0 \qquad f(2) = 32 + 8 + 2 - 8 = 34 > 0
$$

Por Bolzano hay al menos una raíz en $(1;\,2)$.

**Unicidad.** $f'(x) = 5x^4 + 3x^2 + 1 > 0$ para todo $x$ (suma de términos no negativos más 1). $f$ es estrictamente creciente y cruza el cero una sola vez.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_bol_e2.png)

**Si cambian los datos.** Con potencias impares y coeficientes positivos, $f'$ siempre es positiva y la unicidad sale igual. Si apareciera un término como $-x^3$, $f'$ podría anularse y habría que estudiar su signo en el intervalo.

> [!CAUTION]
> **Ojo:** Bolzano solo no prueba «única». Sin el argumento de monotonía la respuesta queda incompleta.

### E6 · Ej. 1a — 2x − 1 = cos x
<!-- temas: BOL -->

> Indicar si es verdadera o falsa: $2x - 1 = \cos(x)$ tiene al menos una solución en $\mathbb{R}$.

Sea $f(x) = 2x - 1 - \cos x$, continua en $\mathbb{R}$ (polinomio menos coseno). En $[0;\,\frac{\pi}{2}]$:

$$
f(0) = 0 - 1 - 1 = -2 < 0 \qquad f\!\left(\tfrac{\pi}{2}\right) = \pi - 1 - 0 = \pi - 1 > 0
$$

Por Bolzano existe $c \in (0;\,\frac{\pi}{2})$ con $f(c) = 0$, es decir, $2c - 1 = \cos c$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_bol_e6.png)

**Si cambian los datos.** Con $ax + b = \cos x$ y $a \neq 0$ siempre hay solución: la recta va de $-\infty$ a $+\infty$ y el coseno está entre $-1$ y $1$. Basta elegir $x$ con $|ax + b| > 1$ a cada lado.

> [!CAUTION]
> **Ojo:** la conclusión es sobre $f(c) = 0$; hay que traducirla de vuelta a la ecuación original, $2c - 1 = \cos c$.

### E7 · Ej. 1a — sen(x/3 + π/2) = ln(x/2) + 1
<!-- temas: BOL -->

> Indicar si es verdadera o falsa: $\mathrm{sen}\!\left(\frac{x}{3} + \frac{\pi}{2}\right) = \ln\!\left(\frac{x}{2}\right) + 1$ tiene al menos una solución en $\mathbb{R}$.

Sea $f(x) = \mathrm{sen}\!\left(\frac{x}{3} + \frac{\pi}{2}\right) - \ln\!\left(\frac{x}{2}\right) - 1$, continua en $D_f = (0;\,+\infty)$. Se buscan puntos donde $\ln\frac{x}{2}$ sea fácil: $x = 2$ (vale 0) y $x = \frac{2}{e}$ (vale $-1$). Como $\mathrm{sen}\!\left(u + \frac{\pi}{2}\right) = \cos u$:

$$
\begin{aligned}
f(2) &= \cos\tfrac{2}{3} - 0 - 1 < 0 \qquad (\cos\tfrac{2}{3} < 1) \\
f\!\left(\tfrac{2}{e}\right) &= \cos\tfrac{2}{3e} - (-1) - 1 = \cos\tfrac{2}{3e} > 0 \qquad \left(0 < \tfrac{2}{3e} < \tfrac{\pi}{2}\right)
\end{aligned}
$$

$f$ es continua en $[\frac{2}{e};\,2]$ y cambia de signo: por Bolzano hay solución.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

![](figuras/fig_bol_e7.png)

**Si cambian los datos.** El truco es el mismo con cualquier $\ln\frac{x}{k}$: probar $x = k$ y $x = \frac{k}{e}$ o $x = k\,e$. El seno o coseno queda acotado entre $-1$ y $1$ y no molesta.

> [!CAUTION]
> **Ojo:** el intervalo tiene que estar dentro del dominio, $x > 0$. Tomar $[-1;\,2]$ no sirve: $f$ no está definida en $-1$.

### T1 · Ej. 1a — 2^x − ln x = 5 (justificar analíticamente)
<!-- temas: BOL -->

> Indicar si es verdadera o falsa: $2^x - \ln(x) = 5$ tiene al menos una solución en $\mathbb{R}$ (justificar analíticamente).

Sea $f(x) = 2^x - \ln x - 5$, continua en $(0;\,+\infty)$. En $[1;\,3]$:

$$
f(1) = 2 - 0 - 5 = -3 < 0 \qquad f(3) = 8 - \ln 3 - 5 = 3 - \ln 3 > 0 \qquad (\ln 3 < 2 \text{ porque } 3 < e^2)
$$

Por Bolzano hay solución en $(1;\,3)$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Verdadero}}}$. Coincide con la cátedra.

**T2 · Ej. 1b** (abreviado). $\ln(x) + 4 = 3^x$. Con $f(x) = \ln x + 4 - 3^x$: $f(1) = 0 + 4 - 3 = 1 > 0$ y $f(2) = \ln 2 + 4 - 9 < 0$ (porque $\ln 2 < 1$). Por Bolzano hay solución en $(1;\,2)$. ${\color{ForestGreen}\boxed{\text{Verdadero}}}$, igual que la cátedra.

![](figuras/fig_bol_t1.png)

**Si cambian los datos.** «Justificar analíticamente» quiere decir con un teorema, no con un gráfico. $x = 1$ casi siempre es el primer punto a probar cuando hay un $\ln x$.

> [!CAUTION]
> **Ojo:** es $2^x$ (exponencial), no $2x$. Con $2x$ la cuenta en $x = 3$ cambiaría: $6 - \ln 3 - 5 = 1 - \ln 3 < 0$, y no habría cambio de signo en $[1;\,3]$.

<!-- salto-pagina -->

## Tema 4 — Continuidad y derivabilidad en un punto

### Lo que hay que saber

**Continuidad en $x = a$.** $f$ es continua en $a$ si se cumplen las tres condiciones:

1. $f(a)$ existe;
2. $\lim_{x \to a} f(x)$ existe (los dos laterales son iguales y finitos);
3. $\lim_{x \to a} f(x) = f(a)$.

**Clasificación de discontinuidades.**

| Tipo | Qué pasa con los límites laterales | Ejemplo |
|---|---|---|
| **Evitable** | existen, son finitos e iguales; falla la condición 1 o la 3 | $\frac{\mathrm{sen}\, x}{x}$ en $0$ |
| **Esencial de 1.ª especie, salto finito** | existen, finitos y distintos | E8 · Ej. 1a |
| **Esencial de 1.ª especie, salto infinito** | existen y al menos uno es $\pm\infty$ (hay asíntota vertical) | $\frac{1}{x}$ en $0$ |
| **Esencial de 2.ª especie** | al menos uno no existe (oscila) | $\mathrm{sen}\frac{1}{x}$ en $0$ |

Una discontinuidad evitable se «repara» **definiendo** (o redefiniendo) $f(a)$ igual al límite.

**Derivada en un punto, por definición.**

$$
f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}
$$

Con una función por tramos que cambia de fórmula en $a$, se calculan las **derivadas laterales** $f'_-(a)$ (con $h \to 0^-$) y $f'_+(a)$ (con $h \to 0^+$). $f$ es derivable en $a$ si y solo si las dos existen y son iguales.

**Derivable implica continua.** Si $f$ no es continua en $a$, no es derivable. Por eso, en los ejercicios «hallar $a$ y $b$ para que sea derivable», la **primera ecuación sale de pedir continuidad** y la segunda, de igualar las derivadas laterales.

**Atajos para las derivadas laterales.**

- En el tramo que **incluye** al punto (con $\le$ o $\ge$) y tiene una fórmula derivable, la derivada lateral es la derivada de esa fórmula evaluada en $a$. Por ejemplo, con $x^2 + ax + b$ para $x \le 0$, $f'_-(0) = 2 \cdot 0 + a = a$.
- En el otro tramo hay que usar la definición, con $f(a)$ = el valor del **otro** tramo (o el definido). El cociente casi siempre da $\frac{0}{0}$: se resuelve con un límite notable, con conjugado o con L'Hôpital (abajo).
- Si en un tramo la fórmula se puede simplificar (por ejemplo, con un conjugado), conviene hacerlo antes: la derivada sale más fácil.

**Regla de L'Hôpital.** Es un teorema de funciones derivables. Si $\lim \frac{f}{g}$ da $\frac{0}{0}$ o $\frac{\infty}{\infty}$ y existe $\lim \frac{f'}{g'}$, entonces $\lim \frac{f}{g} = \lim \frac{f'}{g'}$. Se derivan numerador y denominador **por separado** (no es la regla del cociente). Se puede repetir si vuelve a dar $\frac{0}{0}$. Antes de cada aplicación hay que comprobar que la expresión sigue siendo $\frac{0}{0}$ o $\frac{\infty}{\infty}$.

**Plan de un ejercicio típico.**

1. Límites laterales en $a$ (con la letra si hay parámetros).
2. Continuidad: igualarlos entre sí y con $f(a)$ → primera ecuación o valor de $f(a)$.
3. Derivadas laterales → igualarlas → segunda ecuación.
4. Responder con los valores y, si piden, $f'(a)$.

### R · Ej. 4 (= E3 · Ej. 4) — Definir f(0) para que sea continua; derivabilidad
<!-- temas: CONT -->

> Dada $f(x) = \begin{cases} \dfrac{\ln(1 + x^2)}{x^2} & \text{si } x < 0 \\[2ex] \dfrac{\mathrm{sen}\, x}{x} & \text{si } x > 0 \end{cases}$
>
> a) Analizar si es posible definir $f(0)$ tal que la función sea continua en ese punto.
> b) Considerando lo realizado en el ítem anterior, analizar si $f$ es derivable en $x = 0$.

En el E3 la rama $x > 0$ es $-\frac{\cos(x + \pi/2)}{x}$. Como $\cos\left(x + \frac{\pi}{2}\right) = -\mathrm{sen}\, x$, es la misma función.

**a) Límites laterales.** Por derecha, el límite notable: $\lim_{x \to 0^+} \frac{\mathrm{sen}\, x}{x} = 1$. Por izquierda, también es un límite notable, $\frac{\ln(1 + u)}{u} \to 1$ con $u = x^2 \to 0$:

$$
\lim_{x \to 0^-} \frac{\ln(1 + x^2)}{x^2} = {\color{RoyalBlue}1}
$$

(Con L'Hôpital: $\frac{2x/(1 + x^2)}{2x} = \frac{1}{1 + x^2} \to 1$.) Los dos laterales valen 1 y $f(0)$ no existe: discontinuidad evitable. Definiendo $f(0) = 1$, $f$ es continua.

**b) Derivadas laterales**, con $f(0) = 1$ y L'Hôpital en cada $\frac{0}{0}$:

$$
f'_+(0) = \lim_{h \to 0^+} \frac{\frac{\mathrm{sen}\, h}{h} - 1}{h} = \lim_{h \to 0^+} \frac{\mathrm{sen}\, h - h}{h^2} = \lim_{h \to 0^+} \frac{\cos h - 1}{2h} = \lim_{h \to 0^+} \frac{-\mathrm{sen}\, h}{2} = 0
$$

$$
\begin{aligned}
f'_-(0) &= \lim_{h \to 0^-} \frac{\frac{\ln(1 + h^2)}{h^2} - 1}{h} = \lim_{h \to 0^-} \frac{\ln(1 + h^2) - h^2}{h^3}
= \lim_{h \to 0^-} \frac{\frac{2h}{1 + h^2} - 2h}{3h^2} \\
&= \lim_{h \to 0^-} \frac{-2h^3}{3h^2\,(1 + h^2)} = \lim_{h \to 0^-} \frac{-2h}{3\,(1 + h^2)} = 0
\end{aligned}
$$

> [!TIP]
> **Respuesta:** a) sí, ${\color{ForestGreen}\boxed{f(0) = 1}}$ (discontinuidad evitable); b) ${\color{ForestGreen}\boxed{f'(0) = 0}}$: es derivable y la tangente en $(0;\,1)$ es horizontal. Coincide con la cátedra.

![](figuras/fig_cont_r.png)

**Si cambian los datos.** Con $\frac{\ln(1 + k x^2)}{x^2}$ el límite lateral es $k$, y con $\frac{\mathrm{sen}(mx)}{x}$ es $m$: la discontinuidad es evitable solo si $k = m$. Si son distintos, es de salto finito y no se puede definir $f(0)$ para que sea continua.

> [!CAUTION]
> **Ojo:** en el parcial, después de cancelar el $2x$, quedó $\frac{1}{0}$ y se concluyó que el límite era infinito. Lo que queda abajo es $1 + x^2$, que tiende a **1**. Al simplificar, revisar qué factor se fue y cuál quedó.

### E2 · Ej. 4 — Hallar a y b para que sea continua y derivable
<!-- temas: CONT -->

> Hallar $a, b \in \mathbb{R}$ para que $f(x) = \begin{cases} \dfrac{\mathrm{sen}(2x)}{e^x - 1} & \text{si } x > 0 \\[1.5ex] x^2 + ax + b & \text{si } x \le 0 \end{cases}$ sea continua y derivable en $x = 0$.

**Continuidad.** $f(0) = b$ (tramo $x \le 0$) y $\lim_{x \to 0^-} f = b$. Por derecha, armando dos límites notables:

$$
\lim_{x \to 0^+} \frac{\mathrm{sen}(2x)}{e^x - 1} = \lim_{x \to 0^+} 2 \cdot \frac{\mathrm{sen}(2x)}{2x} \cdot \frac{x}{e^x - 1} = 2 \cdot 1 \cdot 1 = {\color{RoyalBlue}2}
$$

Continuidad pide ${\color{RoyalBlue}b = 2}$.

**Derivabilidad.** Por izquierda, $f'_-(0) = 2 \cdot 0 + a = a$. Por derecha, con $f(0) = 2$:

$$
f'_+(0) = \lim_{h \to 0^+} \frac{\frac{\mathrm{sen}(2h)}{e^h - 1} - 2}{h} = \lim_{h \to 0^+} \frac{\mathrm{sen}(2h) - 2e^h + 2}{h\,e^h - h}
$$

Es $\frac{0}{0}$. L'Hôpital:

$$
\frac{2\cos(2h) - 2e^h}{e^h + h\,e^h - 1} \;\to\; \frac{2 - 2}{1 + 0 - 1} = \frac{0}{0}
\qquad\text{otra vez:}\qquad
\frac{-4\,\mathrm{sen}(2h) - 2e^h}{2e^h + h\,e^h} \;\to\; \frac{0 - 2}{2 + 0} = -1
$$

$f'_+(0) = -1$. Igualando, $a = -1$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = -1,\ b = 2}}$. Coincide con la cátedra.

![](figuras/fig_cont_e2.png)

**Si cambian los datos.** Con $\frac{\mathrm{sen}(kx)}{e^x - 1}$ el límite es $k$, así que $b = k$. La derivada por derecha se calcula igual, derivando dos veces.

> [!CAUTION]
> **Ojo:** al derivar el denominador $h\,(e^h - 1)$ se usa la regla del producto: $(e^h - 1) + h\,e^h$. Si se deriva solo $e^h - 1$, se rompe la cuenta.

### E4 · Ej. 4 — Dominio, discontinuidad evitable y derivada en 0
<!-- temas: CONT -->

> Dada $f(x) = \dfrac{\ln(1 + x) - \ln(1 - x)}{x}$:
>
> a) Indicar el dominio de $f$ y analizar si es posible definir $f(0)$ tal que la función sea continua en ese punto.
> b) Considerando el análisis realizado en el ítem anterior, analizar si $f$ es derivable en $x = 0$.

**a)** Hace falta $1 + x > 0$, $1 - x > 0$ y $x \neq 0$: ${\color{RoyalBlue}D_f = (-1;\,0) \cup (0;\,1)}$. Separando en dos límites notables:

$$
\lim_{x \to 0} \left[\frac{\ln(1 + x)}{x} + \frac{\ln(1 - x)}{-x}\right] = 1 + 1 = {\color{RoyalBlue}2}
$$

Discontinuidad evitable; con $f(0) = 2$ es continua.

**b)** Con $f(0) = 2$ y L'Hôpital:

$$
\begin{aligned}
f'(0) &= \lim_{h \to 0} \frac{\frac{\ln(1 + h) - \ln(1 - h)}{h} - 2}{h} = \lim_{h \to 0} \frac{\ln(1 + h) - \ln(1 - h) - 2h}{h^2} \\
&= \lim_{h \to 0} \frac{\frac{1}{1 + h} + \frac{1}{1 - h} - 2}{2h} = \lim_{h \to 0} \frac{\frac{2}{1 - h^2} - 2}{2h} = \lim_{h \to 0} \frac{2h^2}{2h\,(1 - h^2)} = \lim_{h \to 0} \frac{h}{1 - h^2} = 0
\end{aligned}
$$

> [!TIP]
> **Respuesta:** a) $D_f = (-1;\,0) \cup (0;\,1)$; ${\color{ForestGreen}\boxed{f(0) = 2}}$. b) Derivable, ${\color{ForestGreen}\boxed{f'(0) = 0}}$. Coincide con la cátedra.

![](figuras/fig_cont_e4.png)

**Si cambian los datos.** $f$ es **par** ($f(-x) = f(x)$): si es derivable en 0, la derivada tiene que ser 0, porque la gráfica es simétrica respecto del eje $y$. Sirve para controlar el resultado.

> [!CAUTION]
> **Ojo:** la derivada de $-\ln(1 - h)$ es $+\frac{1}{1 - h}$ (regla de la cadena: el $-1$ interno cambia el signo).

### E6 · Ej. 5 — a y b con una tangente al cuadrado
<!-- temas: CONT -->

> Hallar $a, b \in \mathbb{R}$ para que $f(x) = \begin{cases} 2 + \dfrac{\mathrm{tg}^2(x^2 + x)}{ax} & \text{si } x < 0 \\[1.5ex] 3x + b & \text{si } x \ge 0 \end{cases}$ sea derivable en $x = 0$.

**Continuidad.** $f(0) = b$. Por izquierda, con $u = x^2 + x \to 0$:

$$
\frac{\mathrm{tg}^2(x^2 + x)}{ax} = \left[\frac{\mathrm{tg}(x^2 + x)}{x^2 + x}\right]^2 \cdot \frac{x^2\,(x + 1)^2}{ax} = \left[\frac{\mathrm{tg}\, u}{u}\right]^2 \cdot \frac{x\,(x + 1)^2}{a} \;\to\; 1 \cdot 0 = 0
$$

El límite por izquierda es $2 + 0 = 2$, así que ${\color{RoyalBlue}b = 2}$.

**Derivabilidad.** Por derecha, $f'_+(0) = 3$. Por izquierda, con $f(0) = 2$:

$$
f'_-(0) = \lim_{h \to 0^-} \frac{2 + \frac{\mathrm{tg}^2(h^2 + h)}{ah} - 2}{h} = \lim_{h \to 0^-} \left[\frac{\mathrm{tg}(h^2 + h)}{h^2 + h}\right]^2 \cdot \frac{(h + 1)^2}{a} = {\color{RoyalBlue}\frac{1}{a}}
$$

Igualando, $\frac{1}{a} = 3$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = \tfrac{1}{3},\ b = 2}}$. Coincide con la cátedra.

![](figuras/fig_cont_e6.png)

**Si cambian los datos.** Con $c + \frac{\mathrm{tg}^2(\ldots)}{ax}$ y $mx + b$: $b = c$ y $a = \frac{1}{m}$.

> [!CAUTION]
> **Ojo:** para usar $\frac{\mathrm{tg}\, u}{u} \to 1$ hay que dividir por **el mismo** $u = x^2 + x$, no por $x$. Lo que falta se compensa multiplicando.

### E7 · Ej. 5 — a y b con ln(3x + 1)/(2x)
<!-- temas: CONT -->

> Hallar $a, b \in \mathbb{R}$ para que $f(x) = \begin{cases} x^2 + ax + b & \text{si } x \le 0 \\[1ex] \dfrac{\ln(3x + 1)}{2x} & \text{si } x > 0 \end{cases}$ sea derivable en $x = 0$.

**Continuidad.** $f(0) = b$. Por derecha, $\frac{\ln(1 + 3x)}{2x} = \frac{3}{2} \cdot \frac{\ln(1 + 3x)}{3x} \to \frac{3}{2}$. Entonces ${\color{RoyalBlue}b = \frac{3}{2}}$.

**Derivabilidad.** $f'_-(0) = a$. Por derecha, con $f(0) = \frac{3}{2}$ y L'Hôpital:

$$
f'_+(0) = \lim_{h \to 0^+} \frac{\frac{\ln(1 + 3h)}{2h} - \frac{3}{2}}{h} = \lim_{h \to 0^+} \frac{\ln(1 + 3h) - 3h}{2h^2}
= \lim_{h \to 0^+} \frac{\frac{3}{1 + 3h} - 3}{4h} = \lim_{h \to 0^+} \frac{-9h}{4h\,(1 + 3h)} = {\color{RoyalBlue}-\frac{9}{4}}
$$

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{a = -\tfrac{9}{4},\ b = \tfrac{3}{2}}}$. Coincide con la cátedra.

![](figuras/fig_cont_e7.png)

**Si cambian los datos.** Con $\frac{\ln(1 + kx)}{mx}$: $b = \frac{k}{m}$ y $a = -\frac{k^2}{2m}$.

> [!CAUTION]
> **Ojo:** $\frac{3}{1 + 3h} - 3 = \frac{3 - 3 - 9h}{1 + 3h} = \frac{-9h}{1 + 3h}$. Sacar común denominador antes de simplificar la $h$.

### E8 · Ej. 1a y Ej. 5 — Salto finito; a y b con un conjugado
<!-- temas: CONT -->

> 1a) Indicar si es verdadera o falsa: $f(x) = \begin{cases} \dfrac{\sqrt{1 - 2x} - \sqrt{1 - x}}{\mathrm{sen}(x)} & \text{si } x < 0 \\[1.5ex] \ln\!\left[(1 + 2x)^{1/x}\right] & \text{si } x > 0 \end{cases}$ tiene una discontinuidad evitable en $x = 0$.
>
> 5) Hallar $a, b \in \mathbb{R}$ para que $f(x) = \begin{cases} ax + b & \text{si } x \le 1 \\[1ex] \dfrac{x - 1}{\sqrt{x + 8} - 3} & \text{si } x > 1 \end{cases}$ sea derivable en $x = 1$.

**1a.** Por izquierda, conjugado y límite notable:

$$
\frac{\sqrt{1 - 2x} - \sqrt{1 - x}}{\mathrm{sen}\, x} = \frac{(1 - 2x) - (1 - x)}{\mathrm{sen}\, x\,\big(\sqrt{1 - 2x} + \sqrt{1 - x}\big)} = \frac{-x}{\mathrm{sen}\, x} \cdot \frac{1}{\sqrt{1 - 2x} + \sqrt{1 - x}} \;\to\; -1 \cdot \frac{1}{2} = {\color{RoyalBlue}-\frac{1}{2}}
$$

Por derecha, $\ln\big[(1 + 2x)^{1/x}\big] = \frac{\ln(1 + 2x)}{x} \to {\color{RoyalBlue}2}$. Los laterales son finitos y distintos: es una discontinuidad esencial de 1.ª especie con salto finito, **no** evitable.

> [!TIP]
> **Respuesta 1a:** ${\color{ForestGreen}\boxed{\text{Falso}}}$ (salto finito: $-\frac{1}{2}$ por izquierda y $2$ por derecha). Coincide con la cátedra.

**5.** Primero se simplifica el tramo $x > 1$ con el conjugado:

$$
\frac{x - 1}{\sqrt{x + 8} - 3} = \frac{(x - 1)\big(\sqrt{x + 8} + 3\big)}{(x + 8) - 9} = {\color{RoyalBlue}\sqrt{x + 8} + 3} \qquad (x \neq 1)
$$

Continuidad: $\lim_{x \to 1^+} = 3 + 3 = 6$ y $f(1) = a + b$, así que $a + b = 6$.

Derivabilidad: $f'_-(1) = a$. Por derecha, con $f(1) = 6$:

$$
f'_+(1) = \lim_{h \to 0^+} \frac{\sqrt{9 + h} + 3 - 6}{h} = \lim_{h \to 0^+} \frac{\sqrt{9 + h} - 3}{h} = \lim_{h \to 0^+} \frac{1}{\sqrt{9 + h} + 3} = \frac{1}{6}
$$

Entonces $a = \frac{1}{6}$ y $b = 6 - \frac{1}{6} = \frac{35}{6}$.

> [!TIP]
> **Respuesta 5:** ${\color{ForestGreen}\boxed{a = \tfrac{1}{6},\ b = \tfrac{35}{6}}}$. Coincide con la cátedra.

![](figuras/fig_cont_e8.png)

**Si cambian los datos.** En el 5, con $\frac{x - c}{\sqrt{x + k} - \sqrt{c + k}}$ el tramo se simplifica a $\sqrt{x + k} + \sqrt{c + k}$, y la derivada lateral es $\frac{1}{2\sqrt{c + k}}$.

> [!CAUTION]
> **Ojo:** en el 1a, $\ln\big[(1 + 2x)^{1/x}\big] = \frac{1}{x}\ln(1 + 2x)$ por la propiedad del logaritmo de una potencia; no es una indeterminación $1^{\infty}$ que haya que tratar aparte. Y «discontinuidad evitable» exige laterales **iguales**: que los dos sean finitos no alcanza.

<!-- salto-pagina -->

## Tema 5 — Recta tangente y recta normal

### Lo que hay que saber

**La derivada es la pendiente de la tangente.** La recta tangente a la gráfica de $f$ en $x = a$ y la normal (perpendicular a la tangente en el mismo punto) son:

$$
\text{tangente: } y = f(a) + f'(a)\,(x - a) \qquad\qquad \text{normal: } y = f(a) - \frac{1}{f'(a)}\,(x - a)
$$

Si $f'(a) = 0$, la tangente es horizontal y la normal es la vertical $x = a$.

**Posiciones relativas.** Dos rectas son **paralelas** si tienen la misma pendiente y **perpendiculares** si el producto de las pendientes es $-1$. Para leer la pendiente de una recta dada, se despeja $y$: en $4x + y - 8 = 0$ es $y = -4x + 8$, pendiente $-4$. «Paralela al eje $x$» = horizontal = pendiente 0.

**Derivadas que se usan.**

| $f$ | $f'$ | | $f$ | $f'$ |
|---|---|---|---|---|
| $x^n$ | $n\,x^{n-1}$ | | $\mathrm{sen}\, x$ | $\cos x$ |
| $e^x$ | $e^x$ | | $\cos x$ | $-\mathrm{sen}\, x$ |
| $a^x$ | $a^x \ln a$ | | $\mathrm{tg}\, x$ | $\frac{1}{\cos^2 x}$ |
| $\ln x$ | $\frac{1}{x}$ | | $\sqrt[n]{x^m} = x^{m/n}$ | $\frac{m}{n}\,x^{m/n - 1}$ |

Producto $(uv)' = u'v + uv'$; cociente $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$; **cadena** $[f(g(x))]' = f'(g(x)) \cdot g'(x)$.

**Derivada implícita.** Cuando la curva viene dada por una ecuación $F(x, y) = 0$ que no se puede despejar, se piensa $y$ como función de $x$ y se derivan **los dos miembros** respecto de $x$. Cada vez que se deriva algo con $y$, la regla de la cadena agrega un $y'$:

$$
(y^n)' = n\,y^{n-1}\,y' \qquad (x\,y)' = y + x\,y' \qquad (e^{xy})' = e^{xy}\,(y + x\,y') \qquad (\ln y)' = \frac{y'}{y}
$$

Procedimiento: (1) verificar que el punto está en la curva (si dan solo $x$, hallar $y$); (2) derivar; (3) **reemplazar el punto antes de despejar**, que deja una ecuación de primer grado en $y'$; (4) despejar $y'$.

**Derivada logarítmica.** Para $f(x)^{g(x)}$ (base y exponente con $x$), se toma logaritmo: $\ln y = g(x)\,\ln f(x)$. Derivando:

$$
\frac{y'}{y} = g'(x)\,\ln f(x) + g(x)\,\frac{f'(x)}{f(x)} \quad\Longrightarrow\quad y' = f^{g}\left[g'\ln f + g\,\frac{f'}{f}\right]
$$

Ni la regla de la potencia ($x^n$) ni la de la exponencial ($a^x$) sirven solas cuando la $x$ está arriba **y** abajo.

**Tangentes desde un punto exterior.** Si el punto $P = (p;\,q)$ **no** está en la gráfica, no es el punto de tangencia. Se toma un punto de tangencia genérico $(a;\,f(a))$, se escribe la tangente ahí y se impone que pase por $P$:

$$
q = f(a) + f'(a)\,(p - a)
$$

Es una ecuación en $a$; cada solución da una tangente.

**Tangente con condiciones.** «Tangente paralela a…» → $f'(x_0) =$ pendiente dada. «Tangente común en un punto» → $f(a) = g(a)$ **y** $f'(a) = g'(a)$. «Tangente a $y = ax^2 + bx + c$ en $x_0$» → la curva y la recta tienen el mismo valor y la misma pendiente en $x_0$.

### R · Ej. 3 (= E3 · Ej. 3) — Tangentes a x³ − x que pasan por (−2; 2)
<!-- temas: TAN -->

> Hallar las ecuaciones de las rectas tangentes a la gráfica de $f(x) = x^3 - x$ que pasan por el punto $(-2;\,2)$.

$f(-2) = -8 + 2 = -6 \neq 2$: el punto no está en la gráfica. Tangente en un punto genérico $(a;\,a^3 - a)$, con $f'(a) = 3a^2 - 1$:

$$
y = (a^3 - a) + (3a^2 - 1)(x - a)
$$

Se impone que pase por $(-2;\,2)$:

$$
\begin{aligned}
2 &= a^3 - a + (3a^2 - 1)(-2 - a) = a^3 - a - 6a^2 - 3a^3 + 2 + a \\
0 &= -2a^3 - 6a^2 = -2a^2\,(a + 3) \quad\Longrightarrow\quad {\color{RoyalBlue}a = 0 \ \text{ o } \ a = -3}
\end{aligned}
$$

Con $a = 0$: $f(0) = 0$, $f'(0) = -1$, tangente $y = -x$. Con $a = -3$: $f(-3) = -24$, $f'(-3) = 26$, tangente $y = -24 + 26\,(x + 3) = 26x + 54$. Las dos pasan por $(-2;\,2)$: $2 = 2$ y $-52 + 54 = 2$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{y = -x}}$ (tangente en $(0;\,0)$) e ${\color{ForestGreen}\boxed{y = 26x + 54}}$ (tangente en $(-3;\,-24)$). Coincide con la cátedra.

![](figuras/fig_tan_r.png)

**Si cambian los datos.** Con $f = x^3 - x$ y un punto $P = (p;\,q)$, la ecuación en $a$ queda $2a^3 - 3p\,a^2 + p + q = 0$. Acá $p + q = 0$ y sale factor común $a^2$. Si no, hay que buscar una raíz entera con Ruffini, probando los divisores del término independiente.

> [!CAUTION]
> **Ojo:** en el parcial se reemplazó $(-2;\,2)$ en la ecuación de la tangente como si fuera el punto de tangencia. **Siempre** verificar primero si el punto pertenece a la gráfica.

### E1 · Ej. 1a — Tangente a una curva implícita en x = 1
<!-- temas: TAN -->

> Indicar si es verdadera o falsa: la recta tangente a la gráfica de $x^3 y + x\,y^3 - x\,y = 8$ en $x = 1$ es paralela a $y = 1 + 2x$.

**El punto.** Con $x = 1$: $y + y^3 - y = 8$, o sea $y^3 = 8$ e $y = 2$. El punto es $(1;\,2)$.

**Derivando** respecto de $x$ (producto en cada término):

$$
3x^2 y + x^3 y' + y^3 + 3x\,y^2\,y' - y - x\,y' = 0
$$

En $(1;\,2)$: $6 + y' + 8 + 12\,y' - 2 - y' = 0 \Rightarrow 12 + 12\,y' = 0 \Rightarrow {\color{RoyalBlue}y' = -1}$.

La recta dada tiene pendiente 2: no son paralelas.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$ ($y'(1) = -1 \neq 2$). Coincide con la cátedra.

![](figuras/fig_tan_e1.png)

**Si cambian los datos.** El método es siempre el mismo; lo único que cambia es el punto. Si dan solo $x$ y la ecuación en $y$ tiene varias soluciones, hay varias tangentes, una por punto.

> [!CAUTION]
> **Ojo:** $(x^3 y)' = 3x^2 y + x^3 y'$, con los dos términos del producto. Olvidar el $3x^2 y$ es el error más común en implícitas.

### E2 · Ej. 1b — ¿Tangente horizontal en (0; 1)?
<!-- temas: TAN -->

> Indicar si es verdadera o falsa: en el punto $(0;\,1)$ la curva $x^2 y + \cos x \cdot \ln y - 3\,e^{xy} + 3 = 0$ tiene una recta tangente horizontal.

El punto está en la curva: $0 + 1 \cdot 0 - 3 + 3 = 0$. Derivando:

$$
2x\,y + x^2 y' - \mathrm{sen}\, x\,\ln y + \cos x\,\frac{y'}{y} - 3\,e^{xy}\,(y + x\,y') = 0
$$

En $(0;\,1)$: $0 + 0 - 0 + y' - 3 \cdot 1 \cdot (1 + 0) = 0 \Rightarrow {\color{RoyalBlue}y' = 3}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$: la pendiente es 3, no 0. Coincide con la cátedra.

![](figuras/fig_tan_e2.png)

**Si cambian los datos.** Para que fuera horizontal haría falta $y' = 0$. Con $c\,e^{xy}$ en lugar de $3\,e^{xy}$, en $(0;\,1)$ queda $y' = c$.

> [!CAUTION]
> **Ojo:** $(e^{xy})' = e^{xy} \cdot (xy)' = e^{xy}\,(y + x\,y')$, cadena y producto a la vez.

### E4 · Ej. 1a, 1b y Ej. 3 — Implícita, intersección con la tangente y coeficientes
<!-- temas: TAN -->

> 1a) La recta tangente al gráfico de $x^5 + y^5 + 2x\,y = 0$ en el punto $(-1;\,-1)$ es paralela a $x + y = 3$.
> 1b) La función $f(x) = x^3$ y su recta tangente en $x = 1$ solo tienen como punto de intersección ese punto de tangencia.
> 3) Determinar $a$, $b$ y $c$ de modo que $y = ax^2 + bx + c$ pase por $(1;\,3)$ y sea tangente a la recta $4x + y - 8 = 0$ en $x = 2$.

**1a.** El punto cumple $-1 - 1 + 2 = 0$. Derivando: $5x^4 + 5y^4\,y' + 2y + 2x\,y' = 0$. En $(-1;\,-1)$: $5 + 5y' - 2 - 2y' = 0 \Rightarrow y' = -1$. La recta $x + y = 3$ es $y = -x + 3$, pendiente $-1$. La tangente es $y = -x - 2$: distinta y paralela. ${\color{ForestGreen}\boxed{\text{Verdadero}}}$.

**1b.** $f(1) = 1$, $f'(1) = 3$: tangente $y = 3x - 2$. Intersección: $x^3 = 3x - 2 \Rightarrow x^3 - 3x + 2 = 0$. Se sabe que $x = 1$ es raíz **doble** (es el punto de tangencia), así que $(x - 1)^2 = x^2 - 2x + 1$ divide al polinomio:

$$
x^3 - 3x + 2 = (x - 1)^2\,(x + 2)
$$

Hay otro punto de corte, $x = -2$, el punto $(-2;\,-8)$. ${\color{ForestGreen}\boxed{\text{Falso}}}$.

**3.** La recta es $y = 8 - 4x$: en $x = 2$ vale 0 y su pendiente es $-4$. Con $y' = 2ax + b$, las tres condiciones son:

$$
\begin{cases} a + b + c = 3 & \text{pasa por } (1;\,3) \\ 4a + 2b + c = 0 & \text{pasa por } (2;\,0) \\ 4a + b = -4 & \text{pendiente } -4 \text{ en } x = 2 \end{cases}
$$

Restando las dos primeras: $3a + b = -3$. Restando esta de la tercera: $a = -1$. Entonces $b = 0$ y $c = 4$.

> [!TIP]
> **Respuesta:** 1a) Verdadero; 1b) Falso (también corta en $(-2;\,-8)$); 3) ${\color{ForestGreen}\boxed{a = -1,\ b = 0,\ c = 4}}$. Coincide con la cátedra.

![](figuras/fig_tan_e4.png)

**Si cambian los datos.** En el 1b, para cualquier cúbica la tangente corta de nuevo salvo en el punto de inflexión: allí la raíz es triple. En el 3, «tangente a la recta en $x_0$» siempre da dos ecuaciones (valor y pendiente), más una por cada punto de paso.

> [!CAUTION]
> **Ojo:** en el 3 se olvida a menudo que el punto de tangencia $(2;\,0)$ **también** está en la parábola: es una ecuación más, no solo la pendiente.

### E5 · Ej. 1b y Ej. 5 — Derivada logarítmica; tangente paralela
<!-- temas: TAN -->

> 1b) $f(x) = (x + 1)^{\mathrm{sen}\, x} - 4x^2 + x + 1$ tiene en $x = 0$ una recta tangente paralela al eje $x$.
> 5) Hallar la ecuación de la recta tangente al gráfico de $f(x) = \frac{5}{2}x + \frac{2}{3 - x}$ en $x = x_0$ ($x_0 \neq 3$) que es paralela a la recta tangente al gráfico de $f$ en $x = 1$.

**1b.** Para $g = (x + 1)^{\mathrm{sen}\, x}$, derivada logarítmica: $\ln g = \mathrm{sen}\, x \cdot \ln(x + 1)$, entonces

$$
g'(x) = (x + 1)^{\mathrm{sen}\, x}\left[\cos x\,\ln(x + 1) + \frac{\mathrm{sen}\, x}{x + 1}\right] \quad\Longrightarrow\quad g'(0) = 1 \cdot [1 \cdot 0 + 0] = 0
$$

$f'(0) = g'(0) - 8 \cdot 0 + 1 = {\color{RoyalBlue}1}$. La tangente en $(0;\,2)$ tiene pendiente 1. ${\color{ForestGreen}\boxed{\text{Falso}}}$.

**5.** $f'(x) = \frac{5}{2} + \frac{2}{(3 - x)^2}$ (la derivada de $\frac{2}{3 - x} = 2\,(3 - x)^{-1}$ es $-2\,(3 - x)^{-2} \cdot (-1)$). Entonces $f'(1) = \frac{5}{2} + \frac{2}{4} = {\color{RoyalBlue}3}$. Se busca otro $x_0$ con la misma pendiente:

$$
\frac{5}{2} + \frac{2}{(3 - x_0)^2} = 3 \;\Rightarrow\; (3 - x_0)^2 = 4 \;\Rightarrow\; 3 - x_0 = \pm 2 \;\Rightarrow\; x_0 = 1 \text{ o } x_0 = 5
$$

$x_0 = 1$ es el mismo punto; el pedido es $x_0 = 5$, con $f(5) = \frac{25}{2} - 1 = \frac{23}{2}$.

> [!TIP]
> **Respuesta:** 1b) Falso; 5) ${\color{ForestGreen}\boxed{y = 3\,(x - 5) + \tfrac{23}{2}}}$, o sea $y = 3x - \frac{7}{2}$. Coincide con la cátedra.

![](figuras/fig_tan_e5.png)

**Si cambian los datos.** En el 5, $f'$ depende de $(3 - x)^2$, que toma el mismo valor en puntos simétricos respecto de $x = 3$: la otra solución es siempre $x_0 = 6 - x_1$, con $x_1$ el punto dado.

> [!CAUTION]
> **Ojo:** $(x + 1)^{\mathrm{sen}\, x}$ no se deriva como potencia ($\mathrm{sen}\, x \cdot (x + 1)^{\mathrm{sen}\, x - 1}$) ni como exponencial: lleva los dos términos de la derivada logarítmica.

### E6 · Ej. 3 — Tangentes a 4x − x² que pasan por (2; 5)
<!-- temas: TAN -->

> Indicar las ecuaciones de las rectas tangentes a la gráfica de $f(x) = 4x - x^2$ que pasan por el punto $(2;\,5)$. Graficar.

$f(2) = 4 \neq 5$: el punto no está en la gráfica (está arriba del vértice). Con $f'(a) = 4 - 2a$:

$$
\begin{aligned}
5 &= (4a - a^2) + (4 - 2a)(2 - a) = 4a - a^2 + 8 - 8a + 2a^2 = a^2 - 4a + 8 \\
0 &= a^2 - 4a + 3 \;\Rightarrow\; {\color{RoyalBlue}a = 1 \text{ o } a = 3}
\end{aligned}
$$

$a = 1$: $f(1) = 3$, $f'(1) = 2$, $y = 2x + 1$. $a = 3$: $f(3) = 3$, $f'(3) = -2$, $y = -2x + 9$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{y = 2x + 1}}$ e ${\color{ForestGreen}\boxed{y = -2x + 9}}$. Coincide con la cátedra.

![](figuras/fig_tan_e6.png)

**Si cambian los datos.** Para una parábola, desde un punto **exterior** (del lado convexo) salen dos tangentes; desde un punto del lado de adentro, ninguna: la ecuación en $a$ no tiene raíces reales.

> [!CAUTION]
> **Ojo:** al desarrollar $(4 - 2a)(2 - a) = 8 - 4a - 4a + 2a^2$, son cuatro productos.

### E7 · Ej. 3 — Intersección de las tangentes a una circunferencia
<!-- temas: TAN -->

> Determinar el punto de intersección de las tangentes que pueden trazarse a la gráfica de $x^2 + y^2 = 25$ en los puntos cuya abscisa es $x_0 = -3$.

Con $x = -3$: $y^2 = 16$, $y = \pm 4$. Dos puntos: $(-3;\,4)$ y $(-3;\,-4)$. Derivando implícitamente: $2x + 2y\,y' = 0 \Rightarrow y' = -\frac{x}{y}$.

- En $(-3;\,4)$: $y' = \frac{3}{4}$; tangente $y = 4 + \frac{3}{4}(x + 3)$.
- En $(-3;\,-4)$: $y' = -\frac{3}{4}$; tangente $y = -4 - \frac{3}{4}(x + 3)$.

Igualando: $4 + \frac{3}{4}(x + 3) = -4 - \frac{3}{4}(x + 3) \Rightarrow \frac{3}{2}(x + 3) = -8 \Rightarrow x + 3 = -\frac{16}{3} \Rightarrow x = -\frac{25}{3}$, con $y = 0$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\left(-\tfrac{25}{3};\,0\right)}}$. Coincide con la cátedra.

![](figuras/fig_tan_e7.png)

**Si cambian los datos.** En $x^2 + y^2 = r^2$ con abscisa $x_0$, las tangentes se cortan en $\left(\frac{r^2}{x_0};\,0\right)$, por la simetría respecto del eje $x$.

> [!CAUTION]
> **Ojo:** «la abscisa es $-3$» da **dos** puntos de la circunferencia. Si se toma solo $y = 4$ hay una sola tangente y no hay intersección que calcular.

### E8 · Ej. 1b y Ej. 3 — Recta normal; tangente común
<!-- temas: TAN -->

> 1b) La recta normal a $x^3 - 3x\,y^2 + y^3 = 1$ en el punto $(2;\,-1)$ pasa por el punto $(5;\,4)$.
> 3) Dadas $f(x) = 2x^3 + x^2 + 3x$ y $g(x) = -2x^2 + 3x + 1$, analizar la posibilidad de que tengan alguna recta tangente común en algún punto de sus gráficas. En caso afirmativo, encontrar su ecuación.

**1b.** El punto cumple $8 - 6 - 1 = 1$. Derivando: $3x^2 - 3y^2 - 6x\,y\,y' + 3y^2\,y' = 0$. En $(2;\,-1)$: $12 - 3 + 12\,y' + 3\,y' = 0 \Rightarrow y' = -\frac{3}{5}$. La normal tiene pendiente $\frac{5}{3}$: $y = -1 + \frac{5}{3}(x - 2)$. En $x = 5$: $y = -1 + 5 = 4$. ${\color{ForestGreen}\boxed{\text{Verdadero}}}$.

**3.** Tangente común en un punto: mismo valor y misma pendiente en el mismo $x$. Con $f'(x) = 6x^2 + 2x + 3$ y $g'(x) = -4x + 3$:

$$
6x^2 + 2x + 3 = -4x + 3 \;\Rightarrow\; 6x^2 + 6x = 0 \;\Rightarrow\; x = 0 \text{ o } x = -1
$$

En $x = 0$: $f(0) = 0 \neq g(0) = 1$, no es punto común. En $x = -1$: $f(-1) = -2 + 1 - 3 = -4$ y $g(-1) = -2 - 3 + 1 = -4$. Pendiente $g'(-1) = 7$.

> [!TIP]
> **Respuesta:** 1b) Verdadero; 3) sí, en $(-1;\,-4)$: ${\color{ForestGreen}\boxed{y = 7x + 3}}$. Coincide con la cátedra.

![](figuras/fig_tan_e8.png)

**Si cambian los datos.** Si ningún $x$ con pendientes iguales diera también valores iguales, la respuesta sería «no tienen tangente común en un punto común».

> [!CAUTION]
> **Ojo:** en el 1b, la pendiente de la normal es $-\frac{1}{y'} = \frac{5}{3}$, no $\frac{3}{5}$ ni $-\frac{5}{3}$. Y en el 3, igualar solo las derivadas no alcanza: hay que verificar que el punto sea común.

### T1 · Ej. 4 — Derivada logarítmica contra derivada implícita
<!-- temas: TAN -->

> Demostrar que la recta tangente al gráfico de $f(x) = x^3 - x + 3\,x^{2x - 2}$ en el punto $(1;\,3)$ es paralela a la recta tangente al gráfico de la curva definida implícitamente por $x^2 - \ln(x\,y) + \frac{1}{4}y^2 - \frac{5}{4} = 0$ en el punto $(1;\,1)$.

**Tangente a $f$.** $f(1) = 1 - 1 + 3 = 3$. Para $h = x^{2x - 2}$: $\ln h = (2x - 2)\ln x$, entonces

$$
h'(x) = x^{2x - 2}\left[2\ln x + \frac{2x - 2}{x}\right] \quad\Longrightarrow\quad h'(1) = 1 \cdot [0 + 0] = 0
$$

$f'(1) = 3 - 1 + 3 \cdot 0 = {\color{RoyalBlue}2}$.

**Tangente a la curva.** El punto cumple $1 - 0 + \frac{1}{4} - \frac{5}{4} = 0$. Con $\ln(xy) = \ln x + \ln y$:

$$
2x - \frac{1}{x} - \frac{y'}{y} + \frac{1}{2}\,y\,y' = 0 \quad\xrightarrow{(1;\,1)}\quad 2 - 1 - y' + \frac{1}{2}\,y' = 0 \;\Rightarrow\; {\color{RoyalBlue}y' = 2}
$$

Las pendientes son iguales y las rectas, $y = 2x + 1$ e $y = 2x - 1$, son distintas: paralelas.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{las dos pendientes valen 2}}}$. Coincide con la cátedra.

**T2 · Ej. 5** (abreviado). $f(x) = 2\,x^{3x - 3} - x^2 + 4x$ en $(1;\,5)$: con $h = x^{3x - 3}$, $h'(1) = 1 \cdot [3\ln 1 + 0] = 0$, así que $f'(1) = 0 - 2 + 4 = 2$. La curva $\frac{1}{4}y^2 - \frac{5}{4} - \ln(xy) + x^2 = 0$ es la misma del T1 (los términos en otro orden): $y' = 2$ en $(1;\,1)$. ${\color{ForestGreen}\boxed{\text{paralelas, pendiente 2}}}$, igual que la cátedra.

![](figuras/fig_tan_t1.png)

**Si cambian los datos.** Para $x^{k(x - 1)}$ la derivada en $x = 1$ siempre es 0: $\ln 1 = 0$ y $x - 1 = 0$ anulan los dos términos.

> [!CAUTION]
> **Ojo:** «$x^{2x - 2}$ derivada $= (2x - 2)\,x^{2x - 3}$» es aplicar la regla de la potencia donde no corresponde. Hace falta derivada logarítmica.

<!-- salto-pagina -->

## Tema 6 — Teoremas de Rolle y Lagrange

### Lo que hay que saber

**Teorema de Rolle.** Si $f$ es

1. continua en $[a;\,b]$,
2. derivable en $(a;\,b)$ y
3. $f(a) = f(b)$,

entonces existe $c \in (a;\,b)$ con $f'(c) = 0$: hay al menos un punto con tangente horizontal.

**Teorema de Lagrange (del valor medio).** Si $f$ es continua en $[a;\,b]$ y derivable en $(a;\,b)$, existe $c \in (a;\,b)$ con

$$
f'(c) = \frac{f(b) - f(a)}{b - a}
$$

Hay un punto donde la tangente es paralela a la secante que une los extremos. Rolle es el caso $f(a) = f(b)$.

**Cómo se verifican las hipótesis.** Los puntos donde pueden fallar son siempre los mismos:

- donde la función **cambia de fórmula** (funciones por tramos): continuidad y derivabilidad ahí se estudian como en el Tema 4;
- **valores absolutos** $|x - a|$: continuos, pero con un «pico» no derivable en $a$;
- **raíces de índice impar** $\sqrt[3]{x}$: continuas, pero con tangente vertical en 0;
- puntos **fuera del dominio** dentro del intervalo.

Si alguna hipótesis falla, el teorema **no se puede aplicar**, lo que no significa que el $c$ no exista: puede existir igual o no.

**Regla de L'Hôpital.** Es otro teorema de funciones derivables; está explicada en el Tema 4, donde más se usa.

### E1 · Ej. 2 — Hipótesis de Lagrange para una función por tramos
<!-- temas: ROL CONT -->

> Analizar si $f(x) = \begin{cases} 3x^2 & \text{si } x \le 0 \\[1ex] \dfrac{\ln(3x^2 + 1)}{2x} & \text{si } x > 0 \end{cases}$ verifica las hipótesis del teorema de Lagrange en el intervalo $[-2;\,1]$.

Cada tramo es continuo y derivable donde está definido (el $2x$ del denominador no se anula para $x > 0$). El único punto dudoso es $x = 0$.

**Continuidad en 0.** $f(0) = 0$ y por izquierda el límite es 0. Por derecha, con $u = 3x^2$:

$$
\lim_{x \to 0^+} \frac{\ln(1 + 3x^2)}{2x} = \lim_{x \to 0^+} \frac{\ln(1 + 3x^2)}{3x^2} \cdot \frac{3x^2}{2x} = 1 \cdot 0 = 0
$$

Es continua en 0, así que es continua en $[-2;\,1]$.

**Derivabilidad en 0.** $f'_-(0) = 6 \cdot 0 = 0$. Por derecha:

$$
f'_+(0) = \lim_{h \to 0^+} \frac{\frac{\ln(1 + 3h^2)}{2h} - 0}{h} = \lim_{h \to 0^+} \frac{\ln(1 + 3h^2)}{3h^2} \cdot \frac{3}{2} = {\color{RoyalBlue}\frac{3}{2}}
$$

$f'_-(0) = 0 \neq \frac{3}{2} = f'_+(0)$: no es derivable en $0 \in (-2;\,1)$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{No verifica las hipótesis}}}$: es continua en $[-2;\,1]$ pero no es derivable en $x = 0$ (punto anguloso). Coincide con la cátedra.

![](figuras/fig_rol_e1.png)

**Si cambian los datos.** Si el intervalo fuera $[0{,}5;\,2]$ (sin el 0 adentro), las hipótesis se cumplirían. Y si fuera $[0;\,1]$, también: la derivabilidad se pide solo en el **abierto** $(0;\,1)$.

> [!CAUTION]
> **Ojo:** continuidad sola no alcanza. Lagrange pide las **dos** hipótesis y hay que verificar las dos.

### E5 · Ej. 1a — Rolle sin la hipótesis de derivabilidad
<!-- temas: ROL -->

> Indicar si es verdadera o falsa: si $f$ es una función continua en un intervalo $[a;\,b]$ y $f(a) = f(b)$, entonces $\exists\, c \in (a;\,b) \,/\, f'(c) = 0$.

Falta la hipótesis de derivabilidad. Un **contraejemplo** alcanza para probar que es falsa: $f(x) = |x|$ en $[-2;\,2]$. Es continua y $f(-2) = f(2) = 2$, pero $f'(x) = -1$ para $x < 0$, $f'(x) = 1$ para $x > 0$ y en $x = 0$ no existe. Ningún $c$ cumple $f'(c) = 0$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{Falso}}}$, con el contraejemplo $f(x) = |x|$ en $[-2;\,2]$. Coincide con la cátedra.

![](figuras/fig_rol_e5.png)

**Si cambian los datos.** Si el enunciado agregara «derivable en $(a;\,b)$», sería exactamente Rolle y por lo tanto verdadero (se justifica citando el teorema).

> [!CAUTION]
> **Ojo:** para un «falso» hace falta un contraejemplo concreto, con la función, el intervalo y por qué falla. Para un «verdadero» general, un ejemplo no alcanza: hay que citar un teorema.

<!-- salto-pagina -->

## Tema 7 — Estudio de funciones

### Lo que hay que saber

**Crecimiento.** En un intervalo donde $f' > 0$, $f$ crece; donde $f' < 0$, decrece.

**Puntos críticos.** Son los $x$ **del dominio** donde $f'(x) = 0$ o $f'(x)$ no existe. Ahí puede haber extremos relativos: si $f'$ pasa de $+$ a $-$, hay un **máximo**; de $-$ a $+$, un **mínimo**. Si no cambia de signo, no hay extremo.

**Concavidad.** Donde $f'' > 0$, la concavidad es **positiva** (la gráfica tiene forma de $\cup$, queda por encima de sus tangentes); donde $f'' < 0$, **negativa** ($\cap$).

**Puntos de inflexión.** Son los puntos **del dominio** donde $f$ es continua y la concavidad cambia. Los candidatos son los $x$ con $f''(x) = 0$ o $f''$ no definida; hay que comprobar el cambio de signo.

**Procedimiento.**

1. **Dominio.** Restricciones: denominador $\neq 0$, $\ln(\ldots) > 0$, raíz par $\ge 0$ (o $> 0$ si está en un denominador).
2. **$f'$ factorizada.** Sacar factor común todo lo que se pueda; los factores siempre positivos ($e^x$, $x^2$, $x^{3/2}$ con $x > 0$) no cambian el signo y se descartan.
3. **Tabla de signos** de $f'$: los intervalos se cortan en los puntos críticos **y** en los puntos que no están en el dominio.
4. **$f''$ factorizada** y su tabla de signos, igual que en 3.
5. Responder con intervalos abiertos.

**Dos detalles que se repiten.** (a) Con logaritmos, la ecuación $a\ln x + b = 0$ da $x = e^{-b/a}$. (b) Si en $x = 0$ la función es continua pero la derivada no existe (raíces cúbicas), $x = 0$ igual es candidato: hay que mirar el signo a cada lado.

**Cuidado con «crece en $(-\infty;\,0) \cup (0;\,1)$».** Si $0$ no está en el dominio, la función crece (o decrece) en **cada** intervalo, pero no necesariamente «en la unión». Las respuestas de la cátedra usan la unión como forma de listar los intervalos; conviene escribirlos separados por «y».

### R · Ej. 5 (= E3 · Ej. 5) — ln(x² + 4x − 5)
<!-- temas: EST -->

> Indicar el dominio, los intervalos de crecimiento y decrecimiento, y los intervalos de concavidad positiva y negativa de $f(x) = \ln(x^2 + 4x - 5)$.

**Dominio.** $x^2 + 4x - 5 = (x + 5)(x - 1) > 0$: es una parábola con ramas hacia arriba y raíces $-5$ y $1$, positiva fuera de las raíces. ${\color{RoyalBlue}D_f = (-\infty;\,-5) \cup (1;\,+\infty)}$.

**Crecimiento.** Por la cadena:

$$
f'(x) = \frac{2x + 4}{x^2 + 4x - 5}
$$

En el dominio el denominador es positivo, así que el signo es el de $2x + 4$, que se anula en $x = -2$, **fuera** del dominio. En $(-\infty;\,-5)$, $2x + 4 < 0$; en $(1;\,+\infty)$, $2x + 4 > 0$.

**Concavidad.** Por el cociente:

$$
f''(x) = \frac{2\,(x^2 + 4x - 5) - (2x + 4)^2}{(x^2 + 4x - 5)^2} = \frac{2x^2 + 8x - 10 - 4x^2 - 16x - 16}{(x^2 + 4x - 5)^2} = {\color{RoyalBlue}\frac{-2\,(x^2 + 4x + 13)}{(x^2 + 4x - 5)^2}}
$$

$x^2 + 4x + 13$ tiene discriminante $16 - 52 < 0$: es siempre positivo. Entonces $f'' < 0$ en todo el dominio.

> [!TIP]
> **Respuesta:** $D_f = (-\infty;\,-5) \cup (1;\,+\infty)$; ${\color{ForestGreen}\boxed{\text{decrece en } (-\infty;\,-5),\ \text{crece en } (1;\,+\infty)}}$; ${\color{ForestGreen}\boxed{\text{concavidad negativa en todo el dominio}}}$, positiva en ningún intervalo. Coincide con la cátedra.

![](figuras/fig_est_r.png)

**Si cambian los datos.** $\ln(\text{cuadrática})$ con la cuadrática positiva fuera de sus raíces siempre tiene concavidad negativa: el logaritmo «aplana» y nunca alcanza a dar vuelta la curvatura.

> [!CAUTION]
> **Ojo:** en el parcial no se llegó al numerador $-2x^2 - 8x - 26$ de $f''$: salieron raíces $-4 \pm \sqrt{3}$ y un falso punto de inflexión en $-4 - \sqrt{3}$. Al restar $(2x + 4)^2$, desarrollar el cuadrado **completo** ($4x^2 + 16x + 16$) y restar los tres términos.

### E1 · Ej. 4 — e^x / x
<!-- temas: EST -->

> Indicar el dominio, los intervalos de crecimiento y decrecimiento, los intervalos de concavidad positiva y negativa de $f(x) = \frac{e^x}{x}$.

$D_f = \mathbb{R} - \{0\}$.

$$
f'(x) = \frac{e^x\,x - e^x}{x^2} = \frac{e^x\,(x - 1)}{x^2}
$$

$e^x > 0$ y $x^2 > 0$: el signo es el de $x - 1$. Decrece en $(-\infty;\,0)$ y en $(0;\,1)$; crece en $(1;\,+\infty)$. Mínimo relativo en $(1;\,e)$.

Derivando $f' = e^x\,(x - 1)\,x^{-2}$ como producto de tres factores:

$$
f''(x) = \frac{e^x\,(x - 1)}{x^2} + \frac{e^x}{x^2} - \frac{2\,e^x\,(x - 1)}{x^3} = \frac{e^x\,\big[x\,(x - 1) + x - 2\,(x - 1)\big]}{x^3} = {\color{RoyalBlue}\frac{e^x\,(x^2 - 2x + 2)}{x^3}}
$$

$x^2 - 2x + 2$ tiene discriminante $4 - 8 < 0$: siempre positivo. El signo de $f''$ es el de $x^3$, o sea el de $x$.

> [!TIP]
> **Respuesta:** $D_f = \mathbb{R} - \{0\}$; ${\color{ForestGreen}\boxed{\text{decrece en } (-\infty;\,0) \text{ y } (0;\,1);\ \text{crece en } (1;\,+\infty)}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (-\infty;\,0);\ \text{conc.} > 0 \text{ en } (0;\,+\infty)}}$. Coincide con la cátedra.

![](figuras/fig_est_e1.png)

**Si cambian los datos.** Con $\frac{e^{kx}}{x}$, $f' = \frac{e^{kx}(kx - 1)}{x^2}$ y el mínimo pasa a $x = \frac{1}{k}$.

> [!CAUTION]
> **Ojo:** en $x = 0$ cambia la concavidad, pero **no** hay punto de inflexión: $0$ no está en el dominio.

### E2 · Ej. 5 — 3x por la raíz cúbica de x², menos 5x
<!-- temas: EST -->

> Indicar los intervalos de crecimiento y decrecimiento, de concavidad positiva y negativa de $f(x) = 3x \cdot \sqrt[3]{x^2} - 5x$.

Con potencias: $f(x) = 3x \cdot x^{2/3} - 5x = 3x^{5/3} - 5x$, $D_f = \mathbb{R}$.

$$
f'(x) = 5x^{2/3} - 5 = 5\,\big(x^{2/3} - 1\big)
$$

$x^{2/3} = \big(\sqrt[3]{x}\big)^2 = 1$ si $x = \pm 1$, y es mayor que 1 si $|x| > 1$. Crece en $(-\infty;\,-1)$ y $(1;\,+\infty)$; decrece en $(-1;\,1)$. Máximo en $(-1;\,2)$ y mínimo en $(1;\,-2)$.

$$
f''(x) = \frac{10}{3}\,x^{-1/3} = \frac{10}{3\sqrt[3]{x}}
$$

No existe en $x = 0$ (candidato), es negativa para $x < 0$ y positiva para $x > 0$. Como $f$ es continua en 0 y la concavidad cambia, $(0;\,0)$ es punto de inflexión.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{crece en } (-\infty;\,-1) \text{ y } (1;\,+\infty);\ \text{decrece en } (-1;\,1)}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (-\infty;\,0);\ \text{conc.} > 0 \text{ en } (0;\,+\infty)}}$. Coincide con la cátedra.

![](figuras/fig_est_e2.png)

**Si cambian los datos.** Pasar raíces a exponentes fraccionarios antes de derivar evita la regla del producto: $x \cdot x^{2/3} = x^{5/3}$.

> [!CAUTION]
> **Ojo:** a diferencia del E1, acá $x = 0$ **sí** está en el dominio: el cambio de concavidad ahí es un punto de inflexión aunque $f''(0)$ no exista.

### E4 · Ej. 5 — ln x / x
<!-- temas: EST -->

> Indicar el dominio, los intervalos de crecimiento y decrecimiento, y los intervalos de concavidad positiva y negativa de $f(x) = \frac{\ln x}{x}$.

$D_f = (0;\,+\infty)$.

$$
f'(x) = \frac{\frac{1}{x}\cdot x - \ln x}{x^2} = \frac{1 - \ln x}{x^2}
$$

Se anula en $\ln x = 1$, $x = e$. Crece en $(0;\,e)$, decrece en $(e;\,+\infty)$; máximo en $\left(e;\,\frac{1}{e}\right)$.

$$
f''(x) = \frac{-\frac{1}{x}\cdot x^2 - (1 - \ln x)\cdot 2x}{x^4} = \frac{-x - 2x + 2x\ln x}{x^4} = {\color{RoyalBlue}\frac{2\ln x - 3}{x^3}}
$$

Se anula en $\ln x = \frac{3}{2}$, $x = e^{3/2}$. Negativa antes, positiva después.

> [!TIP]
> **Respuesta:** $D_f = (0;\,+\infty)$; ${\color{ForestGreen}\boxed{\text{crece en } (0;\,e),\ \text{decrece en } (e;\,+\infty)}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (0;\,e^{3/2}),\ \text{conc.} > 0 \text{ en } (e^{3/2};\,+\infty)}}$. Coincide con la cátedra.

![](figuras/fig_est_e4.png)

**Si cambian los datos.** Para $\frac{\ln x}{x^k}$: $f' = \frac{1 - k\ln x}{x^{k+1}}$, máximo en $x = e^{1/k}$. Con $k = \frac{1}{2}$ es el E5 · Ej. 3.

> [!CAUTION]
> **Ojo:** en el cociente, la derivada de $\ln x$ por $x$ da $\frac{1}{x}\cdot x = 1$; no hay que dejarla como $\frac{x}{x}$ sin simplificar, porque complica $f''$.

### E5 · Ej. 3 y E8 · Ej. 4 — ln x / √x y su trasladada
<!-- temas: EST -->

> E5 · 3) Hallar los intervalos de crecimiento, decrecimiento, concavidad positiva y concavidad negativa de $f(x) = \frac{\ln x}{\sqrt{x}}$.
> E8 · 4) Ídem para $f(x) = \frac{\ln(x - 1)}{\sqrt{x - 1}}$.

**E5.** $D_f = (0;\,+\infty)$. Con $f = \ln x \cdot x^{-1/2}$ (producto):

$$
f'(x) = \frac{1}{x}\,x^{-1/2} - \frac{1}{2}\ln x\,x^{-3/2} = x^{-3/2}\left(1 - \frac{\ln x}{2}\right) = \frac{2 - \ln x}{2\,x^{3/2}}
$$

Se anula en $x = e^2$: crece en $(0;\,e^2)$, decrece en $(e^2;\,+\infty)$. Derivando $f' = \frac{1}{2}\,(2 - \ln x)\,x^{-3/2}$:

$$
f''(x) = \frac{1}{2}\left[-\frac{1}{x}\,x^{-3/2} - \frac{3}{2}\,(2 - \ln x)\,x^{-5/2}\right] = \frac{1}{2}\,x^{-5/2}\left[-1 - 3 + \frac{3}{2}\ln x\right] = {\color{RoyalBlue}\frac{3\ln x - 8}{4\,x^{5/2}}}
$$

Se anula en $\ln x = \frac{8}{3}$, $x = e^{8/3}$: concavidad negativa en $(0;\,e^{8/3})$, positiva en $(e^{8/3};\,+\infty)$.

**E8.** Es la misma función con $x - 1$ en lugar de $x$: la gráfica corrida una unidad a la derecha. $D_f = (1;\,+\infty)$; todos los puntos se suman 1.

> [!TIP]
> **Respuesta E5:** ${\color{ForestGreen}\boxed{\text{crece en } (0;\,e^2),\ \text{decrece en } (e^2;\,+\infty)}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (0;\,e^{8/3}),\ > 0 \text{ en } (e^{8/3};\,+\infty)}}$.
>
> **Respuesta E8:** ${\color{ForestGreen}\boxed{\text{crece en } (1;\,1 + e^2),\ \text{decrece en } (1 + e^2;\,+\infty)}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (1;\,1 + e^{8/3}),\ > 0 \text{ después}}}$.
>
> Las dos coinciden con la cátedra ($\sqrt[3]{e^8} = e^{8/3}$).

![](figuras/fig_est_e5.png)

**Si cambian los datos.** Reconocer una traslación ahorra todo el trabajo: si $g(x) = f(x - k)$, cada intervalo de $f$ se corre $k$.

> [!CAUTION]
> **Ojo:** $\frac{d}{dx}x^{-1/2} = -\frac{1}{2}x^{-3/2}$; el exponente baja **una** unidad: $-\frac{1}{2} - 1 = -\frac{3}{2}$.

### E6 · Ej. 2 — x² + sen(2x) en [0; π]
<!-- temas: EST -->

> Indicar el intervalo de concavidad positiva y el de concavidad negativa y los puntos de inflexión, si existen, de $f: [0;\,\pi] \to \mathbb{R}$, $f(x) = x^2 + \mathrm{sen}(2x)$.

$$
f'(x) = 2x + 2\cos(2x) \qquad f''(x) = 2 - 4\,\mathrm{sen}(2x)
$$

$f'' = 0 \iff \mathrm{sen}(2x) = \frac{1}{2}$. Con $x \in [0;\,\pi]$, el ángulo $2x$ recorre $[0;\,2\pi]$ y el seno vale $\frac{1}{2}$ en $2x = \frac{\pi}{6}$ y $2x = \frac{5\pi}{6}$:

$$
{\color{RoyalBlue}x = \frac{\pi}{12}} \qquad {\color{RoyalBlue}x = \frac{5\pi}{12}}
$$

Entre ellas $\mathrm{sen}(2x) > \frac{1}{2}$ y $f'' < 0$ (por ejemplo, en $x = \frac{\pi}{4}$: $f'' = 2 - 4 = -2$). Fuera, $f'' > 0$ (en $x = \frac{\pi}{2}$: $f'' = 2 - 0 = 2$).

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{conc.} > 0 \text{ en } \left(0;\,\tfrac{\pi}{12}\right) \text{ y } \left(\tfrac{5\pi}{12};\,\pi\right);\ \text{conc.} < 0 \text{ en } \left(\tfrac{\pi}{12};\,\tfrac{5\pi}{12}\right)}}$; puntos de inflexión en $x = \frac{\pi}{12}$ y $x = \frac{5\pi}{12}$.

![](figuras/fig_est_e6.png)

**Discrepancia con la cátedra.** La respuesta del campus dice $\left(0;\,\frac{\pi}{2}\right) \cup \left(\frac{5}{12}\pi;\,\pi\right)$ y un punto de inflexión en $\frac{\pi}{2}$. Es una errata: el intervalo negativo que da, $\left(\frac{\pi}{2};\,\frac{5}{12}\pi\right)$, tiene el extremo izquierdo mayor que el derecho, y $f''\left(\frac{\pi}{2}\right) = 2 > 0$ no es cero. El valor correcto es $\frac{\pi}{12}$.

**Si cambian los datos.** Con $\mathrm{sen}(kx)$, el ángulo $kx$ recorre $[0;\,k\pi]$ y hay que listar **todas** las soluciones de la ecuación trigonométrica en ese rango.

> [!CAUTION]
> **Ojo:** al resolver $\mathrm{sen}(2x) = \frac{1}{2}$ se buscan los ángulos $2x$ y **después** se divide por 2. Si se olvida la segunda solución del seno ($\pi - \frac{\pi}{6}$), se pierde un punto de inflexión.

### E7 · Ej. 2 — x por (raíz cúbica de x, menos 2)
<!-- temas: EST -->

> Dada $f(x) = x\cdot\left(\sqrt[3]{x} - 2\right)$: a) intervalos de crecimiento y decrecimiento y extremos relativos; b) intervalos de concavidad y puntos de inflexión.

$f(x) = x^{4/3} - 2x$, $D_f = \mathbb{R}$.

**a)** $f'(x) = \frac{4}{3}x^{1/3} - 2$. Se anula en $x^{1/3} = \frac{3}{2}$, o sea $x = \frac{27}{8}$. Como $x^{1/3}$ es creciente, $f' < 0$ antes y $f' > 0$ después. Mínimo en $x = \frac{27}{8}$, con $f\left(\frac{27}{8}\right) = \frac{27}{8}\left(\frac{3}{2} - 2\right) = -\frac{27}{16}$.

**b)** $f''(x) = \frac{4}{9}\,x^{-2/3} = \frac{4}{9\,\sqrt[3]{x^2}} > 0$ para $x \neq 0$. En $x = 0$ no existe, pero es positiva a los dos lados: no cambia la concavidad.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{\text{decrece en } \left(-\infty;\,\tfrac{27}{8}\right),\ \text{crece en } \left(\tfrac{27}{8};\,+\infty\right);\ \text{mínimo } \left(\tfrac{27}{8};\,-\tfrac{27}{16}\right)}}$. b) ${\color{ForestGreen}\boxed{\text{concavidad positiva en } \mathbb{R}}}$; no hay puntos de inflexión. Coincide con la cátedra.

![](figuras/fig_est_e7.png)

**Si cambian los datos.** Con $x\,(\sqrt[3]{x} - k)$: mínimo en $x = \left(\frac{3k}{4}\right)^3$.

> [!CAUTION]
> **Ojo:** $x = 0$ es candidato (allí no existe $f''$), pero sin cambio de signo no hay inflexión. Compararlo con el E2 · Ej. 5, donde sí cambia.

### T1 · Ej. 2 — x a la cuarta por ln x
<!-- temas: EST -->

> Dada $f(x) = x^4 \ln x$: a) intervalos de crecimiento y decrecimiento; b) intervalos de concavidad positiva y negativa.

$D_f = (0;\,+\infty)$.

$$
f'(x) = 4x^3 \ln x + x^4 \cdot \frac{1}{x} = x^3\,(4\ln x + 1) \qquad f''(x) = 12x^2\ln x + 4x^2 + 3x^2 = x^2\,(12\ln x + 7)
$$

$x^3 > 0$ y $x^2 > 0$ en el dominio. $4\ln x + 1 = 0 \iff x = e^{-1/4}$; $12\ln x + 7 = 0 \iff x = e^{-7/12}$.

> [!TIP]
> **Respuesta:** a) ${\color{ForestGreen}\boxed{\text{decrece en } (0;\,e^{-1/4}),\ \text{crece en } (e^{-1/4};\,+\infty)}}$. b) ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (0;\,e^{-7/12}),\ > 0 \text{ en } (e^{-7/12};\,+\infty)}}$. Coincide con la cátedra.

**T2 · Ej. 2** (abreviado). $f(x) = x^3 \ln x$: $f' = x^2\,(3\ln x + 1)$ y $f'' = x\,(6\ln x + 5)$. ${\color{ForestGreen}\boxed{\text{decrece en } (0;\,e^{-1/3}),\ \text{crece después}}}$; ${\color{ForestGreen}\boxed{\text{conc.} < 0 \text{ en } (0;\,e^{-5/6}),\ > 0 \text{ después}}}$, igual que la cátedra.

![](figuras/fig_est_t1.png)

**Si cambian los datos.** Para $x^n \ln x$: $f' = x^{n-1}(n\ln x + 1)$, crítico en $e^{-1/n}$; $f'' = x^{n-2}\big(n(n-1)\ln x + 2n - 1\big)$, inflexión en $e^{-(2n-1)/(n(n-1))}$.

> [!CAUTION]
> **Ojo:** al derivar $x^3\,(4\ln x + 1)$ como producto: $3x^2(4\ln x + 1) + x^3 \cdot \frac{4}{x} = 12x^2\ln x + 3x^2 + 4x^2$. El $\frac{4}{x}$ se simplifica con el $x^3$.

<!-- salto-pagina -->

## Tema 8 — Optimización

### Lo que hay que saber

Un problema de optimización pide el valor más grande o más chico de una magnitud (área, volumen, distancia, material) que depende de dos o más medidas atadas por una condición. El método es siempre el mismo:

1. **Dibujo y variables.** Nombrar cada medida con una letra.
2. **Función objetivo.** Escribir lo que hay que maximizar o minimizar en función de las variables.
3. **Vínculo.** Escribir la condición que las relaciona (perímetro fijo, material fijo, el punto está sobre la curva) y **despejar** una variable para que el objetivo quede en función de una sola.
4. **Dominio físico.** Qué valores tienen sentido: longitudes positivas, desigualdad triangular, el punto dentro de la región.
5. **Derivar e igualar a cero.** Los candidatos son los puntos críticos dentro del dominio.
6. **Justificar** que es máximo o mínimo: con el signo de $f'$ a cada lado o con el signo de $f''$.
7. **Responder lo que se pregunta**: a veces las dimensiones, a veces el valor óptimo, a veces el punto.

**Trucos que simplifican.**

- **Distancia:** se minimiza $d^2$ en lugar de $d$. La raíz es creciente, así que el mínimo está en el mismo punto y no hay que derivar una raíz.
- **Área con una raíz:** igual, se puede maximizar $A^2$.
- **Simetría:** si la figura es simétrica, los puntos óptimos vienen de a pares.
- Si el vínculo es una curva $y = f(x)$, el punto genérico es $(x;\,f(x))$ y todo queda en función de $x$.

**Fórmulas geométricas.** Área del triángulo $\frac{b\,h}{2}$; del rectángulo $b\,h$; volumen de un prisma $=$ área de la base $\times$ altura; cilindro: volumen $\pi r^2 h$, base $\pi r^2$, lateral $2\pi r h$; distancia entre $(x_1;\,y_1)$ y $(x_2;\,y_2)$: $\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$.

### R · Ej. 2 — Distancia mínima de (0; 6) a la hipérbola x² − y² = 16
<!-- temas: OPT -->

> Dada la curva $x^2 - y^2 = 16$ y el punto $P = (0;\,6)$, hallar el segmento de menor longitud que une el punto con la curva.

La curva es una hipérbola equilátera con vértices en $(\pm 4;\,0)$, simétrica respecto del eje $y$, donde está $P$.

**Objetivo y vínculo.** Para un punto $(x;\,y)$ de la curva, $d^2 = x^2 + (y - 6)^2$. Del vínculo, $x^2 = 16 + y^2$, que entra directo:

$$
D(y) = 16 + y^2 + (y - 6)^2 = 16 + y^2 + y^2 - 12y + 36 = {\color{RoyalBlue}2y^2 - 12y + 52}
$$

**Derivar.** $D'(y) = 4y - 12 = 0 \Rightarrow y = 3$. Como $D''(y) = 4 > 0$, es mínimo. Con $y = 3$: $x^2 = 25$, $x = \pm 5$, y $D(3) = 18 - 36 + 52 = 34$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{los segmentos de } P \text{ a } (5;\,3) \text{ y a } (-5;\,3)}}$, de longitud $d = \sqrt{34} \approx 5{,}83$.

![](figuras/fig_opt_r.png)

**Si cambian los datos.** Con $P = (0;\,k)$ y $x^2 - y^2 = c^2$: $D(y) = 2y^2 - 2ky + k^2 + c^2$, mínimo en $y = \frac{k}{2}$. Conviene despejar $x^2$ (no $y$) porque $x$ aparece solo al cuadrado en los dos lugares.

> [!CAUTION]
> **Ojo:** en el parcial no se llegó a $D(y) = 2y^2 - 12y + 52$. La clave es reemplazar $x^2 = 16 + y^2$ **entero**, sin sacar raíz, y desarrollar $(y - 6)^2$.

### E1 · Ej. 5 — Puntos de y = 4 − x² más cercanos a (0; 2)
<!-- temas: OPT -->

> Determinar el o los puntos de la curva $y = 4 - x^2$ más cercanos al punto $(0;\,2)$.

Punto genérico $(x;\,4 - x^2)$. Distancia al cuadrado:

$$
D(x) = x^2 + (4 - x^2 - 2)^2 = x^2 + (2 - x^2)^2 = x^2 + 4 - 4x^2 + x^4 = {\color{RoyalBlue}x^4 - 3x^2 + 4}
$$

$D'(x) = 4x^3 - 6x = 2x\,(2x^2 - 3) = 0 \Rightarrow x = 0$ o $x = \pm\sqrt{\frac{3}{2}}$. Comparando: $D(0) = 4$ y $D\left(\pm\sqrt{3/2}\right) = \frac{9}{4} - \frac{9}{2} + 4 = \frac{7}{4}$. En $x = 0$ hay un máximo relativo ($D'$ pasa de $+$ a $-$) y en $\pm\sqrt{3/2}$, mínimos.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\left(-\sqrt{\tfrac{3}{2}};\,\tfrac{5}{2}\right) \text{ y } \left(\sqrt{\tfrac{3}{2}};\,\tfrac{5}{2}\right)}}$, a distancia $\frac{\sqrt{7}}{2} \approx 1{,}32$. Coincide con la cátedra.

![](figuras/fig_opt_e1.png)

**Si cambian los datos.** Con $(0;\,k)$ y la misma parábola: $D = x^4 + (2k - 7)x^2 + (4 - k)^2$, con mínimos fuera del eje solo si $2k - 7 < 0$, o sea $k < \frac{7}{2}$. Si no, el más cercano es el vértice $(0;\,4)$.

> [!CAUTION]
> **Ojo:** el punto crítico $x = 0$ (el vértice) **no** es el más cercano: es un máximo relativo de la distancia. Siempre comparar los candidatos.

### E2 · Ej. 3 — Triángulo de área máxima bajo 5e^(−x)
<!-- temas: OPT -->

> Si $f(x) = 5\,e^{-x}$, pueden construirse $\forall x > 0$ triángulos con vértices en $(0;\,0)$, $(x;\,0)$ y $(x;\,f(x))$. Determinar el triángulo de área máxima.

Es un triángulo rectángulo con base $x$ y altura $f(x)$:

$$
A(x) = \frac{x \cdot 5\,e^{-x}}{2} \qquad A'(x) = \frac{5}{2}\left(e^{-x} - x\,e^{-x}\right) = \frac{5}{2}\,e^{-x}\,(1 - x)
$$

$A' = 0 \iff x = 1$; $A' > 0$ antes y $A' < 0$ después: máximo.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{vértices } (0;\,0),\ (1;\,0),\ \left(1;\,\tfrac{5}{e}\right)}}$, con área $\frac{5}{2e}$. Coincide con la cátedra.

![](figuras/fig_opt_e2.png)

**Si cambian los datos.** Con $c\,e^{-kx}$ el máximo está en $x = \frac{1}{k}$; el factor $c$ no lo mueve.

> [!CAUTION]
> **Ojo:** $(e^{-x})' = -e^{-x}$. Sin el signo, $A'$ no se anula nunca.

### E3 · Ej. 2 — El isósceles de perímetro 30 de mayor área es equilátero
<!-- temas: OPT -->

> Demostrar que, de todos los triángulos isósceles de perímetro 30 cm, el equilátero es el de mayor área.

Lados iguales $x$, base $b = 30 - 2x$. La altura sobre la base cae en su punto medio (Pitágoras con $x$ y $\frac{b}{2} = 15 - x$):

$$
h = \sqrt{x^2 - (15 - x)^2} = \sqrt{30x - 225} \qquad A(x) = (15 - x)\sqrt{30x - 225}
$$

**Dominio.** $b > 0 \Rightarrow x < 15$ y desigualdad triangular $2x > b \Rightarrow x > 7{,}5$.

**Maximizar $A^2$**, que evita la raíz: $A^2 = (15 - x)^2\,(30x - 225) = 15\,(15 - x)^2\,(2x - 15)$.

$$
\begin{aligned}
\frac{d}{dx}A^2 &= 15\left[-2\,(15 - x)(2x - 15) + 2\,(15 - x)^2\right] \\
&= 30\,(15 - x)\big[(15 - x) - (2x - 15)\big] = 30\,(15 - x)(30 - 3x)
\end{aligned}
$$

En el dominio $15 - x > 0$, así que el signo es el de $30 - 3x$: positivo si $x < 10$, negativo si $x > 10$. Máximo en $x = 10$, con base $b = 30 - 20 = 10$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{x = 10 \text{ cm},\ b = 10 \text{ cm}}}$: los tres lados iguales, equilátero. Coincide con la cátedra.

![](figuras/fig_opt_e3.png)

**Si cambian los datos.** Con perímetro $P$, el óptimo es $x = b = \frac{P}{3}$ siempre.

> [!CAUTION]
> **Ojo:** «demostrar» exige plantear la función, derivar y mostrar que el máximo está en el equilátero; calcular el área del equilátero y de un par de ejemplos no demuestra nada.

### E4 · Ej. 2 — Caja sin tapa con 1200 cm² de material
<!-- temas: OPT -->

> Determinar el mayor volumen que puede contener un recipiente de base cuadrada y lados rectangulares, sin tapa, si para su construcción se emplean 1200 cm² de material.

Lado de la base $x$, altura $h$. Material: base + 4 laterales $= x^2 + 4xh = 1200 \Rightarrow h = \frac{1200 - x^2}{4x}$.

$$
V = x^2 h = \frac{x\,(1200 - x^2)}{4} = {\color{RoyalBlue}300x - \frac{x^3}{4}} \qquad V'(x) = 300 - \frac{3x^2}{4} = 0 \Rightarrow x^2 = 400 \Rightarrow x = 20
$$

$V''(x) = -\frac{3x}{2} < 0$: máximo. $h = \frac{1200 - 400}{80} = 10$ y $V = 400 \cdot 10 = 4000$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{V_{\max} = 4000 \text{ cm}^3}}$ (base de $20 \times 20$, altura 10). Coincide con la cátedra.

![](figuras/fig_opt_e4.png)

**Si cambian los datos.** Sin tapa y con material $M$, siempre $x = 2h$ y $x = \sqrt{M/3}$. Con tapa ($2x^2 + 4xh = M$) el óptimo es el cubo.

> [!CAUTION]
> **Ojo:** «sin tapa» = una sola base. Con $2x^2$ el resultado cambia.

### E5 · Ej. 2 — Rectángulo inscripto en un triángulo rectángulo 3–4
<!-- temas: OPT -->

> Hallar las dimensiones del rectángulo de mayor área que se puede inscribir en un triángulo rectángulo cuyos catetos miden 3 cm y 4 cm si dos de los lados del rectángulo están en los catetos.

Catetos sobre los ejes, vértices $(0;\,0)$, $(4;\,0)$ y $(0;\,3)$. La hipotenusa es $\frac{x}{4} + \frac{y}{3} = 1$, o sea $y = 3 - \frac{3}{4}x$. El vértice libre del rectángulo está sobre ella:

$$
A(x) = x\left(3 - \frac{3}{4}x\right) = 3x - \frac{3}{4}x^2 \qquad A'(x) = 3 - \frac{3}{2}x = 0 \Rightarrow x = 2
$$

$A''(x) = -\frac{3}{2} < 0$: máximo. $y = 3 - \frac{3}{2} = \frac{3}{2}$, área 3 cm².

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{2 \text{ cm} \times 1{,}5 \text{ cm}}}$. Coincide con la cátedra.

![](figuras/fig_opt_e5.png)

**Si cambian los datos.** Con catetos $a$ y $b$, el óptimo es siempre la mitad de cada cateto: $\frac{a}{2} \times \frac{b}{2}$, con la mitad del área del triángulo.

> [!CAUTION]
> **Ojo:** la recta de la hipotenusa une $(4;\,0)$ y $(0;\,3)$; poner $y = 4 - \frac{4}{3}x$ es intercambiar los catetos y cambiar la respuesta.

### E6 · Ej. 4 — Lata de 500 cm³ con el mínimo material
<!-- temas: OPT -->

> Hallar las dimensiones de una lata cilíndrica de 500 cm³ de capacidad, con tapa, que permita minimizar el material de su fabricación.

Vínculo: $\pi r^2 h = 500 \Rightarrow h = \frac{500}{\pi r^2}$. Superficie (dos bases y el lateral):

$$
S(r) = 2\pi r^2 + 2\pi r\,\frac{500}{\pi r^2} = 2\pi r^2 + \frac{1000}{r} \qquad S'(r) = 4\pi r - \frac{1000}{r^2} = 0 \Rightarrow {\color{RoyalBlue}r^3 = \frac{250}{\pi}}
$$

$S''(r) = 4\pi + \frac{2000}{r^3} > 0$: mínimo. Con $\pi r^3 = 250$: $h = \frac{500}{\pi r^2} = \frac{2\,\pi r^3}{\pi r^2} = 2r$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{r = \sqrt[3]{\tfrac{250}{\pi}} \approx 4{,}30 \text{ cm},\ \ h = 2r \approx 8{,}60 \text{ cm}}}$. Coincide con la cátedra, que escribe $h = \frac{500}{\pi\,(\sqrt[3]{250/\pi})^2}$, el mismo número.

![](figuras/fig_opt_e6.png)

**Si cambian los datos.** Para cualquier volumen, la lata óptima con tapa tiene altura igual al diámetro ($h = 2r$). Sin tapa ($\pi r^2 + 2\pi r h$), $h = r$.

> [!CAUTION]
> **Ojo:** «con tapa» = dos bases, $2\pi r^2$.

### E7 · Ej. 4 — Triángulo de área máxima bajo 3/x² con x > 5
<!-- temas: OPT -->

> Graficar $f(x) = \frac{3}{x^2}$ y considerar los puntos $(5;\,0)$, $(x;\,0)$ y $(x;\,f(x))$ con $x > 5$. Determinar el triángulo de área máxima que pueden formar esos puntos.

$f$ es par, positiva, con asíntotas $x = 0$ e $y = 0$. Triángulo rectángulo de base $x - 5$ y altura $\frac{3}{x^2}$:

$$
A(x) = \frac{3}{2}\cdot\frac{x - 5}{x^2} = \frac{3}{2}\left(x^{-1} - 5x^{-2}\right) \qquad A'(x) = \frac{3}{2}\left(-x^{-2} + 10x^{-3}\right) = \frac{3}{2}\cdot\frac{10 - x}{x^3}
$$

$A' = 0 \iff x = 10$; positiva antes, negativa después: máximo. $f(10) = \frac{3}{100}$ y $A = \frac{3}{2}\cdot\frac{5}{100} = \frac{3}{40}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{vértices } (5;\,0),\ (10;\,0),\ \left(10;\,\tfrac{3}{100}\right)}}$, área $\frac{3}{40}$. Coincide con la cátedra.

![](figuras/fig_opt_e7.png)

**Si cambian los datos.** Con $(a;\,0)$ y $\frac{c}{x^2}$, el máximo está en $x = 2a$.

> [!CAUTION]
> **Ojo:** escribir $A$ con potencias negativas antes de derivar evita la regla del cociente y los errores de signo.

### E8 · Ej. 2 — Rectángulo inscripto en x² + y² = 16
<!-- temas: OPT -->

> Determinar las dimensiones del rectángulo de mayor área que puede inscribirse en la circunferencia $x^2 + y^2 = 16$.

Por simetría, los vértices son $(\pm x;\,\pm y)$ con $x, y > 0$ sobre la circunferencia: $A = 2x \cdot 2y = 4x\sqrt{16 - x^2}$. Se maximiza $A^2$:

$$
A^2 = 16x^2(16 - x^2) = 16\,(16x^2 - x^4) \qquad \frac{d}{dx}A^2 = 16\,(32x - 4x^3) = 64x\,(8 - x^2)
$$

Con $0 < x < 4$, se anula en $x = \sqrt{8} = 2\sqrt{2}$ (positiva antes, negativa después). Entonces $y = \sqrt{16 - 8} = 2\sqrt{2}$: los lados son $2x = 2y = 4\sqrt{2}$.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{un cuadrado de lado } 4\sqrt{2} = \sqrt{32} \approx 5{,}66}}$. Coincide con la cátedra.

![](figuras/fig_opt_e8.png)

**Si cambian los datos.** En una circunferencia de radio $r$, el rectángulo máximo es siempre el cuadrado de lado $r\sqrt{2}$. En una elipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, el óptimo es $x = \frac{a}{\sqrt{2}}$, $y = \frac{b}{\sqrt{2}}$.

> [!CAUTION]
> **Ojo:** el área es $2x \cdot 2y$, no $x \cdot y$: $(x;\,y)$ es solo el vértice del primer cuadrante.

### T1 · Ej. 5 — Pileta de volumen máximo con 108 m² de pintura
<!-- temas: OPT -->

> Una pileta tiene forma de prisma rectangular. El largo de la pileta es el doble de la altura. La pintura disponible para pintar la superficie lateral y la base de la pileta alcanza a cubrir 108 m². Hallar las dimensiones de la pileta que hacen que su volumen sea máximo.

Altura $h$, largo $\ell = 2h$, ancho $w$. Superficie pintada: base $\ell w$ + dos laterales $\ell h$ + dos laterales $w h$:

$$
2h\,w + 2\cdot 2h \cdot h + 2\,w\,h = 4hw + 4h^2 = 108 \;\Rightarrow\; hw + h^2 = 27 \;\Rightarrow\; w = \frac{27 - h^2}{h}
$$

$$
V = \ell\,w\,h = 2h^2 w = 2h\,(27 - h^2) = {\color{RoyalBlue}54h - 2h^3} \qquad V'(h) = 54 - 6h^2 = 0 \Rightarrow h = 3
$$

$V''(h) = -12h < 0$: máximo. $w = \frac{27 - 9}{3} = 6$ y $\ell = 6$; $V = 108$ m³.

> [!TIP]
> **Respuesta:** ${\color{ForestGreen}\boxed{\text{largo } 6 \text{ m},\ \text{ancho } 6 \text{ m},\ \text{alto } 3 \text{ m}}}$. Coincide con la cátedra.

**T2 · Ej. 3** (abreviado). Con 48 m²: $4hw + 4h^2 = 48 \Rightarrow w = \frac{12 - h^2}{h}$ y $V = 24h - 2h^3$; $V' = 24 - 6h^2 = 0 \Rightarrow h = 2$, $w = 4$, $\ell = 4$. ${\color{ForestGreen}\boxed{4 \text{ m} \times 4 \text{ m} \times 2 \text{ m}}}$, igual que la cátedra.

![](figuras/fig_opt_t1.png)

**Si cambian los datos.** Con superficie $S$: $V = \frac{S}{2}h - 2h^3$, óptimo en $h = \sqrt{S/12}$, y siempre sale $w = \ell = 2h$.

> [!CAUTION]
> **Ojo:** la pileta no tiene tapa: se pintan **una** base y **cuatro** laterales (dos de $\ell \times h$ y dos de $w \times h$).

<!-- salto-pagina -->

## Apéndice A — Hoja de fórmulas

**Límites.** $\lim_{u \to 0}\frac{\mathrm{sen}\, u}{u} = \lim_{u \to 0}\frac{\mathrm{tg}\, u}{u} = \lim_{u \to 0}\frac{\ln(1 + u)}{u} = \lim_{u \to 0}\frac{e^u - 1}{u} = 1$; $\lim_{u \to 0}\frac{1 - \cos u}{u^2} = \frac{1}{2}$. Conjugado: $(\sqrt{A} - B)(\sqrt{A} + B) = A - B^2$. Indeterminación $1^{\infty}$: $\lim f^g = e^{\lim g\,(f - 1)}$. Acotada por infinitésimo $\to 0$. $\sqrt{x^2} = |x|$.

**Asíntotas.** Vertical $x = a$: $\lim_{x \to a^{\pm}} f = \pm\infty$. Horizontal $y = L$: $\lim_{x \to \pm\infty} f = L$. Oblicua $y = mx + n$: $m = \lim\frac{f(x)}{x}$, $n = \lim\,[f(x) - mx]$. Cada sentido por separado.

**Continuidad y teoremas.** Continua en $a$: $f(a)$ existe, $\lim_{x \to a} f$ existe, son iguales. Bolzano: $f$ continua en $[a;\,b]$ y $f(a)\,f(b) < 0 \Rightarrow \exists\, c \in (a;\,b)$ con $f(c) = 0$. Rolle: continua en $[a;\,b]$, derivable en $(a;\,b)$, $f(a) = f(b) \Rightarrow \exists\, c$ con $f'(c) = 0$. Lagrange: continua y derivable $\Rightarrow \exists\, c$ con $f'(c) = \frac{f(b) - f(a)}{b - a}$. L'Hôpital: $\frac{0}{0}$ o $\frac{\infty}{\infty} \Rightarrow \lim\frac{f}{g} = \lim\frac{f'}{g'}$.

**Derivadas.** $f'(a) = \lim_{h \to 0}\frac{f(a + h) - f(a)}{h}$. $(x^n)' = n x^{n-1}$; $(e^x)' = e^x$; $(a^x)' = a^x\ln a$; $(\ln x)' = \frac{1}{x}$; $(\mathrm{sen}\, x)' = \cos x$; $(\cos x)' = -\mathrm{sen}\, x$; $(\mathrm{tg}\, x)' = \frac{1}{\cos^2 x}$. $(uv)' = u'v + uv'$; $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$; $[f(g)]' = f'(g)\,g'$. Logarítmica: $(f^g)' = f^g\left[g'\ln f + g\,\frac{f'}{f}\right]$. Implícita: derivar los dos miembros, $(y^n)' = n y^{n-1} y'$.

**Rectas.** Tangente $y = f(a) + f'(a)(x - a)$; normal: pendiente $-\frac{1}{f'(a)}$. Paralelas: igual pendiente; perpendiculares: producto $-1$.

**Estudio de funciones.** $f' > 0$ crece, $f' < 0$ decrece; extremo si $f'$ cambia de signo en un punto del dominio. $f'' > 0$ concavidad positiva, $f'' < 0$ negativa; inflexión si $f''$ cambia de signo en un punto del dominio donde $f$ es continua. $a\ln x + b = 0 \Rightarrow x = e^{-b/a}$.

**Optimización.** Objetivo + vínculo → una variable → dominio → $f' = 0$ → justificar máx./mín. → responder. Minimizar $d^2$ en lugar de $d$. Triángulo $\frac{bh}{2}$; cilindro $V = \pi r^2 h$, lateral $2\pi r h$.

<!-- salto-pagina -->

## Apéndice B — Frecuencia de temas

En cuántos de los 9 modelos (E1–E8 y el parcial de 2023) aparece cada tema, leído de las marcas de cada ejercicio de este documento. El parcial rendido cuenta como el E3, del que copia cuatro de los cinco ejercicios.

![](figuras/fig_frecuencia_temas.png)

Lo que cae siempre: un **estudio de funciones**, un problema de **optimización** y al menos un ejercicio de **recta tangente**. Casi siempre, además, una función por tramos (**continuidad y derivabilidad**). El V o F del Ej. 1 suele combinar Bolzano con un límite, una asíntota o una tangente implícita.

<!-- salto-pagina -->

## Apéndice C — Resultados por parcial

Para autocorregirse. «V» y «F»: verdadero y falso.

| Parcial | Ej. 1 | Ej. 2 | Ej. 3 | Ej. 4 | Ej. 5 |
|---|---|---|---|---|---|
| R | a) V; b) V, $a = 9$, $b = -54$ | $(\pm 5;\,3)$, $d = \sqrt{34}$ | $y = -x$; $y = 26x + 54$ | $f(0) = 1$; $f'(0) = 0$ | $D = (-\infty;-5) \cup (1;+\infty)$; decrece, crece; conc. $<0$ |
| E1 | a) F ($y' = -1$); b) F (1 y 0) | no verifica (no derivable en 0) | AV $x = \pm 1$; $y = \pm 2x$ | mín. $x = 1$; conc. $<0$ si $x<0$ | $\left(\pm\sqrt{3/2};\,\frac{5}{2}\right)$ |
| E2 | a) V; b) F ($y' = 3$) | $y = 0$ ($+\infty$); $y = -2x$ ($-\infty$) | $(0;0)$, $(1;0)$, $(1;\frac{5}{e})$ | $a = -1$, $b = 2$ | crece fuera de $[-1;1]$; inflexión en 0 |
| E3 | igual que R | $x = b = 10$ (equilátero) | igual que R | igual que R | igual que R |
| E4 | a) V; b) F (corta en $-2$) | 4000 cm³ | $a = -1$, $b = 0$, $c = 4$ | $f(0) = 2$; $f'(0) = 0$ | máx. $x = e$; inflexión $e^{3/2}$ |
| E5 | a) F ($\lvert x \rvert$); b) F (pendiente 1) | $2 \times 1{,}5$ cm | máx. $x = e^2$; inflexión $e^{8/3}$ | evitable en 4; $y = 0$ | $y = 3(x - 5) + \frac{23}{2}$ |
| E6 | a) V; b) V, $k = 24$ | inflexión en $\frac{\pi}{12}$ y $\frac{5\pi}{12}$ | $y = 2x + 1$; $y = -2x + 9$ | $r = \sqrt[3]{250/\pi}$, $h = 2r$ | $a = \frac{1}{3}$, $b = 2$ |
| E7 | a) V; b) V, $k = -4$ | mín. $x = \frac{27}{8}$; conc. $>0$ | $\left(-\frac{25}{3};\,0\right)$ | $(5;0)$, $(10;0)$, $(10;\frac{3}{100})$ | $a = -\frac{9}{4}$, $b = \frac{3}{2}$ |
| E8 | a) F (salto); b) V | cuadrado de lado $4\sqrt{2}$ | $y = 7x + 3$ | máx. $1 + e^2$; inflexión $1 + e^{8/3}$ | $a = \frac{1}{6}$, $b = \frac{35}{6}$ |
| T1 | a) V; b) F (1 y 0) | mín. $e^{-1/4}$; inflexión $e^{-7/12}$ | $a = -4$; $x = \frac{1}{4}$; $y = -\frac{x}{4} - \frac{1}{16}$ | pendientes 2 y 2 | $6 \times 6 \times 3$ m |
| T2 | a) F; b) V | mín. $e^{-1/3}$; inflexión $e^{-5/6}$ | $4 \times 4 \times 2$ m | $a = 8$; $x = \frac{1}{8}$; $y = \frac{x}{8} + \frac{1}{64}$ | pendientes 2 y 2 |

Única discrepancia con las respuestas de la cátedra: **E6 · Ej. 2**, donde el campus dice $\frac{\pi}{2}$ en lugar de $\frac{\pi}{12}$ (ver Tema 7).

<!-- solo-md -->

---

## Fuentes

- `fuentes/modelo_ejemplo_1.pdf` … `modelo_ejemplo_8.pdf`: «1ºparcial - Ejemplo N», modelos del campus de la cátedra con respuestas.
- `fuentes/2023-08-07_k1021_parcial_tema1.pdf` y `…_tema2.pdf`: 1er parcial del 07/08/2023, curso K1021, con respuestas.
- `fuentes/modelo_ejemplo_3.pdf`, `../resoluciones/Resoluciones_1er_Parcial.md` y `../Correcciones_1er_Parcial.md`: parcial rendido el 17/10/2026.
- `material_catedra/cronograma_2026.pdf`: unidades que entran en el 1er parcial (Funciones a Optimización).

<!-- /solo-md -->
