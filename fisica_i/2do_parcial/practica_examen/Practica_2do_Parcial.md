# Práctica a medida para el 2do parcial de Física I

Ocho ejercicios nuevos, **dos por cada tema** del examen anunciado, inspirados en los modelos de `integrador/` y explicados **desde cero**: cada uno empieza con la teoría mínima que hace falta, sigue con la resolución paso a paso y termina con lo que cambia si el parcial trae **el mismo planteo con otros datos**.

**Lo que se sabe del examen** (información de la cátedra): **cuatro ejercicios**, no cinco.

| Tema del examen | Qué se espera | Ejercicios de esta práctica | Modelos del integrador en que se inspiran |
|---|---|---|---|
| Choque con resorte | cuánto se comprime el resorte; **no** lo que pasa cuando el resorte vuelve a su largo natural | 1, 2 | 6 (Vella R1, tomado dos veces), 7, 9, 10 |
| Dinámica del cuerpo rígido | $\tau_z = I\,\gamma_z$, rodadura, control por energía | 3, 4 | 12, 17, 22, 25, 26 |
| Movimiento oscilatorio armónico (MAS) | período, amplitud, ecuación horaria, energía, resorte vertical | 5, 6 | 34–42 |
| Fluidos: **hidrostática** | presión, Arquímedes, flotación | 7, 8 | 44–50 |

| Ej. | Qué se pide | Respuesta |
|---|---|---|
| 1 | Choque plástico y compresión, sin y con rozamiento | a) $x = 10$ cm; b) $x \approx 8{,}2$ cm |
| 2 | Bloque que baja una rampa y choca con otro que lleva un resorte | $v = 1$ m/s los dos; $x = 10$ cm |
| 3 | Polea maciza con eje fijo y bloque colgante | $a = 5$ m/s²; $T = 10$ N; $v = 4$ m/s; eje: 50 N |
| 4 | Cilindro que baja rodando por un plano inclinado | $a = 4$ m/s²; $f = 12$ N; $\mu_s \ge 0{,}25$; $v \approx 4{,}90$ m/s |
| 5 | MAS horizontal con posición y velocidad iniciales | $A = 10$ cm; $\varphi_0 \approx -0{,}927$ rad; $E = 0{,}25$ J |
| 6 | Resorte vertical y péndulo simple equivalente | $T \approx 0{,}444$ s; techo: 8 N a 32 N; $L = 5$ cm |
| 7 | Cubo de madera que flota | $\rho = 600$ kg/m³; 3,2 kg encima; 1200 Pa |
| 8 | Cuerpo colgado de un dinamómetro, en aire, agua y otro líquido | $V = 1$ L; $\rho = 3000$ kg/m³; $\rho_L = 800$ kg/m³ |

Se usa $g = 10\ \text{m/s}^2$ y la notación del curso, con el término del Sears en inglés: $\vec w$ peso (*weight*), $\vec N$ normal, $\vec f$ rozamiento (*friction*), $\vec T$ tensión, $\vec B$ empuje (*buoyant force*), $K$ energía cinética, $U$ energía potencial, $W$ trabajo (*work*), $\vec p$ cantidad de movimiento (*momentum*), $I$ momento de inercia, $\tau_z$ torque, $\gamma_z$ aceleración angular. Rotación: eje $z$ saliente de la hoja, positivo antihorario, $\tau_z = x\,F_y - y\,F_x$.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.

> [!NOTE]
> Conviene intentar cada ejercicio con la figura y el enunciado, sin mirar la resolución, y leer «Lo que hay que saber» solo si hace falta.
>
> **Antes de entregar:** controlar cada resultado por otra vía (Ej. 3 y 4: Newton contra energía; Ej. 5: $E$ con los datos iniciales; Ej. 6: el promedio de las fuerzas en el techo es el peso; Ej. 7: $p\,A = w$). Son treinta segundos y detectan casi todos los errores de signo.

<!-- salto-pagina -->

## Ejercicio 1 — Choque plástico y compresión del resorte

> Una partícula de masa $m = 200$ g se mueve horizontalmente a $v_0 = 15$ m/s y choca en forma perfectamente plástica contra un bloque de masa $M = 1{,}3$ kg en reposo. El bloque está a una distancia $d = 25$ cm de un resorte ideal de constante $k = 600$ N/m, fijo a una pared y sin deformar.
>
> a) Si el piso es liso, ¿cuál es la máxima compresión del resorte?
> b) Repetir si el piso tiene rozamiento, $\mu_k = 0{,}2$, en todo el recorrido.
> c) ¿Cuánta energía cinética se pierde en el choque?

![](figuras/ej1_choque_resorte.png)

### Lo que hay que saber

**Separar en etapas.** El problema tiene dos etapas con leyes distintas, y el error más común es mezclarlas:

| Etapa | Qué se conserva | Por qué |
|---|---|---|
| Choque (instantes) | cantidad de movimiento $\vec p = m\,\vec v$ del sistema | las fuerzas entre los cuerpos son internas y se cancelan; las externas (peso, normal, rozamiento) no llegan a cambiar $\vec p$ en un tiempo tan corto |
| Después del choque | energía, con el balance $W_{nc} = \Delta E$ | el resorte es conservativo (energía $U = \tfrac12 k x^2$); el rozamiento no |

**Choque plástico:** los cuerpos salen juntos, con la misma velocidad $v'$. Se pierde energía cinética (deformación, calor): **en el choque no se puede usar conservación de la energía**.

$$
m\,v_0 + M \cdot 0 = (m + M)\,v'
$$

**Energía después del choque.** Con $E = K + U$, el trabajo de las fuerzas no conservativas (acá, el rozamiento) es la variación de energía mecánica:

$$
W_{nc} = \Delta E = E_{\text{final}} - E_{\text{inicial}}
$$

El rozamiento cinético vale $f = \mu_k\,N$ y se opone al movimiento: su trabajo es $W_f = -f \cdot (\text{distancia recorrida})$. En la máxima compresión el bloque está **detenido un instante**: $K = 0$.

### Resolución

**Paso 1: el choque.** Eje $x$ hacia la derecha:

$$
v' = \frac{m\,v_0}{m + M} = \frac{0{,}2\ \text{kg} \cdot 15\ \tfrac{\text{m}}{\text{s}}}{1{,}5\ \text{kg}} = {\color{RoyalBlue} 2\ \text{m/s}}
\qquad
K' = \tfrac12\,(1{,}5\ \text{kg})\,(2\ \tfrac{\text{m}}{\text{s}})^2 = {\color{RoyalBlue} 3\ \text{J}}
$$

**Paso 2 (a): piso liso.** Sin fuerzas no conservativas que trabajen, la energía del conjunto pasa entera al resorte. La distancia $d$ no influye: sin rozamiento, el bloque llega al resorte con la misma velocidad.

$$
\tfrac12\,(m + M)\,v'^2 = \tfrac12\,k\,x^2 \implies x = v'\sqrt{\frac{m + M}{k}} = 2\ \tfrac{\text{m}}{\text{s}} \cdot \sqrt{\frac{1{,}5\ \text{kg}}{600\ \text{N/m}}} = {\color{ForestGreen}\boxed{0{,}1\ \text{m} = 10\ \text{cm}}}
$$

**Paso 3 (b): con rozamiento.** La normal es $N = (m + M)\,g = 15$ N, entonces $f = 0{,}2 \cdot 15\ \text{N} = {\color{RoyalBlue} 3\ \text{N}}$. El conjunto recorre $d$ hasta el resorte **y además** $x$ mientras lo comprime: el rozamiento trabaja en $d + x$.

$$
\underbrace{-f\,(d + x)}_{W_{nc}} = \underbrace{\tfrac12\,k\,x^2}_{E_{\text{final}}} - \underbrace{\tfrac12\,(m + M)\,v'^2}_{E_{\text{inicial}}}
$$

$$
-3\ \text{N}\,(0{,}25\ \text{m} + x) = 300\ \tfrac{\text{N}}{\text{m}}\,x^2 - 3\ \text{J}
\implies
300\,x^2 + 3\,x - 2{,}25 = 0
$$

(coeficientes en N/m, N y J). Cuadrática, $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$:

$$
x = \frac{-3 \pm \sqrt{9 + 2700}}{600} = \frac{-3 \pm 52{,}05}{600} \implies {\color{ForestGreen}\boxed{x \approx 0{,}082\ \text{m} = 8{,}2\ \text{cm}}}
$$

La otra raíz es negativa y no tiene sentido físico (sería «comprimir hacia el otro lado»).

**Paso 4 (c): energía perdida en el choque.**

$$
K_{\text{antes}} = \tfrac12 \cdot 0{,}2\ \text{kg} \cdot (15\ \tfrac{\text{m}}{\text{s}})^2 = 22{,}5\ \text{J} \qquad \Delta K = 3\ \text{J} - 22{,}5\ \text{J} = {\color{ForestGreen}\boxed{-19{,}5\ \text{J}}}
$$

Se pierde el 87 % de la energía cinética en el choque.

> [!TIP]
> **Respuesta:** a) $x = 10$ cm; b) $x \approx 8{,}2$ cm; c) se pierden 19,5 J en el choque.

### Si cambian los datos

- Choque **elástico** en vez de plástico: la partícula rebota y solo el bloque va contra el resorte, con $v_M' = \frac{2m}{m + M}\,v_0$ (fórmula del choque elástico con el blanco en reposo). Después, el mismo balance de energía con la masa $M$ sola.
- El bloque ya **apoyado** en el resorte ($d = 0$): el rozamiento trabaja solo en $x$. Es el ejercicio de Vella tomado dos veces (integrador, ej. 6).
- La partícula llega de un **péndulo**: primero $v_0 = \sqrt{2\,g\,L\,(1 - \cos\theta)}$ por energía (integrador, ej. 9).

> [!CAUTION]
> **Ojo:** (1) nunca igualar la energía cinética de la partícula **antes** del choque con la del resorte: el 87 % se perdió en el choque. (2) El rozamiento actúa también **mientras** comprime el resorte: la distancia es $d + x$, no solo $d$. (3) La normal es el peso del **conjunto**, $(m + M)\,g$.

<!-- salto-pagina -->

## Ejercicio 2 — Bloque que choca con otro bloque que lleva un resorte

> Un bloque A de 2 kg se suelta desde el reposo a una altura $h = 45$ cm sobre una rampa sin rozamiento. Al llegar al piso horizontal, también liso, se encuentra con un bloque B de 4 kg en reposo, que tiene un resorte ideal de constante $k = 1200$ N/m fijo a su cara izquierda.
>
> a) ¿Con qué velocidad llega A al piso?
> b) ¿Qué velocidad tiene cada bloque en el instante de máxima compresión?
> c) ¿Cuál es la máxima compresión del resorte?

![](figuras/ej2_rampa_resorte.png)

### Lo que hay que saber

**El resorte hace de «choque lento».** Mientras A empuja el resorte, el resorte frena a A y acelera a B. Las fuerzas del resorte son **internas** al sistema A + B, y el piso es liso: se conserva la cantidad de movimiento del sistema en todo momento. Como el resorte es ideal y no hay rozamiento, también se conserva la energía mecánica (cinética de los dos bloques + elástica del resorte).

**¿Cuándo es máxima la compresión?** El resorte se acorta mientras A va más rápido que B ($v_A > v_B$) y se alarga cuando B va más rápido. La compresión es máxima justo cuando las dos velocidades son **iguales**: en ese instante los bloques se mueven «como uno solo», igual que después de un choque plástico.

$$
m_A\,v_A = (m_A + m_B)\,v \qquad\qquad \tfrac12\,m_A\,v_A^2 = \tfrac12\,(m_A + m_B)\,v^2 + \tfrac12\,k\,x_{\max}^2
$$

La energía cinética que «falta» respecto de antes no se perdió: está guardada en el resorte.

### Resolución

**Paso 1 (a): bajada por la rampa.** Sin rozamiento, la normal no trabaja y se conserva la energía:

$$
m_A\,g\,h = \tfrac12\,m_A\,v_A^2 \implies v_A = \sqrt{2\,g\,h} = \sqrt{2 \cdot 10\ \tfrac{\text{m}}{\text{s}^2} \cdot 0{,}45\ \text{m}} = {\color{ForestGreen}\boxed{3\ \text{m/s}}}
$$

**Paso 2 (b): velocidad común.** Cantidad de movimiento del sistema, eje $x$ hacia la derecha:

$$
v = \frac{m_A\,v_A}{m_A + m_B} = \frac{2\ \text{kg} \cdot 3\ \tfrac{\text{m}}{\text{s}}}{6\ \text{kg}} = {\color{ForestGreen}\boxed{1\ \text{m/s}}}\ \text{(A y B, hacia la derecha)}
$$

**Paso 3 (c): compresión.** Energía antes: $\tfrac12 \cdot 2 \cdot 3^2 = {\color{RoyalBlue} 9\ \text{J}}$. Energía cinética en la máxima compresión: $\tfrac12 \cdot 6 \cdot 1^2 = {\color{RoyalBlue} 3\ \text{J}}$. La diferencia está en el resorte:

$$
\tfrac12\,k\,x^2 = 9\ \text{J} - 3\ \text{J} = {\color{RoyalBlue} 6\ \text{J}} \implies x = \sqrt{\frac{2 \cdot 6\ \text{J}}{1200\ \text{N/m}}} = {\color{ForestGreen}\boxed{0{,}1\ \text{m} = 10\ \text{cm}}}
$$

> [!TIP]
> **Respuesta:** a) $v_A = 3$ m/s; b) los dos a 1 m/s hacia la derecha; c) $x_{\max} = 10$ cm.

> [!NOTE]
> Lo que sigue **no** lo pide el examen (según la cátedra), pero ayuda a entender: el resorte se estira de vuelta y devuelve los 6 J. Al separarse, $v_A' = -1$ m/s (A rebota) y $v_B' = 2$ m/s: el conjunto se comporta como un choque **elástico**, porque el resorte ideal no pierde energía.

### Si cambian los datos

- Con B **fijo** (o contra una pared), toda la energía va al resorte: $\tfrac12\,k\,x^2 = \tfrac12\,m_A\,v_A^2$, y la compresión sería mayor ($x \approx 12{,}2$ cm acá).
- Con B **mucho más pesado** que A, $v \to 0$ y se parece al caso anterior; con B **muy liviano**, casi no se comprime.
- Si A y B **quedan pegados** por un traba en la máxima compresión, el resorte se queda con esos 6 J.

> [!CAUTION]
> **Ojo:** (1) en la máxima compresión **no** es cierto que los dos bloques estén quietos: tienen la misma velocidad, que no es cero porque $\vec p$ se conserva. (2) No hace falta la altura $h$ para el inciso c) si te dan $v_A$: leé bien qué datos son de cada etapa.

<!-- salto-pagina -->

## Ejercicio 3 — Polea maciza con eje fijo y bloque colgante

> Un disco macizo y homogéneo de masa $M = 4$ kg y radio $R = 0{,}2$ m puede girar sin rozamiento alrededor de un eje horizontal fijo que pasa por su centro O ($I_O = \tfrac12\,M\,R^2$). En su borde tiene arrollada una cuerda ideal de la que cuelga un bloque de masa $m = 2$ kg. El sistema parte del reposo.
>
> a) Calcular la aceleración del bloque, la aceleración angular del disco y la tensión de la cuerda.
> b) Calcular la velocidad del bloque cuando bajó $h = 1{,}6$ m, y verificarla por energía.
> c) ¿Qué fuerza hace el eje sobre el disco?

![](figuras/ej3_polea_bloque.png)

### Lo que hay que saber

**Segunda ley para la rotación** alrededor de un eje fijo: la suma de torques respecto del eje produce aceleración angular.

$$
\sum \tau_z = I\,\gamma_z \qquad \text{con} \qquad \tau_z = x\,F_y - y\,F_x
$$

donde $(x;\,y)$ es el punto de aplicación de la fuerza **medido desde el eje**. Las fuerzas aplicadas **en** el eje (peso del disco, reacción del eje) tienen $(x;\,y) = (0;\,0)$: torque nulo.

**Vínculo de la cuerda.** Si la cuerda no resbala sobre el disco, el borde del disco y el bloque se mueven igual: $a = |\gamma_z|\,R$ y $v = \omega\,R$.

**Método:** un diagrama de cuerpo libre por cuerpo, una ecuación por cuerpo (traslación para el bloque, rotación para el disco), y la ecuación de vínculo. Tres ecuaciones, tres incógnitas ($a$, $\gamma_z$, $T$).

### Resolución

**Paso 1: bloque.** Eje $y$ hacia arriba; el bloque baja con $a_y = -a$:

$$
T - m\,g = -m\,a \implies {\color{RoyalBlue} m\,g - T = m\,a}
$$

**Paso 2: disco.** $I_O = \tfrac12 \cdot 4\ \text{kg} \cdot (0{,}2\ \text{m})^2 = {\color{RoyalBlue} 0{,}08\ \text{kg·m}^2}$. La cuerda tira hacia abajo en el borde derecho, punto $(R;\,0)$, con $\vec F = (0;\,-T)$:

$$
\tau_z = R \cdot (-T) - 0 \cdot 0 = -R\,T
$$

Negativo: gira en sentido horario, como muestra la figura. Con el vínculo, $\gamma_z = -a/R$:

$$
I_O\,\left(-\frac{a}{R}\right) = -R\,T \implies {\color{RoyalBlue} T = \frac{I_O}{R^2}\,a = \tfrac12\,M\,a}
$$

**Paso 3 (a): resolver.** Reemplazo $T$ en la ecuación del bloque:

$$
m\,g - \tfrac12\,M\,a = m\,a \implies a = \frac{m\,g}{m + \tfrac12\,M} = \frac{20\ \text{N}}{4\ \text{kg}} = {\color{ForestGreen}\boxed{5\ \text{m/s}^2}}
$$

$$
{\color{ForestGreen}\boxed{T = \tfrac12 \cdot 4\ \text{kg} \cdot 5\ \tfrac{\text{m}}{\text{s}^2} = 10\ \text{N}}}
\qquad
{\color{ForestGreen}\boxed{\gamma_z = -\frac{5\ \text{m/s}^2}{0{,}2\ \text{m}} = -25\ \text{rad/s}^2}}
$$

**Paso 4 (b): velocidad.** Aceleración constante desde el reposo (cap. 2): $v^2 = 2\,a\,h$:

$$
v = \sqrt{2 \cdot 5\ \tfrac{\text{m}}{\text{s}^2} \cdot 1{,}6\ \text{m}} = {\color{ForestGreen}\boxed{4\ \text{m/s}}} \qquad \omega = \frac{v}{R} = {\color{RoyalBlue} 20\ \text{rad/s}}
$$

**Control por energía.** Sin rozamiento, se conserva la energía del sistema bloque + disco; el disco suma energía cinética de **rotación**, $\tfrac12\,I\,\omega^2$:

$$
m\,g\,h = \tfrac12\,m\,v^2 + \tfrac12\,I_O\,\omega^2 \implies 32\ \text{J} = 16\ \text{J} + 16\ \text{J} \quad \checkmark
$$

**Paso 5 (c): eje.** El centro del disco no se mueve: la suma de fuerzas sobre el disco es cero. Hacia abajo actúan su peso (40 N) y la tensión (10 N):

$$
F_{\text{eje}} = M\,g + T = {\color{ForestGreen}\boxed{50\ \text{N}\ \text{hacia arriba}}}
$$

> [!TIP]
> **Respuesta:** a) $a = 5$ m/s², $\gamma_z = -25$ rad/s² (horario), $T = 10$ N; b) $v = 4$ m/s; c) el eje empuja 50 N hacia arriba.

### Si cambian los datos

- Polea **sin masa**: $T = 0$ y el bloque cae libre ($a = g$) si cuelga de un solo lado; con dos bloques (máquina de Atwood) las dos tensiones son iguales. Con polea **con masa**, las tensiones de los dos lados son **distintas** y su diferencia por $R$ es el torque.
- Con dos bloques, uno a cada lado (integrador, ej. 22): una ecuación por bloque y $(T_1 - T_2)\,R$ en la rotación.
- Si el eje no pasa por el centro de masa, el momento de inercia sale con **Steiner**: $I_O = I_{\text{cm}} + M\,d^2$.

> [!CAUTION]
> **Ojo:** (1) la tensión **no** es el peso del bloque: $T = 10$ N $< m\,g = 20$ N, porque el bloque acelera hacia abajo. (2) En el torque va el radio donde está **arrollada** la cuerda. (3) En la energía no olvidar el término $\tfrac12\,I\,\omega^2$: sin él daría $v = 5{,}66$ m/s.

<!-- salto-pagina -->

## Ejercicio 4 — Cilindro que baja rodando por un plano inclinado

> Un cilindro macizo y homogéneo de masa $m = 6$ kg y radio $R = 0{,}1$ m ($I_{\text{cm}} = \tfrac12\,m\,R^2$) se suelta desde el reposo en un plano inclinado 37° y baja **rodando sin deslizar**.
>
> a) Calcular la aceleración del centro de masa, la aceleración angular y la fuerza de rozamiento (módulo y sentido).
> b) ¿Cuál es el coeficiente de rozamiento estático mínimo para que ruede sin deslizar?
> c) Calcular la velocidad del centro de masa después de recorrer 3 m sobre el plano, por cinemática y por energía.

![](figuras/ej4_cilindro_plano.png)

### Lo que hay que saber

**Rodadura sin deslizar.** El punto de contacto P está instantáneamente quieto. Eso vincula la traslación con la rotación:

$$
v_{\text{cm}} = \omega\,R \qquad a_{\text{cm}} = |\gamma_z|\,R
$$

**Dos ecuaciones de Newton para un rígido que se traslada y rota**, tomando torques respecto del **centro de masa**:

$$
\sum \vec F = m\,\vec a_{\text{cm}} \qquad\qquad \sum \tau_z^{\text{(cm)}} = I_{\text{cm}}\,\gamma_z
$$

**El rozamiento de la rodadura es estático** ($f \le \mu_s\,N$), no vale $\mu_k\,N$: es una incógnita más. Se supone un sentido y el signo lo confirma. Como P no se desliza, **no trabaja**: en la rodadura se conserva la energía mecánica, con $K = \tfrac12\,m\,v_{\text{cm}}^2 + \tfrac12\,I_{\text{cm}}\,\omega^2$.

### Resolución

**Paso 1: ejes y fuerzas.** $x$ paralelo al plano hacia abajo, $y$ normal saliente (figura). $\mathrm{sen}\,37° = 0{,}6$, $\cos 37° = 0{,}8$.

$$
\vec w = (m\,g\,\mathrm{sen}\,37°;\ -m\,g\cos 37°) = (36;\,-48)\ \text{N} \qquad \vec N = (0;\,N) \qquad \vec f = (-f;\,0)
$$

(supongo $\vec f$ hacia arriba del plano).

**Paso 2: traslación.** En $y$ no hay aceleración: $N = {\color{RoyalBlue} 48\ \text{N}}$. En $x$:

$$
m\,g\,\mathrm{sen}\,37° - f = m\,a
$$

**Paso 3: rotación respecto del centro.** El peso actúa en el centro (torque nulo); la normal pasa por el centro (torque nulo). El rozamiento actúa en P, que desde el centro está en $(0;\,-R)$:

$$
\tau_z = 0 \cdot 0 - (-R)(-f) = -R\,f
$$

Rodar en $+x$ (hacia abajo a la derecha) es girar en sentido horario: $\gamma_z = -a/R$.

$$
\tfrac12\,m\,R^2\left(-\frac{a}{R}\right) = -R\,f \implies {\color{RoyalBlue} f = \tfrac12\,m\,a}
$$

**Paso 4 (a): resolver.** Reemplazo en la traslación:

$$
m\,g\,\mathrm{sen}\,37° - \tfrac12\,m\,a = m\,a \implies a = \frac{g\,\mathrm{sen}\,37°}{1{,}5} = \frac{6\ \text{m/s}^2}{1{,}5} = {\color{ForestGreen}\boxed{4\ \text{m/s}^2}}
$$

$$
{\color{ForestGreen}\boxed{\gamma_z = -\frac{4\ \text{m/s}^2}{0{,}1\ \text{m}} = -40\ \text{rad/s}^2}}
\qquad
{\color{ForestGreen}\boxed{f = \tfrac12 \cdot 6\ \text{kg} \cdot 4\ \tfrac{\text{m}}{\text{s}^2} = 12\ \text{N}}}
$$

$f$ salió positivo: el sentido supuesto (hacia arriba del plano) es el correcto. Sin rozamiento el cilindro deslizaría con $a = 6$ m/s²; el rozamiento lo frena un poco y lo hace girar.

**Paso 5 (b): $\mu_s$ mínimo.** Hace falta $f \le \mu_s\,N$:

$$
\mu_s \ge \frac{f}{N} = \frac{12\ \text{N}}{48\ \text{N}} = {\color{ForestGreen}\boxed{0{,}25}}
$$

**Paso 6 (c): velocidad.** Por cinemática, $v^2 = 2\,a\,d = 2 \cdot 4 \cdot 3\ \tfrac{\text{m}^2}{\text{s}^2} = 24\ \tfrac{\text{m}^2}{\text{s}^2}$, entonces ${\color{ForestGreen}\boxed{v_{\text{cm}} \approx 4{,}90\ \text{m/s}}}$.

Por energía: baja una altura $d\,\mathrm{sen}\,37° = 1{,}8$ m; con $\omega = v/R$, la energía cinética del cilindro es $\tfrac12\,m\,v^2 + \tfrac12\left(\tfrac12\,m\,R^2\right)\tfrac{v^2}{R^2} = \tfrac34\,m\,v^2$:

$$
m\,g\,(1{,}8\ \text{m}) = \tfrac34\,m\,v^2 \implies 108\ \text{J} = 4{,}5\ \text{kg} \cdot v^2 \implies v^2 = 24\ \tfrac{\text{m}^2}{\text{s}^2} \quad \checkmark
$$

> [!TIP]
> **Respuesta:** a) $a_{\text{cm}} = 4$ m/s², $\gamma_z = -40$ rad/s², $f = 12$ N hacia arriba del plano; b) $\mu_s \ge 0{,}25$; c) $v_{\text{cm}} \approx 4{,}90$ m/s.

### Si cambian los datos

Para cualquier cuerpo redondo con $I_{\text{cm}} = c\,m\,R^2$ que rueda por el plano:

$$
a = \frac{g\,\mathrm{sen}\,\alpha}{1 + c} \qquad f = \frac{c}{1 + c}\,m\,g\,\mathrm{sen}\,\alpha
$$

| Cuerpo | $c$ | $a$ con 37° |
|---|---|---|
| esfera maciza | $\tfrac25$ | 4,29 m/s² |
| cilindro macizo | $\tfrac12$ | 4 m/s² |
| aro o cilindro hueco | $1$ | 3 m/s² |

Si el cilindro está **tirado por una cuerda** arrollada en su periferia (integrador, ej. 25 y 26), la cuerda suma un término al torque, $\pm R\,F$, y el rozamiento puede cambiar de sentido: por eso siempre se supone uno y se mira el signo.

> [!CAUTION]
> **Ojo:** (1) el rozamiento de la rodadura **no** es $\mu_s\,N$: es lo que haga falta, y $\mu_s\,N$ es solo el tope. (2) En la energía, el rozamiento estático no resta nada. (3) Si te dan $I_{\text{cm}}$ respecto del centro, los torques van respecto del centro (o respecto de P, con Steiner: $I_P = I_{\text{cm}} + m\,R^2$, y entonces el rozamiento no aparece).

<!-- salto-pagina -->

## Ejercicio 5 — MAS horizontal con posición y velocidad iniciales

> Un cuerpo de masa $m = 0{,}5$ kg está unido a un resorte ideal horizontal de constante $k = 50$ N/m, sobre una superficie sin rozamiento. Se lo aparta $x_0 = 6$ cm de su posición de equilibrio y, en ese instante ($t = 0$), se le da una velocidad $v_0 = 0{,}8$ m/s alejándolo del equilibrio.
>
> a) Calcular la pulsación, el período y la frecuencia.
> b) Calcular la amplitud y la fase inicial, y escribir la ecuación horaria $x(t)$.
> c) Calcular la velocidad máxima, la aceleración máxima y la energía mecánica.
> d) ¿Qué fracción de la energía es cinética cuando $x = A/2$? ¿Qué velocidad tiene ahí?

![](figuras/ej5_x_t.png)

### Lo que hay que saber

**De dónde sale el MAS.** Con $x$ medido desde el equilibrio (resorte sin deformar), el resorte ejerce $F_x = -k\,x$ (ley de Hooke): siempre apunta hacia el equilibrio. La segunda ley queda

$$
m\,\frac{d^2x}{dt^2} = -k\,x \implies \frac{d^2x}{dt^2} = -\omega^2\,x \qquad \text{con} \qquad \omega = \sqrt{\frac{k}{m}}
$$

Esta es la **ecuación diferencial del MAS**: una función cuya derivada segunda es ella misma por $-\omega^2$. La cumple

$$
x(t) = A\cos(\omega\,t + \varphi_0)
$$

y derivando:

$$
v(t) = -A\,\omega\,\mathrm{sen}(\omega\,t + \varphi_0) \qquad a(t) = -A\,\omega^2\cos(\omega\,t + \varphi_0) = -\omega^2\,x \quad \checkmark
$$

**Las magnitudes.**

| Magnitud | Qué es | Fórmula | Unidad |
|---|---|---|---|
| $A$ (amplitud) | máximo alejamiento del equilibrio | de las condiciones iniciales | m |
| $\omega$ (pulsación, *angular frequency*) | qué tan rápido oscila | $\sqrt{k/m}$ | rad/s |
| $T$ (período) | tiempo de una oscilación completa | $2\pi/\omega$ | s |
| $f$ (frecuencia) | oscilaciones por segundo | $1/T$ | Hz |
| $\varphi_0$ (fase inicial) | en qué punto del ciclo arranca | de las condiciones iniciales | rad |

$\omega$, $T$ y $f$ dependen **solo** de $k$ y $m$, no de la amplitud ni de cómo se lo largó.

**$A$ y $\varphi_0$ salen de $x_0$ y $v_0$.** En $t = 0$: $x_0 = A\cos\varphi_0$ y $v_0 = -A\,\omega\,\mathrm{sen}\,\varphi_0$. Son las componentes de un vector de módulo $A$:

$$
A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega}\right)^2} \qquad \cos\varphi_0 = \frac{x_0}{A} \qquad \mathrm{sen}\,\varphi_0 = -\frac{v_0}{A\,\omega}
$$

El cuadrante de $\varphi_0$ sale de los **signos** del coseno y el seno (no de memoria con una tangente).

**Energía.** Sin rozamiento, $E = K + U$ es constante:

$$
E = \tfrac12\,m\,v^2 + \tfrac12\,k\,x^2 = \tfrac12\,k\,A^2 \implies v = \pm\,\omega\sqrt{A^2 - x^2}
$$

En el equilibrio ($x = 0$) toda la energía es cinética: $v_{\max} = A\,\omega$. En los extremos ($x = \pm A$) toda es potencial y la aceleración es máxima: $a_{\max} = A\,\omega^2$.

### Resolución

**Paso 1 (a).**

$$
{\color{ForestGreen}\boxed{\omega = \sqrt{\frac{50\ \text{N/m}}{0{,}5\ \text{kg}}} = 10\ \text{rad/s}}}
\qquad
{\color{ForestGreen}\boxed{T = \frac{2\pi}{10\ \text{s}^{-1}} \approx 0{,}628\ \text{s}}}
\qquad
{\color{ForestGreen}\boxed{f = \frac{1}{T} \approx 1{,}59\ \text{Hz}}}
$$

**Paso 2 (b): amplitud.** Eje $x$ positivo hacia donde se lo apartó: $x_0 = +0{,}06$ m y $v_0 = +0{,}8$ m/s (se aleja del equilibrio). $v_0/\omega = 0{,}08$ m:

$$
A = \sqrt{(0{,}06\ \text{m})^2 + (0{,}08\ \text{m})^2} = \sqrt{0{,}01\ \text{m}^2} = {\color{ForestGreen}\boxed{0{,}1\ \text{m} = 10\ \text{cm}}}
$$

Es mayor que $x_0$: como se lo empujó hacia afuera, sigue alejándose antes de volver (figura).

**Fase inicial.**

$$
\cos\varphi_0 = \frac{0{,}06}{0{,}1} = {\color{RoyalBlue} 0{,}6} \qquad \mathrm{sen}\,\varphi_0 = -\frac{0{,}8}{0{,}1 \cdot 10} = {\color{RoyalBlue} -0{,}8}
$$

Coseno positivo y seno negativo: cuarto cuadrante.

$$
{\color{ForestGreen}\boxed{\varphi_0 = -53{,}13° \approx -0{,}927\ \text{rad}}}
\qquad
{\color{ForestGreen}\boxed{x(t) = 0{,}1\ \text{m} \cdot \cos(10\,t - 0{,}927)}}
$$

con $t$ en segundos. Control: $x(0) = 0{,}1\cos(-0{,}927) = 0{,}06$ m ✓.

**Paso 3 (c).**

$$
{\color{ForestGreen}\boxed{v_{\max} = A\,\omega = 1\ \text{m/s}}}
\qquad
{\color{ForestGreen}\boxed{a_{\max} = A\,\omega^2 = 10\ \text{m/s}^2}}
\qquad
{\color{ForestGreen}\boxed{E = \tfrac12\,k\,A^2 = 0{,}25\ \text{J}}}
$$

Control con los datos iniciales: $\tfrac12 \cdot 0{,}5 \cdot 0{,}8^2 + \tfrac12 \cdot 50 \cdot 0{,}06^2 = 0{,}16 + 0{,}09 = 0{,}25$ J ✓.

**Paso 4 (d).** $U = \tfrac12\,k\,(A/2)^2 = \tfrac14 \cdot \tfrac12\,k\,A^2 = \tfrac14\,E$, entonces $K = \tfrac34\,E$:

$$
{\color{ForestGreen}\boxed{K = \tfrac34\,E = 0{,}1875\ \text{J}}}
\qquad
v = \pm\,\omega\sqrt{A^2 - \tfrac{A^2}{4}} = \pm\,10 \cdot 0{,}0866\ \tfrac{\text{m}}{\text{s}} = {\color{ForestGreen}\boxed{\pm\,0{,}866\ \text{m/s}}}
$$

Dos signos: pasa por $x = A/2$ yendo y volviendo.

> [!TIP]
> **Respuesta:** a) $\omega = 10$ rad/s, $T \approx 0{,}628$ s, $f \approx 1{,}59$ Hz; b) $A = 10$ cm, $\varphi_0 \approx -0{,}927$ rad, $x(t) = 0{,}1\cos(10\,t - 0{,}927)$ m; c) $v_{\max} = 1$ m/s, $a_{\max} = 10$ m/s², $E = 0{,}25$ J; d) $K = \tfrac34\,E$, $v = \pm\,0{,}866$ m/s.

### Si cambian los datos

- Se lo **suelta** (sin velocidad) desde $x_0$: $A = x_0$ y $\varphi_0 = 0$ (o $\pi$ si $x_0 < 0$).
- Se le da velocidad **en el equilibrio**: $A = v_0/\omega$ y $\varphi_0 = -\pi/2$ si $v_0 > 0$.
- Si $v_0$ fuera **hacia** el equilibrio ($v_0 < 0$), el seno sería positivo: $\varphi_0 = +0{,}927$ rad; la amplitud no cambia.
- Te dan $T$ y la fuerza máxima (integrador, ej. 34): $k = m\,(2\pi/T)^2$ y $F_{\max} = k\,A$.
- Resortes **en serie**: $\frac{1}{k_{\text{eq}}} = \frac{1}{k_1} + \frac{1}{k_2}$; en **paralelo**: $k_{\text{eq}} = k_1 + k_2$ (integrador, ej. 42).

> [!CAUTION]
> **Ojo:** (1) la calculadora en **radianes** para $\cos(\omega\,t + \varphi_0)$: $\omega\,t$ está en radianes. (2) $\omega$ (rad/s) no es $f$ (Hz): $\omega = 2\pi f$. (3) $A$ **no** es $x_0$ cuando hay velocidad inicial. (4) $\mathrm{arctan}$ solo devuelve ángulos entre $-90°$ y $90°$: el cuadrante se decide con los signos.

<!-- salto-pagina -->

## Ejercicio 6 — Resorte vertical y péndulo simple equivalente

> Un cuerpo de masa $m = 2$ kg cuelga en reposo de un resorte ideal fijo al techo, que en el equilibrio queda estirado $x_e = 5$ cm respecto de su longitud natural. Se baja el cuerpo 3 cm más y en $t = 0$ se lo suelta.
>
> a) Calcular la constante del resorte, el período y la ecuación horaria, con el eje $y$ hacia arriba y origen en el equilibrio.
> b) Calcular la velocidad máxima y la aceleración máxima.
> c) Calcular la fuerza máxima y la mínima que soporta el techo.
> d) ¿Cuál es la mayor amplitud con la que el resorte nunca queda comprimido?
> e) ¿Qué longitud debería tener un péndulo simple para oscilar con el mismo período?

![](figuras/ej6_resorte_vertical.png)

### Lo que hay que saber

**Resorte vertical: el peso solo corre el equilibrio.** En el equilibrio, el resorte estirado $x_e$ sostiene el peso:

$$
k\,x_e = m\,g \implies x_e = \frac{m\,g}{k}
$$

Si se mide la posición $y$ **desde ese equilibrio**, el peso y la parte $k\,x_e$ del resorte se cancelan siempre, y queda $m\,\ddot y = -k\,y$: el **mismo MAS** que en horizontal, con la misma $\omega = \sqrt{k/m}$. Lo único distinto es dónde está el centro de la oscilación.

**Fuerza sobre el techo.** El resorte tira del techo con $k$ por su estiramiento **total** respecto de la longitud natural. Con $y$ hacia arriba desde el equilibrio, el estiramiento es $x_e - y$:

$$
F_{\text{techo}} = k\,(x_e - y) \qquad \text{máxima abajo } (y = -A), \ \text{mínima arriba } (y = +A)
$$

Si $A > x_e$, arriba el resorte queda **comprimido** y empuja el techo hacia arriba.

**Péndulo simple.** Una masa puntual colgada de un hilo de largo $L$, apartada un ángulo **chico**: la componente del peso a lo largo del arco es $-m\,g\,\mathrm{sen}\,\theta \approx -m\,g\,\frac{s}{L}$, como un resorte de constante $m\,g/L$. Entonces

$$
\omega = \sqrt{\frac{g}{L}} \qquad T = 2\pi\sqrt{\frac{L}{g}}
$$

No depende de la masa ni de la amplitud (mientras el ángulo sea chico).

### Resolución

**Paso 1 (a): constante, período.**

$$
k = \frac{m\,g}{x_e} = \frac{20\ \text{N}}{0{,}05\ \text{m}} = {\color{ForestGreen}\boxed{400\ \text{N/m}}}
\qquad
\omega = \sqrt{\frac{400}{2}}\ \tfrac{\text{rad}}{\text{s}} = {\color{RoyalBlue} 14{,}14\ \text{rad/s}}
\qquad
{\color{ForestGreen}\boxed{T = \frac{2\pi}{\omega} \approx 0{,}444\ \text{s}}}
$$

**Ecuación horaria.** Se lo suelta (velocidad nula) en $y_0 = -0{,}03$ m: es un extremo, $A = {\color{RoyalBlue} 0{,}03\ \text{m}}$. $\cos\varphi_0 = y_0/A = -1 \implies \varphi_0 = \pi$:

$$
{\color{ForestGreen}\boxed{y(t) = 0{,}03\ \text{m} \cdot \cos(14{,}14\,t + \pi) = -0{,}03\ \text{m} \cdot \cos(14{,}14\,t)}}
$$

**Paso 2 (b).**

$$
{\color{ForestGreen}\boxed{v_{\max} = A\,\omega = 0{,}03 \cdot 14{,}14\ \tfrac{\text{m}}{\text{s}} \approx 0{,}424\ \text{m/s}}}
\qquad
{\color{ForestGreen}\boxed{a_{\max} = A\,\omega^2 = 0{,}03 \cdot 200\ \tfrac{\text{m}}{\text{s}^2} = 6\ \text{m/s}^2}}
$$

**Paso 3 (c): techo.** Abajo el resorte está estirado $5 + 3 = 8$ cm; arriba, $5 - 3 = 2$ cm (sigue estirado):

$$
{\color{ForestGreen}\boxed{F_{\max} = 400\ \tfrac{\text{N}}{\text{m}} \cdot 0{,}08\ \text{m} = 32\ \text{N}}}
\qquad
{\color{ForestGreen}\boxed{F_{\min} = 400\ \tfrac{\text{N}}{\text{m}} \cdot 0{,}02\ \text{m} = 8\ \text{N}}}
$$

las dos tirando del techo hacia abajo. Control: el promedio, 20 N, es el peso (en el equilibrio el techo sostiene justo el peso).

**Paso 4 (d).** Para que arriba el estiramiento no se haga negativo, $x_e - A \ge 0$:

$$
{\color{ForestGreen}\boxed{A_{\max} = x_e = 5\ \text{cm}}}
$$

**Paso 5 (e): péndulo.** Mismo período, misma $\omega$: $\frac{g}{L} = \frac{k}{m}$:

$$
L = \frac{g}{\omega^2} = \frac{10\ \text{m/s}^2}{200\ \text{s}^{-2}} = {\color{ForestGreen}\boxed{0{,}05\ \text{m} = 5\ \text{cm}}}
$$

Es justo $x_e$: como $\frac{m}{k} = \frac{x_e}{g}$, un resorte vertical oscila **siempre** como un péndulo de largo igual a su estiramiento de equilibrio. Por eso en el integrador (ej. 35) el estiramiento sale del período solo, sin la masa.

> [!TIP]
> **Respuesta:** a) $k = 400$ N/m, $T \approx 0{,}444$ s, $y(t) = -0{,}03\cos(14{,}14\,t)$ m; b) $v_{\max} \approx 0{,}424$ m/s, $a_{\max} = 6$ m/s²; c) 32 N y 8 N; d) 5 cm; e) $L = 5$ cm.

### Si cambian los datos

- Te dan la **longitud** del resorte en vez del estiramiento (integrador, ej. 39 y 41): primero restar la longitud natural, $x_e = \ell_{\text{eq}} - \ell_0$.
- Con $A > x_e$ (por ejemplo, 7 cm acá): arriba el resorte queda comprimido 2 cm y **empuja** el techo con 8 N hacia arriba.
- Eje $y$ **hacia abajo**: la misma situación da $\varphi_0 = 0$ (integrador, ej. 41). La física no cambia; el signo de la fase depende del eje.
- **Péndulo físico** (un rígido que oscila): $T = 2\pi\sqrt{\frac{I_O}{m\,g\,d}}$, con $d$ del pivote al centro de masa e $I_O$ por Steiner (integrador, ej. 43).

> [!CAUTION]
> **Ojo:** (1) la fuerza en el techo usa el estiramiento **total** ($x_e \pm A$), no solo $A$. (2) El período **no** depende de $g$ en el resorte (el peso solo corre el equilibrio); en el péndulo sí. (3) En el péndulo, $L$ va en metros y $T$ no depende de la masa.

<!-- salto-pagina -->

## Ejercicio 7 — Cubo de madera que flota

> Un cubo de madera de arista $a = 20$ cm flota en agua ($\rho_a = 1000$ kg/m³) con $h_s = 12$ cm de su altura sumergida. La presión atmosférica es $p_0 = 101\,300$ Pa.
>
> a) Calcular la densidad de la madera.
> b) ¿Qué masa máxima se puede apoyar sobre el cubo sin que se moje la carga (cubo justo al ras del agua)?
> c) En la situación inicial, calcular la presión (absoluta y manométrica) sobre la cara inferior del cubo, y verificar que la fuerza que el agua hace sobre esa cara sostiene al cubo.

![](figuras/ej7_cubo_flota.png)

### Lo que hay que saber

**Densidad y presión.** Densidad $\rho = \dfrac{m}{V}$ (kg/m³; el agua, 1000 kg/m³ = 1 g/cm³ = 1 kg/dm³). Presión $p = \dfrac{F_\perp}{A}$: fuerza perpendicular por unidad de área, en pascales (1 Pa = 1 N/m²). Un fluido en reposo empuja **perpendicular** a cualquier superficie que toque.

**Teorema fundamental de la hidrostática.** En un líquido en reposo, la presión aumenta con la profundidad $h$ (medida desde la superficie):

$$
p = p_0 + \rho\,g\,h
$$

Sale de pensar en una columna de líquido: la presión de abajo tiene que sostener, además de $p_0$, el peso de la columna, $\rho\,g\,h$ por unidad de área. Consecuencias: a la **misma profundidad**, la misma presión (vasos comunicantes); y un aumento de presión en un punto se transmite a todo el líquido (**Pascal**, prensa hidráulica). La **presión manométrica** es lo que se suma a la atmosférica: $p_{\text{man}} = p - p_0 = \rho\,g\,h$.

**Principio de Arquímedes.** Un cuerpo sumergido (todo o en parte) recibe una fuerza hacia arriba, el **empuje**, igual al **peso del líquido desalojado**:

$$
B = \rho_{\text{líquido}}\,g\,V_{\text{sumergido}}
$$

Sale del teorema anterior: la cara de abajo está más profunda que la de arriba y recibe más presión; las fuerzas laterales se cancelan de a pares.

**Flotación.** Un cuerpo que flota en equilibrio cumple $B = w$:

$$
\rho_{\text{líq}}\,g\,V_s = \rho_c\,g\,V \implies \frac{V_s}{V} = \frac{\rho_c}{\rho_{\text{líq}}}
$$

La fracción sumergida es el cociente de densidades. Si $\rho_c > \rho_{\text{líq}}$, se hunde.

### Resolución

**Paso 1 (a): densidad.** $V = (0{,}2\ \text{m})^3 = {\color{RoyalBlue} 0{,}008\ \text{m}^3}$. Para un cubo, la fracción de volumen sumergida es la fracción de altura, $\frac{12}{20} = 0{,}6$:

$$
\rho_c = 0{,}6 \cdot \rho_a = {\color{ForestGreen}\boxed{600\ \text{kg/m}^3}}
\qquad
m_c = 600\ \tfrac{\text{kg}}{\text{m}^3} \cdot 0{,}008\ \text{m}^3 = {\color{RoyalBlue} 4{,}8\ \text{kg}}\ \ (w = 48\ \text{N})
$$

**Paso 2 (b): carga máxima.** Al ras del agua, el cubo está todo sumergido y el empuje es el máximo posible:

$$
B_{\max} = \rho_a\,g\,V = 1000 \cdot 10 \cdot 0{,}008\ \text{N} = {\color{RoyalBlue} 80\ \text{N}}
$$

En equilibrio, el empuje sostiene al cubo **y** a la carga:

$$
B_{\max} = w_c + m\,g \implies m = \frac{80\ \text{N} - 48\ \text{N}}{10\ \text{m/s}^2} = {\color{ForestGreen}\boxed{3{,}2\ \text{kg}}}
$$

**Paso 3 (c): presión en la cara inferior.** Está a $h_s = 0{,}12$ m de profundidad:

$$
{\color{ForestGreen}\boxed{p_{\text{man}} = \rho_a\,g\,h_s = 1000 \cdot 10 \cdot 0{,}12\ \text{Pa} = 1200\ \text{Pa}}}
\qquad
{\color{ForestGreen}\boxed{p = 101\,300\ \text{Pa} + 1200\ \text{Pa} = 102\,500\ \text{Pa}}}
$$

**Verificación.** La cara superior recibe $p_0$ (aire) y la inferior $p_0 + 1200$ Pa: la atmosférica se cancela. Lo que queda, sobre el área $a^2 = 0{,}04\ \text{m}^2$:

$$
F = p_{\text{man}}\,a^2 = 1200\ \text{Pa} \cdot 0{,}04\ \text{m}^2 = 48\ \text{N} = w \quad \checkmark
$$

Ese es el empuje: $\rho_a\,g\,(a^2\,h_s)$ = peso del agua desalojada. Arquímedes y la presión son la misma cosa vista de dos maneras.

> [!TIP]
> **Respuesta:** a) $\rho_c = 600$ kg/m³; b) 3,2 kg; c) $p_{\text{man}} = 1200$ Pa, $p = 102\,500$ Pa; $p_{\text{man}} \cdot a^2 = 48$ N, igual al peso.

### Si cambian los datos

- La carga está **colgada debajo** del cubo y sumergida: también recibe empuje y hay que restarlo de su peso.
- **Tronco** o **balsa** que sostiene personas (integrador, ej. 48 y 49): mismo planteo, $B_{\max} = w_{\text{balsa}} + w_{\text{carga}}$; la cantidad de troncos se **redondea hacia arriba**.
- Cuerpo **entre dos líquidos** (integrador, ej. 46): cada líquido empuja con su parte, $B_1 + B_2 = w$.
- **Tubo en U** con dos líquidos: igualar presiones a la misma altura en el mismo líquido, $\rho_1\,h_1 = \rho_2\,h_2$.

> [!CAUTION]
> **Ojo:** (1) en el empuje va la densidad del **líquido**, no la del cuerpo. (2) En b) no olvidar el peso del propio cubo: el empuje sostiene todo (es el error típico del tronco, integrador ej. 48). (3) Unidades: g/cm³ $\times 1000$ = kg/m³; cm³ $\times 10^{-6}$ = m³.

<!-- salto-pagina -->

## Ejercicio 8 — Cuerpo colgado de un dinamómetro: aire, agua y otro líquido

> Un cuerpo macizo cuelga de un dinamómetro. En el aire, el dinamómetro marca 30 N; con el cuerpo totalmente sumergido en agua ($\rho_a = 1000$ kg/m³), marca 20 N; totalmente sumergido en otro líquido, marca 22 N. El cuerpo no toca el recipiente.
>
> a) Calcular el volumen del cuerpo.
> b) Calcular la densidad del cuerpo.
> c) Calcular la densidad del otro líquido.
> d) El recipiente con agua está apoyado sobre una balanza. ¿Cuánto cambia la lectura de la balanza al sumergir el cuerpo (sin que toque el fondo)?

![](figuras/ej8_dinamometro.png)

### Lo que hay que saber

**Peso aparente.** Lo que marca el dinamómetro es la tensión del hilo. Con el cuerpo en equilibrio y $y$ hacia arriba:

$$
T + B - w = 0 \implies T = w - B
$$

En el aire el empuje es despreciable: $T = w$. Sumergido, el dinamómetro marca **menos**, y la diferencia es exactamente el empuje: $B = w - T$.

**Por qué sirve para medir.** El cuerpo totalmente sumergido desaloja su propio volumen $V$, así que $B = \rho_{\text{líq}}\,g\,V$. Con un líquido conocido (el agua) se obtiene $V$; con $V$ conocido, otro líquido da su densidad. Es el método de Arquímedes de la corona (y el del TP6 del laboratorio).

**Tercera ley.** Si el agua empuja al cuerpo hacia arriba con $B$, el cuerpo empuja al agua hacia abajo con $B$, y eso llega al fondo del recipiente.

### Resolución

**Paso 1 (a): volumen.** En agua, $B_a = 30\ \text{N} - 20\ \text{N} = {\color{RoyalBlue} 10\ \text{N}}$:

$$
V = \frac{B_a}{\rho_a\,g} = \frac{10\ \text{N}}{1000\ \tfrac{\text{kg}}{\text{m}^3} \cdot 10\ \tfrac{\text{m}}{\text{s}^2}} = {\color{ForestGreen}\boxed{10^{-3}\ \text{m}^3 = 1\ \text{L}}}
$$

**Paso 2 (b): densidad del cuerpo.** $m = w/g = 3$ kg:

$$
\rho_c = \frac{3\ \text{kg}}{10^{-3}\ \text{m}^3} = {\color{ForestGreen}\boxed{3000\ \text{kg/m}^3}}
$$

Atajo: $\dfrac{\rho_c}{\rho_a} = \dfrac{w}{B_a} = \dfrac{30}{10} = 3$ (el volumen se simplifica).

**Paso 3 (c): densidad del otro líquido.** $B_L = 30\ \text{N} - 22\ \text{N} = {\color{RoyalBlue} 8\ \text{N}}$, con el mismo $V$:

$$
\rho_L = \frac{B_L}{g\,V} = \frac{8\ \text{N}}{10\ \tfrac{\text{m}}{\text{s}^2} \cdot 10^{-3}\ \text{m}^3} = {\color{ForestGreen}\boxed{800\ \text{kg/m}^3}}
$$

Atajo: $\dfrac{\rho_L}{\rho_a} = \dfrac{B_L}{B_a} = 0{,}8$. Empuja menos que el agua: es menos denso.

**Paso 4 (d): balanza.** El cuerpo empuja el agua hacia abajo con $B_a = 10$ N (tercera ley):

$$
{\color{ForestGreen}\boxed{\text{la balanza marca } 10\ \text{N más}}}
$$

Control con el sistema completo: antes, balanza + dinamómetro sostenían recipiente y agua (balanza) y cuerpo (30 N en el dinamómetro). Después, el dinamómetro sostiene 10 N menos: esos 10 N los sostiene ahora la balanza.

> [!TIP]
> **Respuesta:** a) $V = 1$ L; b) $\rho_c = 3000$ kg/m³; c) $\rho_L = 800$ kg/m³; d) la balanza marca 10 N más.

### Si cambian los datos

- Te dan la **densidad del cuerpo** y la tensión en un líquido desconocido (integrador, ej. 47): $V = m/\rho_c$ y después $\rho_L = (w - T)/(g\,V)$.
- Cuerpo **menos denso** que el líquido, atado al fondo con un hilo o un resorte (integrador, ej. 45 y 50): ahora $B = w + T$ (el hilo tira hacia abajo), y el resorte queda **estirado**.
- Cuerpo **a medias** sumergido: el empuje es con el volumen sumergido solamente (con medio cuerpo en agua, acá, $T = 25$ N).
- Si se **corta el hilo**, el cuerpo acelera hacia abajo con $a = g\,(1 - \rho_L/\rho_c)$ (integrador, ej. 51).

> [!CAUTION]
> **Ojo:** (1) el dinamómetro **no** mide el peso cuando el cuerpo está sumergido: mide $w - B$. (2) El empuje no depende de la profundidad ni del material del cuerpo, solo del volumen sumergido y del líquido. (3) Si $T$ diera negativa, el cuerpo flotaría: hay que replantear con flotación.

<!-- salto-pagina -->

## Hoja de fórmulas

| Tema | Fórmula | Se usa en |
|---|---|---|
| Cantidad de movimiento | $\sum m\,\vec v$ antes $=$ después (solo en el choque) | Ej. 1, 2 |
| Choque plástico | $m_1\,v_1 + m_2\,v_2 = (m_1 + m_2)\,v'$; se pierde $K$ | Ej. 1 |
| Choque elástico, blanco en reposo | $v_1' = \frac{m_1 - m_2}{m_1 + m_2}\,v_1$; $v_2' = \frac{2\,m_1}{m_1 + m_2}\,v_1$ | Ej. 1, 2 |
| Resorte con bloque libre | máxima compresión: misma velocidad | Ej. 2 |
| Energía | $W_{nc} = \Delta E$; $E = K + U$; $U_{\text{el}} = \tfrac12\,k\,x^2$; $W_f = -\mu_k\,N\,d$ | Ej. 1–4 |
| Rotación | $\sum\tau_z = I\,\gamma_z$; $\tau_z = x\,F_y - y\,F_x$ | Ej. 3, 4 |
| Vínculos | cuerda: $a = \lvert\gamma_z\rvert\,R$; rodadura: $v_{\text{cm}} = \omega\,R$ | Ej. 3, 4 |
| Energía del rígido | $K = \tfrac12\,m\,v_{\text{cm}}^2 + \tfrac12\,I_{\text{cm}}\,\omega^2$ | Ej. 3, 4 |
| Momentos de inercia | disco/cilindro $\tfrac12 m R^2$; esfera $\tfrac25 m R^2$; aro $m R^2$; varilla $\tfrac1{12} m L^2$ | Ej. 3, 4 |
| Steiner | $I_O = I_{\text{cm}} + m\,d^2$ | Ej. 3, 6 |
| Rodadura por un plano | $a = \frac{g\,\mathrm{sen}\,\alpha}{1 + c}$ con $I_{\text{cm}} = c\,m\,R^2$; $f \le \mu_s N$ | Ej. 4 |
| MAS | $\ddot x = -\omega^2 x$; $x = A\cos(\omega t + \varphi_0)$; $\omega = \sqrt{k/m}$; $T = 2\pi/\omega$; $f = 1/T$ | Ej. 5, 6 |
| Condiciones iniciales | $A = \sqrt{x_0^2 + (v_0/\omega)^2}$; $\cos\varphi_0 = x_0/A$; $\mathrm{sen}\,\varphi_0 = -v_0/(A\omega)$ | Ej. 5, 6 |
| Energía del MAS | $E = \tfrac12 k A^2$; $v = \pm\,\omega\sqrt{A^2 - x^2}$; $v_{\max} = A\omega$; $a_{\max} = A\omega^2$ | Ej. 5 |
| Resorte vertical | $x_e = m\,g/k$; techo: $k\,(x_e - y)$ | Ej. 6 |
| Péndulo simple / físico | $T = 2\pi\sqrt{L/g}$; $T = 2\pi\sqrt{I_O/(m\,g\,d)}$ | Ej. 6 |
| Resortes | serie: $\frac1{k_{\text{eq}}} = \frac1{k_1} + \frac1{k_2}$; paralelo: $k_{\text{eq}} = k_1 + k_2$ | Ej. 5 |
| Hidrostática | $\rho = m/V$; $p = F/A$; $p = p_0 + \rho\,g\,h$ | Ej. 7 |
| Arquímedes | $B = \rho_{\text{líq}}\,g\,V_s$; flota: $V_s/V = \rho_c/\rho_{\text{líq}}$; peso aparente: $T = w - B$ | Ej. 7, 8 |


<!-- solo-md -->

---

**Fuentes:** `../integrador/Integrador_2do_Parcial.md` (modelos de examen de los que salen los planteos: parciales de Vella Z1054, examen tipo FRBA, guía extra, parcial 2002); `../../Programa- Bibliografia.pdf` (unidades: fluidos en equilibrio, MAS, dinámica del cuerpo rígido); Sears, Zemansky, Young y Freedman, *Física universitaria*, vol. 1, 11.ª ed. (caps. 8, 9, 10, 13 y 14); formato tomado de `analisis_matematico_i/2do_parcial/modelo/`. Ejercicios nuevos, con todos los resultados verificados con `assert` en `figuras_practica.py`.

<!-- /solo-md -->
