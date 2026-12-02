# Práctica a medida para el 2do parcial de Física I — segunda versión

Ocho ejercicios, **dos por tema**, con el mismo formato que la primera práctica (carpeta `practica_examen/`), pero armados con la información nueva de la cátedra. La dificultad es la de los modelos y no se les agrega nada. Lo nuevo es la sección **«Cómo pensarlo»**: antes de cada resolución, una cadena de preguntas que lleva del enunciado al planteo. La idea es que, frente a un ejercicio con otros datos, sepas qué preguntarte primero.

**Lo que se sabe del examen:**

| Tema | Información | Ejercicios de esta práctica |
|------|------------------|-----------|
| Choque con resorte | la profesora contó uno: una partícula choca en forma plástica contra un bloque que comprime un resorte; se pide hasta la máxima compresión, no lo que pasa cuando el resorte vuelve | 1 (es el de Vella R1, integrador 6), 2 (el mismo, al revés) |
| Cuerpo rígido | el **integrador 21** estaría en el parcial; ese ejercicio usa el resultado del **20** | 3 (integrador 21, deducido desde cero), 4 (integrador 20 con la condición del 21) |
| MAS | sin información nueva | 5, 6 |
| Hidrostática | la profesora habló del tema; el **integrador 48** y el **49** estarían en el parcial | 7 (integrador 48), 8 (integrador 49) |

> [!NOTE]
> Un compañero que tuvo **otro ayudante** cuenta que le pasaron un ejercicio más de rígido, «lo mismo de siempre», y que en su examen **no hubo MAS**. No está confirmado para tu comisión: los ejercicios 5 y 6 quedan, por las dudas.

| Ej. | Qué se pide | Respuesta |
|--|-----------|-------------|
| 1 | Partícula que se incrusta en un bloque apoyado en un resorte, con rozamiento | $v' = 0{,}7$ m/s; se pierde el 90 %; $x \approx 5{,}0$ cm |
| 2 | El mismo choque al revés: de la compresión a la velocidad de la bala | $v' = 3$ m/s; $v = 300$ m/s; queda el 1 % |
| 3 | Ángulo máximo para que una esfera ruede sin resbalar | $\theta_{\max} = \arctan\left(\tfrac72\,\mu_s\right)$; con $\mu_s = 0{,}2$, 35,0° |
| 4 | Esfera, cilindro y aro por el mismo plano | $a$ = 3,57; 3,33; 2,5 m/s²; $t$ = 1,67; 1,73; 2,00 s; ruedan los tres hasta 31,0° |
| 5 | MAS a partir del período y la fuerza máxima | $k = 100$ N/m; $A = 5$ cm; en $A/4$, $K$ = 93,75 % de $E$ |
| 6 | Resorte vertical: lo que dice el período solo | $x_e = 10$ cm; $A = 10$ cm; techo: de 0 a 20 N |
| 7 | Tronco que sostiene a un hombre | $d \approx 0{,}714$ m; sin el hombre, 80 % sumergido |
| 8 | Balsa de troncos | 5 troncos; 98,9 % sumergidos; como máximo 3 niños |

Se usa $g = 10\ \text{m/s}^2$ y la notación del curso, con el término del Sears en inglés: $\vec w$ peso (*weight*), $\vec N$ normal, $\vec f$ rozamiento (*friction*), $\vec B$ empuje (*buoyant force*), $K$ energía cinética, $U$ energía potencial, $W$ trabajo (*work*), $\vec p$ cantidad de movimiento (*momentum*), $I$ momento de inercia, $\tau_z$ torque, $\gamma_z$ aceleración angular. Rotación: eje $z$ saliente de la hoja, positivo antihorario, $\tau_z = x\,F_y - y\,F_x$.

Colores: ${\color{RoyalBlue}\text{azul}}$, resultado intermedio; ${\color{ForestGreen}\boxed{\text{verde en recuadro}}}$, resultado final.

> [!NOTE]
> Conviene leer el enunciado, responder las preguntas de «Cómo pensarlo» **sin mirar las respuestas** y recién después intentar la cuenta.

<!-- salto-pagina -->

## Ejercicio 1 — Partícula que se incrusta en un bloque apoyado en un resorte

> Una partícula de 100 g de masa se lanza en dirección horizontal con una velocidad de 7 m/s y choca en forma perfectamente plástica contra un bloque de 900 g de masa, que se encuentra en reposo sobre una superficie horizontal y en contacto con un resorte ideal no deformado ($k = 98$ N/m). El coeficiente de roce cinético entre el bloque y la superficie es $\mu_k = 0{,}25$.
>
> a) ¿Con qué velocidad sale el conjunto después del choque?
> b) ¿Cuánta energía cinética se pierde en el choque?
> c) Determinar la máxima compresión del resorte.

![](figuras/ej1_choque_resorte.png)

Es el ejercicio de Vella tomado dos veces (integrador, ej. 6), que coincide con el que contó la profesora; los incisos a) y b) son pasos intermedios agregados para ordenar el razonamiento.

### Lo que hay que saber

| Etapa | Qué se conserva | Por qué |
|---|---|---|
| Choque (instantes) | cantidad de movimiento del sistema, $\sum m\,\vec v$ | las fuerzas entre partícula y bloque son internas; las externas no llegan a cambiar $\vec p$ en un tiempo tan corto |
| Compresión | nada se conserva solo: se usa $W_{nc} = \Delta E$ | el resorte es conservativo ($U = \tfrac12\,k\,x^2$), el rozamiento no ($W_f = -\mu_k\,N\,d$) |

**Choque plástico:** salen juntos, $m\,v = (m + M)\,v'$, y se pierde energía cinética. **Máxima compresión:** el bloque se detiene un instante, $K = 0$.

### Cómo pensarlo

1. **¿Cuántas etapas hay y dónde termina cada una?** Dos: el choque (termina cuando salen juntos) y la compresión (termina cuando se detienen). El dato de cada etapa sale de la anterior: la velocidad después del choque es el punto de partida de la compresión.
2. **¿Puedo usar energía en el choque?** No: es plástico, se pierde energía cinética. En el choque solo vale la cantidad de movimiento.
3. **¿Puedo usar cantidad de movimiento en la compresión?** No: el resorte está fijo a la pared, que es una fuerza externa. Ahí va el balance de energía.
4. **¿Qué fuerzas no conservativas trabajan en la compresión, y a lo largo de qué distancia?** El rozamiento, a lo largo de $x$, la misma compresión que se busca (el bloque ya estaba apoyado en el resorte). Por eso la incógnita aparece dos veces: en $\tfrac12\,k\,x^2$ y en $f\,x$. Va a salir una **cuadrática**.
5. **¿Qué raíz elijo?** La positiva: la otra sería una compresión «hacia el otro lado».

### Resolución

**Paso 1 (a): choque.** Eje $x$ hacia la derecha:

$$
v' = \frac{m\,v}{m + M} = \frac{0{,}1\ \text{kg} \cdot 7\ \tfrac{\text{m}}{\text{s}}}{1\ \text{kg}} = {\color{ForestGreen}\boxed{0{,}7\ \text{m/s}}}
$$

**Paso 2 (b): energía perdida.**

$$
K_{\text{antes}} = \tfrac12 \cdot 0{,}1\ \text{kg} \cdot \left(7\ \tfrac{\text{m}}{\text{s}}\right)^2 = {\color{RoyalBlue} 2{,}45\ \text{J}}
\qquad
K' = \tfrac12 \cdot 1\ \text{kg} \cdot \left(0{,}7\ \tfrac{\text{m}}{\text{s}}\right)^2 = {\color{RoyalBlue} 0{,}245\ \text{J}}
$$

$$
\Delta K = 0{,}245\ \text{J} - 2{,}45\ \text{J} = {\color{ForestGreen}\boxed{-2{,}205\ \text{J}}}\quad \text{(se pierde el 90 \%)}
$$

**Paso 3 (c): compresión.** $N = (m + M)\,g = 10$ N, entonces $f = 0{,}25 \cdot 10\ \text{N} = {\color{RoyalBlue} 2{,}5\ \text{N}}$. Con $W_{nc} = E_{\text{final}} - E_{\text{inicial}}$:

$$
\underbrace{-f\,x}_{W_{nc}} = \underbrace{\tfrac12\,k\,x^2}_{E_{\text{final}}} - \underbrace{\tfrac12\,(m + M)\,v'^2}_{E_{\text{inicial}}}
\implies
-2{,}5\,x = 49\,x^2 - 0{,}245
\implies
49\,x^2 + 2{,}5\,x - 0{,}245 = 0
$$

(coeficientes en N/m, N y J). Con la fórmula de la cuadrática:

$$
x = \frac{-2{,}5 \pm \sqrt{2{,}5^2 + 4 \cdot 49 \cdot 0{,}245}}{2 \cdot 49} = \frac{-2{,}5 \pm 7{,}367}{98} \implies {\color{ForestGreen}\boxed{x \approx 0{,}0497\ \text{m} \approx 5{,}0\ \text{cm}}}
$$

**Control.** Los 0,245 J del conjunto se reparten en $\tfrac12 \cdot 98 \cdot 0{,}0497^2 \approx 0{,}121$ J en el resorte y $2{,}5 \cdot 0{,}0497 \approx 0{,}124$ J perdidos por rozamiento: suman 0,245 J ✓.

> [!TIP]
> **Respuesta:** a) $v' = 0{,}7$ m/s; b) se pierden 2,205 J (90 %); c) $x \approx 5{,}0$ cm.

### Si cambian los datos

- **Sin rozamiento:** toda la energía del conjunto va al resorte, $x = v'\sqrt{(m + M)/k} \approx 7{,}07$ cm. Con rozamiento da menos, como tiene que ser.
- El bloque está a una **distancia $d$** del resorte: el rozamiento trabaja en $d + x$ (primera práctica, ej. 1).
- El bloque **no está apoyado en una pared**, sino que lleva el resorte contra otro bloque libre: en la máxima compresión los dos tienen la **misma velocidad**, no cero (primera práctica, ej. 2).

> [!CAUTION]
> **Ojo:** (1) usar la energía de la partícula **sola** contra el resorte, $\tfrac12\,m\,v^2 = \tfrac12\,k\,x^2$, da 22,4 cm: más de cuatro veces el resultado, porque ignora el 90 % perdido en el choque. (2) La normal es el peso del **conjunto**, $(m + M)\,g$. (3) Lo que pasa cuando el resorte se estira de vuelta no se pide.

<!-- salto-pagina -->

## Ejercicio 2 — El mismo choque al revés: de la compresión a la velocidad

> Una bala de 20 g se incrusta en un bloque de 1,98 kg que está en reposo sobre un piso horizontal, apoyado contra un resorte ideal no deformado de constante $k = 1600$ N/m, fijo a una pared. El coeficiente de rozamiento cinético entre el bloque y el piso es $\mu_k = 0{,}5$. Se mide que el resorte se comprime como máximo 10 cm.
>
> a) ¿Con qué velocidad salió el conjunto después del choque?
> b) ¿Con qué velocidad venía la bala?
> c) ¿Qué fracción de la energía cinética de la bala llegó a la etapa de compresión?

![](figuras/ej2_bala_resorte.png)

### Lo que hay que saber

Las mismas dos etapas que en el ejercicio 1, recorridas **de atrás para adelante**: el dato está al final (la compresión) y la incógnita al principio (la velocidad de la bala). Cada etapa se resuelve con la misma ley de antes; solo cambia qué se despeja.

### Cómo pensarlo

1. **¿Qué etapa tiene todos sus datos?** La compresión: se conocen $k$, $x$, $\mu_k$ y las masas. La única incógnita es la velocidad con la que empezó, $v'$. Se empieza por ahí.
2. **¿Adónde fue la energía cinética del conjunto?** A dos lugares: al resorte ($\tfrac12\,k\,x^2$) y al rozamiento ($f\,x$). Ahora no hay cuadrática: $x$ es dato.
3. **Con $v'$, ¿cómo vuelvo al choque?** Con la cantidad de movimiento, despejando la velocidad de la bala: $v = \frac{m + M}{m}\,v'$.
4. **¿Por qué no ir directo de la energía del resorte a la bala?** Porque en el choque se pierde casi toda la energía. Ese atajo es justamente el error que hay que evitar.

### Resolución

**Paso 1 (a): compresión hacia atrás.** $N = (m + M)\,g = 20$ N, $f = 0{,}5 \cdot 20\ \text{N} = {\color{RoyalBlue} 10\ \text{N}}$:

$$
\tfrac12\,(m + M)\,v'^2 = \tfrac12\,k\,x^2 + f\,x = \underbrace{\tfrac12 \cdot 1600 \cdot 0{,}1^2}_{8\ \text{J}} + \underbrace{10 \cdot 0{,}1}_{1\ \text{J}} = {\color{RoyalBlue} 9\ \text{J}}
$$

$$
v' = \sqrt{\frac{2 \cdot 9\ \text{J}}{2\ \text{kg}}} = {\color{ForestGreen}\boxed{3\ \text{m/s}}}
$$

**Paso 2 (b): choque hacia atrás.**

$$
m\,v = (m + M)\,v' \implies v = \frac{2\ \text{kg}}{0{,}02\ \text{kg}} \cdot 3\ \tfrac{\text{m}}{\text{s}} = {\color{ForestGreen}\boxed{300\ \text{m/s}}}
$$

**Paso 3 (c): fracción.** $K_{\text{bala}} = \tfrac12 \cdot 0{,}02 \cdot 300^2 = {\color{RoyalBlue} 900\ \text{J}}$:

$$
\frac{K'}{K_{\text{bala}}} = \frac{9\ \text{J}}{900\ \text{J}} = {\color{ForestGreen}\boxed{0{,}01 = 1\ \%}}
$$

En un choque plástico con el blanco en reposo, la fracción que queda es siempre $\frac{m}{m + M}$: acá, $\frac{0{,}02}{2} = 1$ %.

> [!TIP]
> **Respuesta:** a) $v' = 3$ m/s; b) $v = 300$ m/s; c) el 1 % (se pierde el 99 % en el choque).

### Si cambian los datos

- **Sin rozamiento,** con la misma bala: $\tfrac12\,k\,x^2 = 9$ J, y el resorte se comprimiría 10,6 cm.
- Te dan la velocidad de la bala y piden la compresión: es el ejercicio 1.
- Péndulo balístico (integrador, ej. 4): mismo choque, pero la segunda etapa es subir una altura $h$, con $\tfrac12\,(m + M)\,v'^2 = (m + M)\,g\,h$.

> [!CAUTION]
> **Ojo:** (1) igualar los 9 J con la energía de la bala da $v = 30$ m/s: diez veces menos que la respuesta. (2) En la ida hacia atrás, el rozamiento **suma** a lo que tenía que tener el conjunto: la energía inicial alcanzó para el resorte **y** para el rozamiento.

<!-- salto-pagina -->

## Ejercicio 3 — Ángulo máximo para que la esfera ruede sin resbalar

> Se deja caer una esfera maciza y homogénea ($I_{\text{cm}} = \tfrac25\,m\,r^2$), rodando sobre un plano inclinado. Sabiendo que el coeficiente de rozamiento estático entre la esfera y el plano es $\mu_s$:
>
> a) Determine una expresión que permita calcular el ángulo máximo que puede tener el plano para que la esfera no resbale sobre él.
> b) Calcule ese ángulo para $\mu_s = 0{,}2$.
> c) ¿Depende el resultado de la masa o del radio de la esfera?

![](figuras/ej3_esfera_plano.png)

El inciso a) es el integrador 21 (Vella A5). La resolución del integrador toma la aceleración del ejercicio 20; acá se deduce desde cero.

### Lo que hay que saber

**Rodar sin resbalar.** El punto de contacto P está instantáneamente quieto. Eso da el vínculo $a_{\text{cm}} = |\gamma_z|\,r$.

**El rozamiento es estático.** Vale **lo que haga falta** para que P no resbale, con un tope: $f \le \mu_s\,N$. No es $\mu_s\,N$: es una incógnita que sale de las ecuaciones de Newton.

**Dos ecuaciones para un rígido**, con torques respecto del centro de masa:

$$
\sum \vec F = m\,\vec a_{\text{cm}} \qquad\qquad \sum \tau_z^{(\text{cm})} = I_{\text{cm}}\,\gamma_z
$$

### Cómo pensarlo

1. **¿Qué quiere decir «no resbale»?** Que el rozamiento necesario no supere el disponible: $f_{\text{nec}} \le \mu_s\,N$.
2. **¿Cuánto rozamiento necesita?** No lo sé de antemano: sale de Newton. Se plantean traslación y rotación, con el vínculo, y se despeja $f$.
3. **¿Cuánto rozamiento hay disponible?** $\mu_s\,N$, con $N = m\,g\cos\theta$.
4. **¿Qué pasa al inclinar más el plano?** El necesario crece (con $\mathrm{sen}\,\theta$) y el disponible baja (con $\cos\theta$). Hay un ángulo en que se igualan: ese es el máximo. Por eso la respuesta es una igualdad convertida en tangente.

### Resolución

**Paso 1: fuerzas.** Ejes de la figura: $x$ a lo largo del plano hacia abajo, $y$ normal saliente. Supongo $\vec f$ hacia arriba del plano:

$$
\vec w = (m\,g\,\mathrm{sen}\,\theta;\ -m\,g\cos\theta) \qquad \vec N = (0;\,N) \qquad \vec f = (-f;\,0)
$$

En $y$ no hay aceleración: ${\color{RoyalBlue} N = m\,g\cos\theta}$.

**Paso 2: traslación en $x$.**

$$
m\,g\,\mathrm{sen}\,\theta - f = m\,a
$$

**Paso 3: rotación respecto del centro.** El peso actúa en el centro y la normal pasa por él: torque nulo. El rozamiento actúa en P, que desde el centro está en $(0;\,-r)$:

$$
\tau_z = x\,F_y - y\,F_x = 0 \cdot 0 - (-r)(-f) = -r\,f
$$

Rodar hacia $+x$ es girar en sentido horario: $\gamma_z = -a/r$.

$$
\tfrac25\,m\,r^2\left(-\frac{a}{r}\right) = -r\,f \implies {\color{RoyalBlue} f = \tfrac25\,m\,a}
$$

**Paso 4: rozamiento necesario.** Reemplazo en la traslación:

$$
m\,g\,\mathrm{sen}\,\theta - \tfrac25\,m\,a = m\,a \implies {\color{RoyalBlue} a = \tfrac57\,g\,\mathrm{sen}\,\theta}
\qquad
{\color{RoyalBlue} f = \tfrac25\,m \cdot \tfrac57\,g\,\mathrm{sen}\,\theta = \tfrac27\,m\,g\,\mathrm{sen}\,\theta}
$$

(es el resultado que el integrador 21 toma del 20). $f$ salió positivo: el sentido supuesto, hacia arriba del plano, es el correcto.

**Paso 5 (a): condición.** Necesario $\le$ disponible:

$$
\tfrac27\,m\,g\,\mathrm{sen}\,\theta \le \mu_s\,m\,g\cos\theta \implies \tan\theta \le \tfrac72\,\mu_s
\implies
{\color{ForestGreen}\boxed{\theta_{\max} = \arctan\!\left(\tfrac72\,\mu_s\right)}}
$$

**Paso 6 (b).** $\tan\theta_{\max} = 3{,}5 \cdot 0{,}2 = 0{,}7$:

$$
{\color{ForestGreen}\boxed{\theta_{\max} \approx 35{,}0°}}
$$

En ese ángulo límite, $a = \tfrac57 \cdot 10 \cdot \mathrm{sen}\,35{,}0° \approx 4{,}10$ m/s².

**Paso 7 (c).** La masa se simplificó en el paso 5 y el radio en el paso 3: ${\color{ForestGreen}\boxed{\text{no depende de ninguno}}}$. Solo importa la **forma** del cuerpo, a través del $\tfrac25$ del momento de inercia.

> [!TIP]
> **Respuesta:** a) $\theta_{\max} = \arctan\left(\tfrac72\,\mu_s\right)$; b) $\theta_{\max} \approx 35{,}0°$; c) no depende de la masa ni del radio.

### Si cambian los datos

Para cualquier cuerpo redondo con $I_{\text{cm}} = c\,m\,r^2$, los mismos pasos dan

$$
a = \frac{g\,\mathrm{sen}\,\theta}{1 + c} \qquad f = \frac{c}{1 + c}\,m\,g\,\mathrm{sen}\,\theta \qquad \tan\theta_{\max} = \frac{1 + c}{c}\,\mu_s
$$

- **Cilindro macizo** ($c = \tfrac12$): $\tan\theta_{\max} = 3\,\mu_s$. **Aro** ($c = 1$): $\tan\theta_{\max} = 2\,\mu_s$.
- Te dan el ángulo y piden el $\mu_s$ **mínimo**: la misma desigualdad, despejando $\mu_s \ge \frac{c}{1 + c}\tan\theta$ (primera práctica, ej. 4).
- Por encima de $\theta_{\max}$ la esfera **resbala**: el rozamiento pasa a ser cinético, $f = \mu_k\,N$, y ya no vale $a = |\gamma_z|\,r$.

> [!CAUTION]
> **Ojo:** (1) no arrancar con $f = \mu_s\,N$: esa igualdad vale **solo** en el ángulo límite, y se usa al final, no al principio. (2) El torque del rozamiento va con el radio donde está aplicado (el punto de contacto), y el peso no hace torque respecto del centro. (3) La respuesta de a) es una **expresión**: no hace falta ningún número.

<!-- salto-pagina -->

## Ejercicio 4 — Esfera, cilindro y aro por el mismo plano

> Desde la parte superior de un plano inclinado 30°, de 5 m de longitud, se dejan caer rodando sin resbalar una esfera maciza ($I_{\text{cm}} = \tfrac25\,m\,r^2$), un cilindro macizo ($I_{\text{cm}} = \tfrac12\,m\,r^2$) y un aro ($I_{\text{cm}} = m\,r^2$). El coeficiente de rozamiento estático con el plano es $\mu_s = 0{,}3$.
>
> a) Determinar la aceleración del centro de masa de cada uno.
> b) Determinar el tiempo que emplea cada uno en llegar a la base del plano.
> c) Verificar que los tres pueden rodar sin resbalar.
> d) ¿Cuál es la mayor inclinación con la que ruedan los tres?

![](figuras/ej4_mu_necesario.png)

Los incisos a) y b), con la esfera y el aro, son el integrador 20 (Vella Q5), el ejercicio del que el 21 toma su resultado. El cilindro y los incisos c) y d) aplican la condición del 21.

### Lo que hay que saber

El ejercicio 3 con $I_{\text{cm}} = c\,m\,r^2$ en general:

$$
a = \frac{g\,\mathrm{sen}\,\theta}{1 + c} \qquad f_{\text{nec}} = \frac{c}{1 + c}\,m\,g\,\mathrm{sen}\,\theta \qquad \text{rueda si } \mu_s \ge \frac{c}{1 + c}\tan\theta
$$

Partiendo del reposo con aceleración constante (cap. 2): $L = \tfrac12\,a\,t^2 \implies t = \sqrt{2L/a}$.

### Cómo pensarlo

1. **¿Influyen la masa o el radio en la carrera?** No: $a$ depende solo de $c$. Dos esferas de distinto tamaño llegan juntas.
2. **¿Por qué el aro es el más lento?** Tiene toda la masa lejos del eje ($c$ grande): de la energía que libera la bajada, una parte mayor se va en **girar** y queda menos para avanzar. La fracción que se va en rotación es $\frac{c}{1 + c}$: 29 % en la esfera, 33 % en el cilindro, 50 % en el aro.
3. **¿Cuál es el más exigente con el rozamiento?** El mismo aro: necesita más torque para hacerlo girar, y ese torque lo da el rozamiento. Si alguno resbala, es el aro.
4. **Entonces, ¿qué limita el ángulo para los tres?** El que primero resbala: el aro.

### Resolución

**Paso 1 (a).** $g\,\mathrm{sen}\,30° = 5\ \text{m/s}^2$:

$$
{\color{ForestGreen}\boxed{a_{\text{esfera}} = \frac{5}{1{,}4} \approx 3{,}57\ \tfrac{\text{m}}{\text{s}^2}}}
\qquad
{\color{ForestGreen}\boxed{a_{\text{cilindro}} = \frac{5}{1{,}5} \approx 3{,}33\ \tfrac{\text{m}}{\text{s}^2}}}
\qquad
{\color{ForestGreen}\boxed{a_{\text{aro}} = \frac{5}{2} = 2{,}5\ \tfrac{\text{m}}{\text{s}^2}}}
$$

**Paso 2 (b).** $t = \sqrt{2 \cdot 5\ \text{m}/a}$:

$$
{\color{ForestGreen}\boxed{t_{\text{esfera}} \approx 1{,}67\ \text{s}}}
\qquad
{\color{ForestGreen}\boxed{t_{\text{cilindro}} \approx 1{,}73\ \text{s}}}
\qquad
{\color{ForestGreen}\boxed{t_{\text{aro}} = 2{,}00\ \text{s}}}
$$

**Control por energía** (el rozamiento estático no trabaja). Bajan $h = 5\ \text{m} \cdot \mathrm{sen}\,30° = 2{,}5$ m; con $\omega = v/r$, $K = \tfrac12\,(1 + c)\,m\,v^2$:

$$
m\,g\,h = \tfrac12\,(1 + c)\,m\,v^2 \implies v = \sqrt{\frac{2\,g\,h}{1 + c}}
$$

$$
v_{\text{esfera}} = \sqrt{\tfrac{50}{1{,}4}} \approx 5{,}98\ \tfrac{\text{m}}{\text{s}} \approx 3{,}57 \cdot 1{,}67 \quad \checkmark
\qquad
v_{\text{aro}} = 5\ \tfrac{\text{m}}{\text{s}} = 2{,}5 \cdot 2 \quad \checkmark
$$

**Paso 3 (c).** $\mu_s$ necesario, $\frac{c}{1 + c}\tan 30°$ (gráfico):

| Cuerpo | $\frac{c}{1 + c}$ | $\mu_s$ necesario | ¿Alcanza 0,3? |
|---|---|---|---|
| esfera | 2/7 | 0,165 | sí |
| cilindro | 1/3 | 0,192 | sí |
| aro | 1/2 | 0,289 | sí, justo |

${\color{ForestGreen}\boxed{\text{Los tres ruedan sin resbalar}}}$. En fuerzas, para el aro y por kilogramo de masa: necesita $\tfrac12\,g\,\mathrm{sen}\,30° = 2{,}5$ N y dispone de $0{,}3\,g\cos 30° \approx 2{,}60$ N.

**Paso 4 (d).** Lo limita el aro: $\tan\theta = 2\,\mu_s = 0{,}6$:

$$
{\color{ForestGreen}\boxed{\theta_{\max} \approx 31{,}0°}}
$$

Hasta ese ángulo ruedan los tres. La esfera y el cilindro aguantarían más (46,4° y 42,0°).

> [!TIP]
> **Respuesta:** a) 3,57; 3,33 y 2,5 m/s²; b) 1,67; 1,73 y 2,00 s; c) sí, el aro con lo justo (necesita 0,289); d) $\theta_{\max} \approx 31{,}0°$.

### Si cambian los datos

- Con $\mu_s = 0{,}2$ el aro **resbala** a 30° (necesita 0,289) y solo rodaría hasta 21,8°; la esfera y el cilindro siguen rodando.
- **Cilindro hueco** de paredes finas: es un aro ($c = 1$).
- Te dan el **tiempo** y piden identificar el cuerpo: se despeja $a = 2L/t^2$ y de ahí $c = \frac{g\,\mathrm{sen}\,\theta}{a} - 1$.

> [!CAUTION]
> **Ojo:** (1) el resultado del integrador 20 vale **solo si rueda sin resbalar**: siempre se puede verificar con el $\mu_s$ necesario. (2) La carrera no la gana el más pesado ni el más chico, sino el de menor $c$. (3) En la energía va la de rotación: sin ella, los tres llegarían a $\sqrt{2\,g\,h} \approx 7{,}07$ m/s.

<!-- salto-pagina -->

## Ejercicio 5 — MAS a partir del período y la fuerza máxima

> Una partícula de 250 g unida a un resorte horizontal ideal, sobre una superficie sin rozamiento, realiza un movimiento armónico simple de período $T = \pi/10$ s ($\approx 0{,}314$ s). La fuerza máxima que le hace el resorte es de 5 N.
>
> a) Determinar la constante del resorte y la amplitud.
> b) Calcular la energía mecánica, la velocidad máxima y la aceleración máxima.
> c) Cuando la partícula está a un cuarto de la amplitud del equilibrio, ¿qué fracción de la energía es potencial y qué fracción es cinética? ¿Qué velocidad tiene?
> d) ¿En qué posición se igualan la energía cinética y la potencial?

![](figuras/ej5_energia.png)

Combina dos modelos de Vella: período y fuerza máxima (integrador, ej. 34) y fracciones de energía (ej. 38).

### Lo que hay que saber

Con $x$ desde el equilibrio, el resorte hace $F_x = -k\,x$ y la segunda ley da $\ddot x = -\omega^2\,x$, con

$$
\omega = \sqrt{\frac{k}{m}} = \frac{2\pi}{T} \qquad x(t) = A\cos(\omega\,t + \varphi_0)
$$

$\omega$ y $T$ dependen solo de $k$ y $m$; $A$ y $\varphi_0$, de cómo se lo largó. Sin rozamiento la energía es constante:

$$
E = \tfrac12\,m\,v^2 + \tfrac12\,k\,x^2 = \tfrac12\,k\,A^2 \qquad v_{\max} = A\,\omega \qquad a_{\max} = A\,\omega^2
$$

### Cómo pensarlo

1. **¿Qué me da el período?** Solo $\omega$. Para pasar a $k$ hace falta la masa: $k = m\,\omega^2$.
2. **¿Dónde es máxima la fuerza?** $F = -k\,x$ es máxima donde $|x|$ es máximo: en los extremos, $|x| = A$. Entonces $F_{\max} = k\,A$, y de ahí sale la amplitud.
3. **¿Cómo se reparte la energía?** $U$ depende de $x^2$: a un cuarto de la amplitud, $U$ es $\left(\tfrac14\right)^2 = \tfrac1{16}$ de la total, y el resto es cinética. No hace falta ningún número para las fracciones.
4. **¿Dónde $K = U$?** Donde $U = \tfrac12\,E$: $x^2 = \tfrac12\,A^2$. No es en $A/2$ (en $A/2$, $U$ es solo un cuarto).

### Resolución

**Paso 1 (a).**

$$
\omega = \frac{2\pi}{\pi/10\ \text{s}} = {\color{RoyalBlue} 20\ \text{rad/s}}
\qquad
{\color{ForestGreen}\boxed{k = m\,\omega^2 = 0{,}25\ \text{kg} \cdot 400\ \text{s}^{-2} = 100\ \text{N/m}}}
$$

$$
{\color{ForestGreen}\boxed{A = \frac{F_{\max}}{k} = \frac{5\ \text{N}}{100\ \text{N/m}} = 0{,}05\ \text{m} = 5\ \text{cm}}}
$$

**Paso 2 (b).**

$$
{\color{ForestGreen}\boxed{E = \tfrac12 \cdot 100 \cdot 0{,}05^2\ \text{J} = 0{,}125\ \text{J}}}
\qquad
{\color{ForestGreen}\boxed{v_{\max} = A\,\omega = 1\ \text{m/s}}}
\qquad
{\color{ForestGreen}\boxed{a_{\max} = A\,\omega^2 = 20\ \text{m/s}^2}}
$$

Control: $a_{\max} = F_{\max}/m = 5\ \text{N}/0{,}25\ \text{kg} = 20$ m/s² ✓ (la aceleración máxima es en el extremo, donde la fuerza es máxima).

**Paso 3 (c).** En $x = A/4$:

$$
\frac{U}{E} = \frac{\tfrac12\,k\,(A/4)^2}{\tfrac12\,k\,A^2} = {\color{ForestGreen}\boxed{\tfrac1{16} = 6{,}25\ \%}}
\qquad
\frac{K}{E} = {\color{ForestGreen}\boxed{\tfrac{15}{16} = 93{,}75\ \%}}
$$

En joules: $U \approx 0{,}0078$ J y $K \approx 0{,}1172$ J. La velocidad:

$$
v = \pm\,\omega\sqrt{A^2 - x^2} = \pm\,20\sqrt{0{,}05^2 - 0{,}0125^2}\ \tfrac{\text{m}}{\text{s}} \approx {\color{ForestGreen}\boxed{\pm\,0{,}968\ \text{m/s}}}
$$

Casi la máxima: cerca del equilibrio, casi toda la energía es cinética.

**Paso 4 (d).**

$$
\tfrac12\,k\,x^2 = \tfrac12 \cdot \tfrac12\,k\,A^2 \implies {\color{ForestGreen}\boxed{x = \pm\,\frac{A}{\sqrt2} \approx \pm\,3{,}54\ \text{cm}}}
$$

> [!TIP]
> **Respuesta:** a) $k = 100$ N/m, $A = 5$ cm; b) $E = 0{,}125$ J, $v_{\max} = 1$ m/s, $a_{\max} = 20$ m/s²; c) $U = \tfrac1{16}\,E$, $K = \tfrac{15}{16}\,E$, $v \approx \pm\,0{,}968$ m/s; d) $x = \pm\,A/\sqrt2 \approx \pm\,3{,}54$ cm.

### Si cambian los datos

- Te dan la **frecuencia** $f$ en vez del período: $\omega = 2\pi f$.
- Te dan $v_{\max}$ y $A$ en vez de la fuerza: $\omega = v_{\max}/A$ (integrador, ej. 36).
- En una posición genérica $x = A/n$: $U/E = 1/n^2$ y $K/E = 1 - 1/n^2$.

> [!CAUTION]
> **Ojo:** (1) la fuerza máxima es en el **extremo**, no en el equilibrio (ahí la fuerza es cero y la velocidad es máxima). (2) Con $T$ dado como decimal, conviene guardar $\omega$ con todos sus dígitos en la calculadora: $\omega^2$ amplifica el redondeo. (3) $K = U$ **no** es en $A/2$.

<!-- salto-pagina -->

## Ejercicio 6 — Resorte vertical: lo que dice el período solo

> Un cuerpo de masa $m = 1$ kg cuelga de un resorte ideal fijo al techo, de longitud natural 30 cm. Se sabe que, al oscilar, lo hace con período $T = \pi/5$ s ($\approx 0{,}628$ s).
>
> a) Calcular el estiramiento del resorte en el equilibrio. ¿Hace falta conocer la masa?
> b) Calcular la constante del resorte y su longitud en el equilibrio.
> c) Se sube el cuerpo hasta que el resorte tiene su longitud natural y en $t = 0$ se lo suelta. Escribir $y(t)$, con el eje $y$ hacia arriba y origen en el equilibrio.
> d) Calcular la velocidad máxima y la aceleración máxima.
> e) Calcular la fuerza máxima y la mínima que soporta el techo.

![](figuras/ej6_resorte_vertical.png)

El inciso a) es el modelo de Vella B3 (integrador, ej. 35); el resto sigue el de Vella P2 (ej. 39).

### Lo que hay que saber

**El peso solo corre el equilibrio.** En el equilibrio, $k\,x_e = m\,g$. Midiendo $y$ desde ahí, el peso y la parte $k\,x_e$ del resorte se cancelan, y queda el mismo MAS que en horizontal, con $\omega = \sqrt{k/m}$.

**Fuerza en el techo:** $k$ por el estiramiento **total** respecto de la longitud natural. Con $y$ hacia arriba, el estiramiento es $x_e - y$, y la fuerza va de $k\,(x_e - A)$ arriba a $k\,(x_e + A)$ abajo.

### Cómo pensarlo

1. **¿Qué une el período con el estiramiento?** Las dos ecuaciones tienen $\frac{k}{m}$: $\omega^2 = \frac{k}{m}$ y $x_e = \frac{m\,g}{k} = \frac{g}{k/m}$. Entonces $x_e = \frac{g}{\omega^2}$: **la masa no hace falta**.
2. **Si se lo suelta desde la longitud natural, ¿cuál es la amplitud?** Se suelta con velocidad nula, así que ese punto es un extremo. Está a $x_e$ del equilibrio: $A = x_e$.
3. **¿Qué pasa en el punto más alto?** El resorte tiene su longitud natural: no hace fuerza. Solo actúa el peso, y la aceleración ahí es $g$, hacia abajo.
4. **¿Y en el techo?** Arriba el resorte no tira (0 N); abajo está estirado el doble que en el equilibrio, y tira el doble del peso.

### Resolución

**Paso 1 (a).** $\omega = \frac{2\pi}{\pi/5\ \text{s}} = {\color{RoyalBlue} 10\ \text{rad/s}}$:

$$
x_e = \frac{m\,g}{k} = \frac{g}{\omega^2} = \frac{10\ \text{m/s}^2}{100\ \text{s}^{-2}} = {\color{ForestGreen}\boxed{0{,}1\ \text{m} = 10\ \text{cm}}}
$$

${\color{ForestGreen}\boxed{\text{No hace falta la masa}}}$: un cuerpo más pesado estira más el resorte, pero también oscila más lento, en la misma proporción.

**Paso 2 (b).**

$$
{\color{ForestGreen}\boxed{k = m\,\omega^2 = 1\ \text{kg} \cdot 100\ \text{s}^{-2} = 100\ \text{N/m}}}
\qquad
{\color{ForestGreen}\boxed{\ell_{\text{eq}} = 30\ \text{cm} + 10\ \text{cm} = 40\ \text{cm}}}
$$

Control: $k\,x_e = 100 \cdot 0{,}1 = 10$ N $= m\,g$ ✓.

**Paso 3 (c).** En $t = 0$: $y_0 = +x_e = +0{,}1$ m (arriba del equilibrio), $v_0 = 0$. Entonces $A = {\color{RoyalBlue} 0{,}1\ \text{m}}$ y $\cos\varphi_0 = y_0/A = 1 \implies \varphi_0 = 0$:

$$
{\color{ForestGreen}\boxed{y(t) = 0{,}1\ \text{m} \cdot \cos(10\,t)}}
$$

con $t$ en segundos. El cuerpo baja hasta 10 cm debajo del equilibrio: el resorte llega a medir 50 cm.

**Paso 4 (d).**

$$
{\color{ForestGreen}\boxed{v_{\max} = A\,\omega = 1\ \text{m/s}}}\ \text{(al pasar por el equilibrio)}
\qquad
{\color{ForestGreen}\boxed{a_{\max} = A\,\omega^2 = 10\ \text{m/s}^2}}\ \text{(en los extremos)}
$$

$a_{\max} = g$: en el punto más alto actúa solo el peso, como se anticipó.

**Paso 5 (e).** Arriba, estiramiento $x_e - A = 0$; abajo, $x_e + A = 0{,}2$ m:

$$
{\color{ForestGreen}\boxed{F_{\min} = 0}}
\qquad
{\color{ForestGreen}\boxed{F_{\max} = 100\ \tfrac{\text{N}}{\text{m}} \cdot 0{,}2\ \text{m} = 20\ \text{N}}}\ \text{(hacia abajo)}
$$

Control: el promedio, 10 N, es el peso.

> [!TIP]
> **Respuesta:** a) $x_e = 10$ cm, sin usar la masa; b) $k = 100$ N/m, $\ell_{\text{eq}} = 40$ cm; c) $y(t) = 0{,}1\cos(10\,t)$ m; d) $v_{\max} = 1$ m/s, $a_{\max} = 10$ m/s²; e) de 0 a 20 N.

### Si cambian los datos

- Vella B3 (integrador, ej. 35): $T = 0{,}5$ s da $x_e = \frac{g\,T^2}{4\pi^2} \approx 6{,}33$ cm.
- Se lo suelta desde **más arriba** que la longitud natural ($A > x_e$): arriba el resorte queda **comprimido** y empuja el techo hacia arriba.
- Se lo **baja** desde el equilibrio y se lo suelta: misma $\omega$, $\varphi_0 = \pi$ con $y$ hacia arriba (primera práctica, ej. 6).

> [!CAUTION]
> **Ojo:** (1) el período del resorte **no** depende de $g$: el peso solo corre el equilibrio. Lo que se calcula con $g$ es $x_e$. (2) La fuerza en el techo usa el estiramiento **total**, $x_e \pm A$. (3) El signo de $\varphi_0$ depende del eje elegido: con $y$ hacia abajo, el mismo movimiento tiene $\varphi_0 = \pi$.

<!-- salto-pagina -->

## Ejercicio 7 — Tronco que sostiene a un hombre

> Un hombre de 80 kg de masa está parado sobre un tronco de madera ($\delta = 0{,}8$ g/cm³) de forma cilíndrica y 1 m de largo, que flota en agua ($\delta = 1$ g/cm³).
>
> a) Determinar el diámetro mínimo que debería tener el tronco para que la persona no se moje los pies.
> b) Sin el hombre, ¿qué porcentaje del volumen del tronco queda sumergido?
> c) ¿Qué masa máxima puede sostener un tronco de la misma madera, de 1 m de largo y 0,5 m de diámetro?

![](figuras/ej7_tronco.png)

El inciso a) es el integrador 48 (Vella H1).

### Lo que hay que saber

**Densidad.** $\rho = m/V$; 1 g/cm³ = 1000 kg/m³.

**Principio de Arquímedes.** Un cuerpo sumergido, todo o en parte, recibe un empuje hacia arriba igual al **peso del líquido desalojado**:

$$
B = \rho_{\text{líq}}\,g\,V_{\text{sumergido}}
$$

Sale de que la presión crece con la profundidad, $p = p_0 + \rho\,g\,h$: la cara de abajo recibe más presión que la de arriba.

**Flotación.** En equilibrio, el empuje sostiene **todo** lo que está apoyado: $B = w_{\text{total}}$. Un cuerpo solo flota con la fracción $\frac{V_s}{V} = \frac{\rho_c}{\rho_{\text{líq}}}$ sumergida.

### Cómo pensarlo

1. **¿Qué quiere decir «no se moje los pies»?** Que el tronco no se hunda del todo. El caso límite, el del diámetro mínimo, es el tronco **justo al ras**: todo sumergido, con el empuje máximo $\rho_a\,g\,V$.
2. **¿Qué tiene que sostener el empuje?** Al hombre **y al tronco**. Es el error típico: olvidarse del peso del propio tronco.
3. **¿Cuánto «sobra» de cada metro cúbico de tronco?** Un metro cúbico de tronco recibe, sumergido, el empuje de 1000 kg de agua, y pesa 800 kg: le quedan 200 kg para cargar. La capacidad de carga es $(\rho_a - \rho_t)\,V$.
4. **Con el volumen, ¿cómo llego al diámetro?** Volumen del cilindro: $V = \frac{\pi\,d^2}{4}\,L$.

### Resolución

**Paso 1 (a): volumen.** Tronco justo al ras, en equilibrio:

$$
B = w_{\text{hombre}} + w_{\text{tronco}} \implies \rho_a\,g\,V = m\,g + \rho_t\,g\,V \implies V = \frac{m}{\rho_a - \rho_t} = \frac{80\ \text{kg}}{200\ \text{kg/m}^3} = {\color{RoyalBlue} 0{,}4\ \text{m}^3}
$$

El tronco tiene $800 \cdot 0{,}4 = {\color{RoyalBlue} 320\ \text{kg}}$: el agua sostiene $400$ kg en total.

**Paso 2 (a): diámetro.**

$$
d = \sqrt{\frac{4\,V}{\pi\,L}} = \sqrt{\frac{4 \cdot 0{,}4\ \text{m}^3}{\pi \cdot 1\ \text{m}}} \implies {\color{ForestGreen}\boxed{d \approx 0{,}714\ \text{m}}}
$$

Coincide con la resolución de Vella ($d \cong 0{,}71$ m).

**Paso 3 (b): sin el hombre.** Flota con $B = w_{\text{tronco}}$:

$$
\frac{V_s}{V} = \frac{\rho_t}{\rho_a} = \frac{0{,}8}{1} = {\color{ForestGreen}\boxed{80\ \%}}
$$

Solo le queda un 20 % de volumen fuera del agua como «reserva» para cargar: por eso hace falta un tronco tan grande.

**Paso 4 (c): capacidad de carga.** $V = \pi\,(0{,}25\ \text{m})^2 \cdot 1\ \text{m} \approx {\color{RoyalBlue} 0{,}196\ \text{m}^3}$:

$$
m_{\max} = (\rho_a - \rho_t)\,V = 200\ \tfrac{\text{kg}}{\text{m}^3} \cdot 0{,}196\ \text{m}^3 \approx {\color{ForestGreen}\boxed{39{,}3\ \text{kg}}}
$$

> [!TIP]
> **Respuesta:** a) $d \approx 0{,}714$ m; b) 80 %; c) unos 39,3 kg.

### Si cambian los datos

- Madera más liviana, $\delta = 0{,}5$ g/cm³: le sobran 500 kg por m³, $V = 0{,}16$ m³ y $d \approx 0{,}451$ m.
- Se pide la **altura** que sobresale en vez del diámetro: con un **cubo** o un bloque, la fracción de volumen es la fracción de altura (primera práctica, ej. 7); con un cilindro acostado, no.
- Muchos troncos iguales: es el ejercicio 8.

> [!CAUTION]
> **Ojo:** (1) igualar el empuje solo al peso del hombre da $d \approx 0{,}319$ m: es el error de la resolución de un alumno que aparece tachada junto a la de Vella. (2) En el empuje va la densidad del **agua**, no la de la madera. (3) Pasar las densidades a kg/m³ antes de operar.

<!-- salto-pagina -->

## Ejercicio 8 — Balsa de troncos

> Tres niños, de 40 kg de masa cada uno, fabrican una balsa uniendo troncos ($\delta = 0{,}8$ g/cm³) cilíndricos de 1,8 m de longitud y 30 cm de diámetro. El agua tiene densidad 1 g/cm³.
>
> a) Determinar la menor cantidad de troncos necesarios para mantener a flote la balsa con los niños sobre ella.
> b) Con esa cantidad, ¿qué porcentaje del volumen de la balsa queda sumergido?
> c) Con esa misma balsa, ¿cuántos niños de 40 kg pueden subir como máximo?

![](figuras/ej8_balsa.png)

El inciso a) es el integrador 49 (Vella Q3).

### Lo que hay que saber

Lo mismo que en el ejercicio 7: el empuje máximo es con todo sumergido, y tiene que sostener los troncos **y** la carga. Con $n$ troncos iguales de volumen $V$:

$$
n\,\rho_a\,g\,V \ge n\,\rho_t\,g\,V + w_{\text{carga}} \implies n \ge \frac{w_{\text{carga}}}{(\rho_a - \rho_t)\,g\,V}
$$

### Cómo pensarlo

1. **¿Cuánto carga un tronco?** Su capacidad de carga, $(\rho_a - \rho_t)\,g\,V$, como en el ejercicio 7. La cuenta se reduce a dividir el peso de los niños por lo que carga cada tronco.
2. **Si da 4,72, ¿son 4 o 5 troncos?** Con 4 no alcanza: la balsa se hunde. La cantidad **mínima** que alcanza se redondea **hacia arriba**.
3. **Y si me preguntan cuántos niños entran, ¿redondeo igual?** No: ahí se busca el **máximo** que no la hunde, y se redondea **hacia abajo**. Siempre se redondea hacia el lado seguro.
4. **¿Qué tan justa queda la balsa?** Se compara el peso total con el empuje máximo: el cociente es la fracción sumergida.

### Resolución

**Paso 1: cada tronco.**

$$
V = \pi\,(0{,}15\ \text{m})^2 \cdot 1{,}8\ \text{m} \approx {\color{RoyalBlue} 0{,}1272\ \text{m}^3}
\qquad
\text{carga} = 200\ \tfrac{\text{kg}}{\text{m}^3} \cdot 10\ \tfrac{\text{m}}{\text{s}^2} \cdot 0{,}1272\ \text{m}^3 \approx {\color{RoyalBlue} 254{,}5\ \text{N}}
$$

**Paso 2 (a).** Los niños pesan $3 \cdot 400\ \text{N} = 1200$ N:

$$
n \ge \frac{1200\ \text{N}}{254{,}5\ \text{N}} \approx 4{,}72 \implies {\color{ForestGreen}\boxed{n = 5\ \text{troncos}}}
$$

Con 4 troncos se sostienen solo $4 \cdot 254{,}5 \approx 1018$ N de carga, menos que 1200 N.

**Paso 3 (b).** Masa total: $5 \cdot 800 \cdot 0{,}1272 + 120 \approx 508{,}9 + 120 = {\color{RoyalBlue} 628{,}9\ \text{kg}}$. Flotando, el agua desalojada pesa lo mismo: $V_s = 0{,}6289$ m³, de un volumen total de $5 \cdot 0{,}1272 \approx 0{,}636$ m³:

$$
\frac{V_s}{V} = \frac{0{,}6289}{0{,}636} \approx {\color{ForestGreen}\boxed{98{,}9\ \%}}
$$

La balsa queda casi al ras: los niños no se mojan, pero por poco.

**Paso 4 (c).** Con 5 troncos, la carga máxima es $5 \cdot 254{,}5 \approx 1272$ N:

$$
\frac{1272\ \text{N}}{400\ \text{N}} \approx 3{,}18 \implies {\color{ForestGreen}\boxed{3\ \text{niños}}}
$$

Un cuarto niño la hundiría.

> [!TIP]
> **Respuesta:** a) 5 troncos; b) 98,9 % sumergido; c) 3 niños como máximo.

### Si cambian los datos

- Troncos de **otro largo o diámetro:** solo cambia $V$, y con él la carga de cada tronco.
- Balsa **sin carga**: flota con el 80 % sumergido, igual que un tronco solo; la fracción no depende de cuántos troncos haya.
- La balsa también tiene que cargar una **caja** sumergida bajo el agua: la caja recibe su propio empuje y solo carga su peso **aparente**, $w - B$.

> [!CAUTION]
> **Ojo:** (1) redondear 4,72 a 5 es correcto; redondearlo a 4 hunde la balsa. Para un **máximo** (inciso c) se redondea al revés. (2) Radio, no diámetro, en $\pi\,r^2$: con el diámetro el volumen da cuatro veces más. (3) El peso de los troncos no se olvida, aunque el enunciado hable solo de los niños.

<!-- salto-pagina -->

## Hoja de fórmulas

| Tema | Fórmula | Se usa en |
|---|---|---|
| Choque | $\sum m\,\vec v$ antes $=$ después; plástico: $m\,v = (m + M)\,v'$ | Ej. 1, 2 |
| Energía en el choque plástico | queda la fracción $\frac{m}{m + M}$ de $K$ (blanco en reposo) | Ej. 1, 2 |
| Energía con rozamiento | $W_{nc} = \Delta E$; $U_{\text{el}} = \tfrac12\,k\,x^2$; $W_f = -\mu_k\,N\,d$ | Ej. 1, 2 |
| Máxima compresión | contra una pared: $K = 0$; contra un bloque libre: misma velocidad | Ej. 1, 2 |
| Rotación | $\sum \tau_z = I\,\gamma_z$; $\tau_z = x\,F_y - y\,F_x$ | Ej. 3 |
| Rodadura sin resbalar | $a_{\text{cm}} = \lvert\gamma_z\rvert\,r$; $f$ estático, $f \le \mu_s\,N$ | Ej. 3, 4 |
| Cuerpo redondo en un plano | $I_{\text{cm}} = c\,m\,r^2$: $a = \frac{g\,\mathrm{sen}\,\theta}{1 + c}$; $f = \frac{c}{1 + c}\,m\,g\,\mathrm{sen}\,\theta$ | Ej. 3, 4 |
| Ángulo máximo sin resbalar | $\tan\theta_{\max} = \frac{1 + c}{c}\,\mu_s$ (esfera: $\tfrac72\,\mu_s$) | Ej. 3, 4 |
| Momentos de inercia | esfera $\tfrac25$; cilindro o disco $\tfrac12$; aro $1$ (por $m\,r^2$) | Ej. 3, 4 |
| Energía del rígido | $K = \tfrac12\,m\,v_{\text{cm}}^2 + \tfrac12\,I_{\text{cm}}\,\omega^2 = \tfrac12\,(1 + c)\,m\,v^2$ | Ej. 4 |
| Aceleración constante | $L = \tfrac12\,a\,t^2$; $v = a\,t$ | Ej. 4 |
| MAS | $\omega = \sqrt{k/m} = 2\pi/T$; $x = A\cos(\omega\,t + \varphi_0)$; $F_{\max} = k\,A$ | Ej. 5, 6 |
| Energía del MAS | $E = \tfrac12\,k\,A^2$; $v = \pm\,\omega\sqrt{A^2 - x^2}$; $v_{\max} = A\,\omega$; $a_{\max} = A\,\omega^2$ | Ej. 5, 6 |
| Resorte vertical | $x_e = m\,g/k = g/\omega^2$; techo: $k\,(x_e - y)$ | Ej. 6 |
| Hidrostática | $\rho = m/V$; $p = p_0 + \rho\,g\,h$ | Ej. 7 |
| Arquímedes | $B = \rho_{\text{líq}}\,g\,V_s$; flota solo: $V_s/V = \rho_c/\rho_{\text{líq}}$ | Ej. 7, 8 |
| Capacidad de carga | al ras: $m_{\text{carga}} = (\rho_{\text{líq}} - \rho_c)\,V$ | Ej. 7, 8 |

<!-- solo-md -->

---

**Fuentes:** `../integrador/Integrador_2do_Parcial.md` (ej. 4, 6, 20, 21, 34–39, 48 y 49: parciales de Vella Z1054); `../practica_examen/Practica_2do_Parcial.md` (formato y teoría de la primera práctica); `../../Programa- Bibliografia.pdf`; Sears, Zemansky, Young y Freedman, *Física universitaria*, vol. 1, 11.ª ed. (caps. 8, 10, 13 y 14). Información del examen: lo que contó la profesora y lo que le dijeron a un compañero de otro ayudante. Todos los resultados verificados con `assert` en `figuras_practica_2.py`.

<!-- /solo-md -->
