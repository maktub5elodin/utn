# Recuperatorio del 1er parcial — qué se estudió y qué falta

Resumen de las sesiones del 4 y 5 de diciembre de 2026, antes del recuperatorio del **sábado 5/dic/2026**.
Compara lo trabajado con lo que trae la versión corta (`prioritarios/`, temas 4, 5, 7 y 8) y con lo que
queda solo en el documento completo (`Parciales_1er_Parcial.md`).

## 1. Qué hay en cada documento

| Tema | Prioritarios | Completo | Ejercicios |
|---|:---:|:---:|---|
| 1. Límites | — | ✓ | E1 · 1b, E6 · 1b, E7 · 1b, T1 · 1b |
| 2. Asíntotas | — | ✓ | R · 1b, E1 · 3, E2 · 2, E5 · 4, T1 · 3 |
| 3. Bolzano | — | ✓ | R · 1a, E2 · 1a, E6 · 1a, E7 · 1a, T1 · 1a |
| 4. Continuidad y derivabilidad en un punto | ✓ | ✓ | R · 4, E2 · 4, E4 · 4, E6 · 5, E7 · 5, E8 · 1a y 5 |
| 5. Recta tangente (incluye derivada implícita y logarítmica) | ✓ | ✓ | R · 3, E1 · 1a, E2 · 1b, E4 · 1a/1b/3, E5 · 1b y 5, E6 · 3, E7 · 3, E8 · 1b y 3, T1 · 4 |
| 6. Rolle y Lagrange | — | ✓ | E1 · 2, E5 · 1a |
| 7. Estudio de funciones | ✓ | ✓ | R · 5, E1 · 4, E2 · 5, E4 · 5, E5 · 3 y E8 · 4, E6 · 2, E7 · 2, T1 · 2 |
| 8. Optimización | ✓ | ✓ | R · 2, E1 · 5, E2 · 3, E3 · 2, E4 · 2, E5 · 2, E6 · 4, E7 · 4, E8 · 2, T1 · 5 |

Los dos documentos tienen además la hoja de fórmulas y los resultados por parcial. La «derivada implícita» no
tiene título propio: está dentro del Tema 5, porque en los parciales siempre se usa para sacar la pendiente
de una tangente.

**Ojo con el Ej. 1.** Los ejercicios con código «1a» o «1b» son **Verdadero o Falso** («Indicar si las
siguientes proposiciones son Verdaderas o Falsas, justificando la respuesta»), aunque el documento no copie
esa consigna. Cuando un bloque junta «Ej. 1b y Ej. 5», son dos ejercicios independientes del mismo parcial.

## 2. Qué se trabajó en estas sesiones

### Tema 8 — Optimización: cerrado

Todos los ejercicios del documento leídos con la resolución a la vista. Dudas aclaradas en E3 · 2, E5 · 2,
E8 · 2 y T1 · 5, y seis ejercicios nuevos resueltos sin mirar (abajo, en la sección 4).

### Tema 5 — Recta tangente: avanzado

Dudas aclaradas en E1 · 1a, E2 · 1b, E4 · 1b y 3, y E5 · 1b. R · 3 y E6 · 3 (tangentes desde un punto
exterior) no salieron sin ayuda: se practicaron con cuatro ejercicios nuevos del mismo tipo, que sí salieron.
E7 · 3 (tangentes a una circunferencia) resuelto sin ayuda y bien.

Sin trabajar en estas sesiones: **E8 · 1b y 3** (recta normal, tangente común) y **T1 · 4** (derivada
logarítmica contra implícita).

### Sin trabajar en estas sesiones

- **Tema 4 — Continuidad y derivabilidad** (prioritario).
- **Tema 7 — Estudio de funciones** (prioritario).
- Temas 1, 2, 3 y 6 (solo en el completo). Si sobra tiempo, el que más rinde es **Bolzano**: aparece en 5
  de los 9 modelos y la respuesta siempre tiene el mismo esquema.

## 3. Lo que hay que recordar

### Optimización: cómo armar la función

1. **¿Qué medidas cambian?** Una letra para cada una, sobre un dibujo.
2. **¿Qué se maximiza o minimiza?** La fórmula, con todas las letras que necesite.
3. **¿Qué dato fijo las vincula?** Perímetro, volumen, material, distancia: una ecuación.
4. **Despejar** una letra del paso 3 y **reemplazarla** en el paso 2: función de una variable.
5. **Dominio**, para que la figura exista. Si es cerrado, comparar también los extremos.

- **Una relación que sale del resultado no es un dato.** $w = \ell$ en la pileta, $h = 2x$ en la caja,
  $h = r$ en la ventana: salen de derivar, no se pueden suponer al principio. Solo es dato si lo dice el
  enunciado («se recorta un cuadrado igual en cada esquina»).
- **Maximizar $A^2$ o $d^2$** en lugar de $A$ o $d$ evita la raíz y da el mismo $x$, porque elevar al
  cuadrado respeta el orden de los positivos. Lo que se corrige con la raíz es el **valor** de $A^2$, nunca $x$.
- **Una constante que multiplica** (un precio $P$) no mueve el óptimo: se saca como factor común.
- **Un tiempo** se arma tramo por tramo: distancia / velocidad, y se suman.
- **Elevar al cuadrado para sacar una raíz** puede agregar soluciones: descartarlas por el dominio.
- **Responder lo que pide el enunciado**: las dimensiones (30 m × 10 m), no el valor de la variable ($x = 15$).
- **Pitágoras**: la hipotenusa es el lado enfrentado al ángulo recto. Al despejar un cateto aparece una resta.
- Recta que corta los ejes en $a$ y $b$ (forma segmentaria): $\frac{x}{a} + \frac{y}{b} = 1$.
- Perímetro del círculo $2\pi r$; área $\pi r^2$.

### Recta tangente

- **Tangente en $a$:** $y = f(a) + f'(a)\,(x - a)$, con la pendiente $f'(a)$, no $f'(x)$.
- **Tangentes que pasan por $P = (p;\,q)$:** reemplazar $x = p$, $y = q$ en la tangente en $a$, resolver
  para $a$, y armar una recta por cada solución. Puede haber dos, una o ninguna. Si $P$ está en la curva,
  la tangente en $P$ es una de ellas (raíz doble), pero puede haber otras.
- **Tangente en $x_0$ a una recta dada:** dos condiciones, **misma altura** ($f(x_0)$ = la recta en $x_0$)
  y **misma pendiente** ($f'(x_0)$ = la pendiente de la recta). La pendiente no es un punto.
- **Intersección de la curva con su tangente:** igualar y factorizar sabiendo que el punto de tangencia es
  raíz doble.
- **Paralela al eje $x$** quiere decir horizontal: $f'(x_0) = 0$.
- **Control final:** toda tangente pedida tiene que pasar por el punto dado. Reemplazarlo lleva diez segundos.
- **Signos:** $-(x - 1) = -x + 1$; no comerse el paréntesis.

### Derivada implícita, en notación de Leibniz

- $y$ es una función de $x$ que no se puede despejar. **Cada vez que se deriva algo con $y$, se multiplica
  por $\frac{dy}{dx}$**: $\frac{d(y^3)}{dx} = \frac{d(y^3)}{dy}\cdot\frac{dy}{dx} = 3y^2\,\frac{dy}{dx}$.
  Con $x^3$ ese factor es $\frac{dx}{dx} = 1$ y no se ve.
- Es la misma cadena de $\left(\mathrm{sen}^3 x\right)' = 3\,\mathrm{sen}^2 x \cdot \cos x$, con $y$ en lugar
  de $\mathrm{sen}\,x$.
- Productos con $y$: regla del producto, y la cadena solo en el factor con $y$:
  $\frac{d}{dx}\left(x\,y^3\right) = y^3 + 3x\,y^2\,\frac{dy}{dx}$.
- Exponencial: $\frac{d}{dx}\,e^{xy} = e^{xy}\left(y + x\,\frac{dy}{dx}\right)$ (cadena y producto a la vez).
- Con diferenciales: cada letra lleva el suyo, $d(x^3 y) = 3x^2 y\,dx + x^3\,dy$; se agrupa por $dx$ y $dy$
  y se despeja $\frac{dy}{dx}$. Control (AM2): $\frac{dy}{dx} = -\frac{F_x}{F_y}$.
- Se puede reemplazar el punto antes de despejar: ahorra cuentas.

### Derivada logarítmica

$x$ en la base y en el exponente, $g = u^v$: no es potencia ni exponencial. Se toma $\ln g = v \ln u$, se
derivan los dos miembros y se despeja $g' = g\left[v'\ln u + v\,\frac{u'}{u}\right]$.

## 4. Ejercicios nuevos resueltos

| # | Enunciado | Resultado |
|---|---|---|
| O1 | Cercar un rectángulo junto a un río con 60 m de alambre, dividido en dos corrales | 30 m × 10 m, 300 m² |
| O2 | Caja sin tapa con una lámina cuadrada de 30 cm, recortando cuadrados en las esquinas | recorte de 5 cm, 2000 cm³ |
| O3 | Caja con tapa, base cuadrada, 250 cm³; base y tapa cuestan el doble que los laterales | base 5 cm × 5 cm, altura 10 cm |
| O4 | Bote a 3 km de la costa, $B$ a 6 km de $A$; rema a 3 km/h y camina a 5 km/h | desembarcar a 9/4 km de $A$; 2 h |
| O5 | Punto de $y = \sqrt{x}$ más cercano a $(4;\,0)$ | $\left(\frac{7}{2};\,\frac{\sqrt{14}}{2}\right)$, $d = \frac{\sqrt{15}}{2}$ |
| O6 | Ventana: rectángulo con semicírculo, marco de 8 m, área máxima | $r = h = \frac{8}{4+\pi} \approx 1{,}12$ m; ancho $\approx 2{,}24$ m |
| T1 | Tangentes a $x^2$ que pasan por $(1;\,-3)$ | $y = -2x - 1$, $y = 6x - 9$ |
| T2 | Tangentes a $\frac{1}{x}$ que pasan por $(2;\,0)$ | una sola: $y = -x + 2$ |
| T3 | Tangentes a $x^3 - 3x$ que pasan por $(2;\,2)$, que está en la curva | $y = 9x - 16$ (en $a = 2$), $y = 2$ (en $a = -1$) |

## 5. Errores propios para revisar antes de entregar

- Suponer como dato una relación que es el resultado.
- Olvidar derivar un término (el $-\frac{1}{5}$ del bote).
- Confundir la pendiente con un punto, o evaluar $f'$ sin reemplazar $x$.
- Comerse un paréntesis con un signo menos adelante.
- Terminar en el valor de la variable sin dar las dimensiones o la recta pedida.
- Escribir las unidades (cm, cm², cm³).

<!-- solo-md -->
---

**Fuentes:** `Parciales_1er_Parcial.md` y `prioritarios/` (esta carpeta); modelos de la cátedra en
`1er_parcial/fuentes/` (`modelo_ejemplo_1.pdf` … `modelo_ejemplo_8.pdf`,
`2023-08-07_k1021_parcial_tema{1,2}.pdf`). Los ejercicios O1–O6 y T1–T3 son nuevos, de práctica.
<!-- /solo-md -->
