# Correcciones del 2do Parcial — Física I

Corrección del segundo parcial rendido el **2 de diciembre de 2026** (curso A1193). No hay copia del enunciado: los cuatro ejercicios están **reconstruidos de memoria** el mismo día, con datos confirmados por compañeros donde se indica.

| Ej. | Tema | Qué se pide | Respuesta |
|--|--|--|--|
| 1 | Hidrostática | densidad del líquido de arriba | $\rho_x = 901\ \text{kg/m}^3$ |
| 2 | MAS | $x(t)$, $v(t)$, $a(t)$; $v_{\max}$; $E$ | $x = 0{,}25\cos\left(\tfrac{4\pi}{3}t\right)$ m; $v_{\max} = \tfrac{\pi}{3} \approx 1{,}05$ m/s; $E \approx 0{,}548$ J |
| 3 | Cuerpo rígido | cuánto baja $m_1$ desde $\omega_0 = 3\ \text{s}^{-1}$ hasta detenerse | $h \approx 1{,}30$ m |
| 4 | Choque + resorte | máxima compresión | $x \approx 4{,}97$ cm $\approx 5$ cm |

Se usa $g = 10\ \text{m/s}^2$ y la notación del curso, con el término del Sears en inglés: $\vec w$ peso (*weight*), $\vec N$ normal, $\vec f$ rozamiento (*friction*), $\vec B$ empuje (*buoyant force*), $K$ energía cinética, $U$ energía potencial, $W$ trabajo (*work*), $\vec p$ cantidad de movimiento (*momentum*), $I$ momento de inercia, $\tau_z$ torque, $\gamma$ aceleración angular.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final; ${\color{BrickRed}\text{rojo}}$, lo que hice mal en el parcial.

<!-- salto-pagina -->

## Ejercicio 1 — Cilindro de madera entre dos líquidos

> Un cilindro de madera de densidad $934\ \text{kg/m}^3$ está en equilibrio sumergido entre dos líquidos que no se mezclan: abajo, agua ($1000\ \text{kg/m}^3$); arriba, un líquido de densidad desconocida. Un tercio del volumen del cilindro está en el agua y los otros dos tercios en el otro líquido. Determinar la densidad del líquido de arriba.

![](figuras/ej1_cilindro.png)

> [!NOTE]
> Se supone que el cilindro queda **completamente** sumergido entre los dos líquidos ($\tfrac13 + \tfrac23 = 1$): no asoma por encima del líquido de arriba.

### Planteo

Sobre el cilindro actúan el peso y dos empujes, uno por líquido. Cada líquido empuja con el peso del volumen que el cilindro le desaloja (Arquímedes):

$$
B_a = \rho_a\,g\,\frac{V}{3} \qquad\qquad B_x = \rho_x\,g\,\frac{2V}{3} \qquad\qquad w = \rho_c\,g\,V
$$

En equilibrio, eje $y$ hacia arriba:

$$
\sum F_y = 0 \;\Rightarrow\; \rho_a\,g\,\frac{V}{3} + \rho_x\,g\,\frac{2V}{3} - \rho_c\,g\,V = 0
$$

### Resolución

$g$ y $V$ se cancelan: el resultado no depende del tamaño del cilindro.

$$
\rho_x = \frac{3}{2}\left(\rho_c - \frac{\rho_a}{3}\right) = \frac{3\,\rho_c - \rho_a}{2} = \frac{3 \cdot 934\ \tfrac{\text{kg}}{\text{m}^3} - 1000\ \tfrac{\text{kg}}{\text{m}^3}}{2} = {\color{ForestGreen}\boxed{901\ \text{kg/m}^3}}
$$

> [!TIP]
> **Respuesta:** $\rho_x = 901\ \text{kg/m}^3$.
>
> **Control:** $901 < 934 < 1000$. La densidad del cilindro tiene que quedar entre las de los dos líquidos: si fuera menor que las dos, flotaría arriba de todo; si fuera mayor que la del agua, se iría al fondo. Además, $934$ es el promedio de las densidades ponderado por la fracción de volumen en cada líquido: $\tfrac13 \cdot 1000 + \tfrac23 \cdot 901 = 934$.

<!-- salto-pagina -->

## Ejercicio 2 — Movimiento armónico simple

> Un cuerpo de 1 kg unido a un resorte oscila con movimiento armónico simple de período 1,5 s alrededor de su posición de equilibrio $x_0 = 0$. En $t = 0$ se lo suelta desde el reposo en $x = 25$ cm.
>
> a) Escribir las ecuaciones de posición, velocidad y aceleración.
> b) Calcular la velocidad máxima.
> c) Calcular la energía mecánica.

> [!NOTE]
> La masa (1 kg) la confirmó un compañero después del examen. Que en $t = 0$ el cuerpo estaba quieto en 25 cm está confirmado.

### a) Ecuaciones

**Pulsación.** Sale del período:

$$
f = \frac{1}{T} = \frac{1}{1{,}5\ \text{s}} = {\color{RoyalBlue}\frac{2}{3}\ \text{Hz}} \qquad\qquad \omega = 2\pi f = {\color{RoyalBlue}\frac{4\pi}{3}\ \text{s}^{-1}} \approx 4{,}19\ \text{s}^{-1}
$$

**Amplitud.** Se suelta desde el reposo: ese punto es un extremo del movimiento, así que $A = {\color{RoyalBlue}0{,}25\ \text{m}}$.

**Fase inicial.** La fase es un **ángulo**, no una longitud. Sale de la posición inicial, con $x = A\cos(\omega t + \varphi)$:

$$
x(0) = A\cos\varphi \;\Rightarrow\; \cos\varphi = \frac{x(0)}{A} = \frac{0{,}25\ \text{m}}{0{,}25\ \text{m}} = 1 \;\Rightarrow\; {\color{RoyalBlue}\varphi = 0}
$$

Cumple también la otra condición: $v(0) = -A\,\omega\,\mathrm{sen}\,0 = 0$.

> [!CAUTION]
> **Mi error:** dejé ${\color{BrickRed}+\varphi}$ dentro del coseno sin calcularlo. Las ecuaciones quedaban incompletas: el enunciado daba la condición inicial justamente para determinar $\varphi$.

Derivando, con $A\,\omega = \tfrac14 \cdot \tfrac{4\pi}{3} = \tfrac{\pi}{3}$ y $A\,\omega^2 = \tfrac{\pi}{3} \cdot \tfrac{4\pi}{3} = \tfrac{4\pi^2}{9}$:

$$
{\color{ForestGreen}\boxed{
\begin{aligned}
x(t) &= 0{,}25\cos\left(\tfrac{4\pi}{3}\,t\right)\ \text{m} \\[2pt]
v(t) &= -\tfrac{\pi}{3}\,\mathrm{sen}\left(\tfrac{4\pi}{3}\,t\right)\ \tfrac{\text{m}}{\text{s}} \approx -1{,}05\,\mathrm{sen}\left(\tfrac{4\pi}{3}\,t\right)\ \tfrac{\text{m}}{\text{s}} \\[2pt]
a(t) &= -\tfrac{4\pi^2}{9}\cos\left(\tfrac{4\pi}{3}\,t\right)\ \tfrac{\text{m}}{\text{s}^2} \approx -4{,}39\cos\left(\tfrac{4\pi}{3}\,t\right)\ \tfrac{\text{m}}{\text{s}^2}
\end{aligned}
}}
$$

![](figuras/ej2_mas.png)

### b) Velocidad máxima

Es la amplitud de $v(t)$; se alcanza al pasar por el equilibrio:

$$
v_{\max} = A\,\omega = {\color{ForestGreen}\boxed{\frac{\pi}{3}\ \text{m/s} \approx 1{,}05\ \text{m/s}}}
$$

### c) Energía mecánica

La energía se conserva, así que alcanza con mirarla en un solo punto. En el extremo el cuerpo está quieto y toda la energía es elástica; en el equilibrio el resorte no está deformado y toda es cinética. Las dos formas dan lo mismo:

$$
k = m\,\omega^2 = 1\ \text{kg} \cdot \left(\tfrac{4\pi}{3}\ \text{s}^{-1}\right)^2 = {\color{RoyalBlue}\frac{16\pi^2}{9}\ \frac{\text{N}}{\text{m}}} \approx 17{,}55\ \frac{\text{N}}{\text{m}}
$$

$$
E = \tfrac12\,k\,A^2 = \tfrac12\,m\,v_{\max}^2 = \tfrac12 \cdot 1\ \text{kg} \cdot \left(\tfrac{\pi}{3}\ \tfrac{\text{m}}{\text{s}}\right)^2 = {\color{ForestGreen}\boxed{\frac{\pi^2}{18}\ \text{J} \approx 0{,}548\ \text{J}}}
$$

> [!TIP]
> **Respuesta:** a) las tres ecuaciones del recuadro, con $\varphi = 0$; b) $v_{\max} = \tfrac{\pi}{3} \approx 1{,}05$ m/s; c) $E \approx 0{,}548$ J.
>
> **Por qué hace falta la masa en c):** el período fija solo el cociente $k/m = \omega^2$, no $k$ por separado. Un resorte más duro con una masa más pesada oscila con el mismo período y la misma amplitud, pero guarda más energía. Los incisos a) y b) no la necesitan.

<!-- salto-pagina -->

## Ejercicio 3 — Polea doble que frena hasta detenerse

> Dos poleas coaxiales y solidarias giran alrededor de un eje fijo: una chica de radio $r = 0{,}2$ m y masa 30 kg, y una grande de radio $R = 0{,}4$ m y masa 60 kg ($I = \tfrac12 M R^2$ cada una). De una cuerda ideal enrollada en la chica cuelga un bloque $m_1 = 1$ kg; de otra enrollada en la grande, un bloque $m_2 = 20$ kg apoyado sobre un piso horizontal con $\mu = 0{,}1$. En el instante inicial las poleas giran con $\omega_0 = 3\ \text{s}^{-1}$, con $m_1$ bajando. ¿Cuánto desciende $m_1$ hasta que el sistema se detiene?

![](figuras/ej3_polea_doble.png)

> [!NOTE]
> Lectura adoptada: $\omega = 3\ \text{s}^{-1}$ es la velocidad **inicial**. Partiendo del reposo, el sistema no arranca: el rozamiento estático que hace falta para retenerlo (5 N) es menor que el máximo (20 N). Por eso la pregunta solo tiene sentido si el sistema ya viene girando. Así planteado desde el reposo, la cuenta da $h = -1{,}30$ m, que es esta misma respuesta con el signo invertido. Es lo que encontraron los compañeros al decir que «no se mueve».

### Lo que hay que saber

| Idea | Para qué |
|---|---|
| Poleas solidarias: un solo $\omega$ y un solo $\gamma$ | $v_1 = \omega\,r$, $v_2 = \omega\,R$; $a_1 = \gamma\,r$, $a_2 = \gamma\,R$ |
| Mientras $m_1$ baja $h$, $m_2$ avanza $\tfrac{R}{r}\,h = 2h$ | el rozamiento trabaja a lo largo de $2h$, no de $h$ |
| Rozamiento **cinético** mientras desliza: $f = \mu\,N = \mu\,m_2\,g$ | se opone al movimiento de $m_2$ |
| Teorema trabajo-energía con el rígido: $W_{\text{total}} = \Delta K$, $K_{\text{poleas}} = \tfrac12\,I\,\omega^2$ | da $h$ sin tensiones ni aceleraciones |

### Resolución por energía

**Momento de inercia de las poleas:**

$$
I = \tfrac12 \cdot 30\ \text{kg} \cdot (0{,}2\ \text{m})^2 + \tfrac12 \cdot 60\ \text{kg} \cdot (0{,}4\ \text{m})^2 = 0{,}6 + 4{,}8 = {\color{RoyalBlue}5{,}4\ \text{kg·m}^2}
$$

**Energía cinética inicial,** con $v_1 = 3 \cdot 0{,}2 = 0{,}6$ m/s y $v_2 = 3 \cdot 0{,}4 = 1{,}2$ m/s:

$$
K_0 = \tfrac12 \cdot 1\ \text{kg} \cdot \left(0{,}6\ \tfrac{\text{m}}{\text{s}}\right)^2 + \tfrac12 \cdot 20\ \text{kg} \cdot \left(1{,}2\ \tfrac{\text{m}}{\text{s}}\right)^2 + \tfrac12 \cdot 5{,}4\ \text{kg·m}^2 \cdot \left(3\ \text{s}^{-1}\right)^2 = 0{,}18 + 14{,}4 + 24{,}3 = {\color{RoyalBlue}38{,}88\ \text{J}}
$$

Casi dos tercios de esa energía están en las poleas.

**Trabajos hasta que se detiene.** El peso de $m_1$ hace trabajo positivo, porque baja. El rozamiento sobre $m_2$ hace trabajo negativo a lo largo de $2h$. Las tensiones son internas y no suman trabajo neto, y la normal y el peso de $m_2$ son perpendiculares al movimiento:

$$
\underbrace{m_1\,g\,h}_{\text{peso de } m_1} - \underbrace{\mu\,m_2\,g\,(2h)}_{\text{rozamiento}} = \underbrace{0}_{K_{\text{final}}} - K_0
$$

$$
(10 - 40)\ \tfrac{\text{J}}{\text{m}} \cdot h = -38{,}88\ \text{J}
\;\Rightarrow\;
h = \frac{38{,}88\ \text{J}}{30\ \text{N}} = {\color{ForestGreen}\boxed{1{,}296\ \text{m} \approx 1{,}30\ \text{m}}}
$$

Por cada metro que baja $m_1$, su peso entrega 10 J y el rozamiento consume 40 J: el balance pierde 30 J por metro, y la energía inicial alcanza para 1,30 m.

### Resolución por Newton

Se suponen positivos el descenso de $m_1$ y el avance de $m_2$ hacia la polea. Un $\gamma$ negativo indica que el sistema frena.

$$
\begin{aligned}
m_1:&\quad m_1\,g - T_1 = m_1\,a_1 \\
m_2:&\quad T_2 - \mu\,m_2\,g = m_2\,a_2 \\
\text{poleas (momentos desde el eje):}&\quad T_1\,r - T_2\,R = I\,\gamma
\end{aligned}
\qquad a_1 = \gamma\,r \qquad a_2 = \gamma\,R
$$

Multiplicando la de $m_1$ por $r$ y la de $m_2$ por $R$, y sumando las tres, las tensiones se cancelan:

$$
\gamma = \frac{m_1\,g\,r - \mu\,m_2\,g\,R}{I + m_1\,r^2 + m_2\,R^2} = \frac{2 - 8}{5{,}4 + 0{,}04 + 3{,}2}\ \frac{\text{N·m}}{\text{kg·m}^2} = {\color{RoyalBlue}-0{,}694\ \text{s}^{-2}}
$$

Con aceleración angular constante, igual que en la cinemática con aceleración constante:

$$
\omega^2 = \omega_0^2 + 2\,\gamma\,\theta \;\Rightarrow\; \theta = \frac{0 - 9\ \text{s}^{-2}}{2 \cdot (-0{,}694\ \text{s}^{-2})} = {\color{RoyalBlue}6{,}48\ \text{rad}} \approx 1{,}03\ \text{vueltas}
$$

$$
h = r\,\theta = 0{,}2\ \text{m} \cdot 6{,}48 = {\color{ForestGreen}\boxed{1{,}30\ \text{m}}}
$$

Por este camino salen además el tiempo y las tensiones:

$$
t = \frac{\omega_0}{\lvert\gamma\rvert} = \frac{3}{0{,}694}\ \text{s} \approx 4{,}32\ \text{s}
\qquad
T_1 = m_1\,(g - \gamma\,r) \approx 10{,}14\ \text{N}
\qquad
T_2 = m_2\,(\mu\,g + \gamma\,R) \approx 14{,}44\ \text{N}
$$

Control: $T_1\,r - T_2\,R = 2{,}03 - 5{,}78 = -3{,}75\ \text{N·m} = I\,\gamma = 5{,}4 \cdot (-0{,}694)$ ✓.

### ¿Y después de detenerse?

Queda quieto. En reposo, para equilibrar el torque de $m_1$ la cuerda de $m_2$ tiene que tirar con $T_2 = \frac{m_1\,g\,r}{R} = 5$ N, y el piso puede dar hasta $\mu\,m_2\,g = 20$ N (con $\mu_s \ge 0{,}1$). El sistema no vuelve a arrancar.

> [!TIP]
> **Respuesta:** $m_1$ desciende $h \approx 1{,}30$ m hasta que todo se detiene, en unos 4,3 s, mientras $m_2$ avanza 2,59 m. Después queda en reposo.

> [!CAUTION]
> **Ojo:** el rozamiento trabaja a lo largo de lo que recorre $m_2$ ($2h$), no de lo que baja $m_1$.
>
> La energía de rotación de las poleas (24,3 J) es la mayor parte de $K_0$: si se la olvida, $h$ da menos de la mitad.
>
> Antes de plantear, verificar si el sistema puede moverse en el sentido supuesto. Desde el reposo, la misma cuenta da $h$ negativo, y eso indica que no arranca.

**Si girara al revés** ($m_1$ subiendo), el peso y el rozamiento frenarían a la vez: $38{,}88\ \text{J} = (10 + 40)\ \tfrac{\text{J}}{\text{m}} \cdot h$, entonces $h \approx 0{,}78$ m de subida.

<!-- salto-pagina -->

## Ejercicio 4 — Partícula que se incrusta en un bloque apoyado en un resorte

> Una partícula de 0,1 kg se mueve horizontalmente a 7 m/s y choca en forma plástica contra un bloque de 0,9 kg en reposo, apoyado en un resorte de constante $k = 98$ N/m. El coeficiente de rozamiento entre el bloque y el piso es $\mu = 0{,}25$. Calcular la máxima compresión del resorte.

![](figuras/ej4_choque_resorte.png)

> [!NOTE]
> Es el ejercicio 1 de la segunda práctica a medida (`../practica_examen_2/`), Vella R1 en el integrador (ej. 6), con los mismos datos. $\mu = 0{,}25$ es el valor con el que cierra el resultado de los compañeros (5 cm).

### Choque

Durante el choque se conserva la cantidad de movimiento. Salen juntos:

$$
m\,v = (m + M)\,v' \;\Rightarrow\; v' = \frac{0{,}1\ \text{kg} \cdot 7\ \tfrac{\text{m}}{\text{s}}}{1\ \text{kg}} = {\color{RoyalBlue}0{,}7\ \text{m/s}}
\qquad
K' = \tfrac12 \cdot 1\ \text{kg} \cdot \left(0{,}7\ \tfrac{\text{m}}{\text{s}}\right)^2 = {\color{RoyalBlue}0{,}245\ \text{J}}
$$

### Compresión

Después del choque la partícula queda incrustada: lo que desliza sobre el piso es **el conjunto de 1 kg**. Ese es el peso que sostiene el piso:

$$
N = (m + M)\,g = 1\ \text{kg} \cdot 10\ \tfrac{\text{m}}{\text{s}^2} = 10\ \text{N} \qquad f = \mu\,N = 0{,}25 \cdot 10\ \text{N} = {\color{RoyalBlue}2{,}5\ \text{N}}
$$

> [!CAUTION]
> **Mi error:** usé ${\color{BrickRed}f = 0{,}25\ \text{N}}$ en lugar de $2{,}5$ N: como si la normal fuera la de la partícula sola, $0{,}1\ \text{kg} \cdot 10\ \tfrac{\text{m}}{\text{s}^2}$. El rozamiento me quedó 10 veces más chico, y por eso la compresión casi no bajó respecto del caso sin rozamiento.

Hasta la máxima compresión el conjunto se detiene; la energía cinética se reparte entre el resorte y el trabajo del rozamiento a lo largo de $x$:

$$
K' = \tfrac12\,k\,x^2 + f\,x \;\Rightarrow\; 0{,}245 = 49\,x^2 + 2{,}5\,x
$$

$$
x = \frac{-2{,}5 + \sqrt{2{,}5^2 + 4 \cdot 49 \cdot 0{,}245}}{2 \cdot 49} = {\color{ForestGreen}\boxed{0{,}0497\ \text{m} \approx 5\ \text{cm}}}
$$

Se toma la raíz positiva; la otra correspondería a una compresión hacia el lado opuesto.

| Caso | $f$ | Ecuación | $x$ |
|------|-----|------------------------|-------|
| Correcto | 2,5 N | $0{,}245 = 49\,x^2 + 2{,}5\,x$ | **4,97 cm** |
| ${\color{BrickRed}\text{Parcial}}$ | ${\color{BrickRed}0{,}25\ \text{N}}$ | ${\color{BrickRed}0{,}245 = 49\,x^2 + 0{,}25\,x}$ | ${\color{BrickRed}6{,}82\ \text{cm}}$ |
| Sin rozamiento | 0 | $0{,}245 = 49\,x^2$ | 7,07 cm |

> [!TIP]
> **Respuesta:** $x \approx 4{,}97$ cm $\approx 5$ cm. Con $g = 9{,}8$ da **exactamente** 5 cm ($\mu\,g = 2{,}45$ y $49 \cdot 0{,}05^2 + 2{,}45 \cdot 0{,}05 = 0{,}245$), lo mismo que sugiere $k = 98 = 10 \cdot 9{,}8$: el ejercicio está pensado con $g = 9{,}8$. Con $g = 10$ la diferencia es menor a medio milímetro.

<!-- solo-md -->

---

**Fuentes:** enunciados reconstruidos de memoria el 2/dic/2026, con datos confirmados por compañeros (masa del ej. 2; ej. 3 sin movimiento desde el reposo; 5 cm en el ej. 4); `../practica_examen_2/Practica_2do_Parcial_v2.md` (ej. 1, mismo choque); `../integrador/Integrador_2do_Parcial.md` (ej. 6, Vella R1); Sears, Zemansky, Young y Freedman, *Física universitaria*, vol. 1, 11.ª ed. (caps. 8, 9, 10, 13 y 14). Todos los resultados verificados con `assert` en `figuras_correcciones.py`.

<!-- /solo-md -->
