# CLAUDE.md — Análisis Matemático I (A1191)

## Estado

4 unidades documentadas + `1er_parcial/` (correcciones del parcial rendido el 17/oct/2026, PDF con `pipeline_pdf/`)
+ `2do_parcial/`.

**Recuperatorio del 1er parcial: sábado 5/dic/2026** (el usuario; el cronograma decía 14/dic).
`1er_parcial/por_tema/`: `Parciales_1er_Parcial.md` → `make` → PDF, formato de `feedback_flujo_examenes_utn` y
`ayga/2do_parcial/por_tema/`. Códigos R (rendido 17/oct), E1–E8 (modelos), T1/T2 (2023; T2 abreviado). 8 temas en
orden de cronograma: 1 Límites, 2 Asíntotas, 3 Bolzano, 4 Continuidad/derivabilidad en un punto, 5 Recta tangente,
6 Rolle/Lagrange, 7 Estudio de funciones, 8 Optimización; marcas `<!-- temas: LIM|ASI|BOL|CONT|TAN|ROL|EST|OPT -->`
por ejercicio; `temas.py` las lee, comprueba la tabla de la introducción y arma el gráfico del apéndice B. Completo
(30/nov–1/dic): 8 temas, 57 ejercicios, 49 figuras con assert, apéndices A (fórmulas), B (frecuencia), C (resultados).
Única discrepancia con la cátedra: E6 · Ej. 2, la clave dice π/2 donde va π/12.
`por_tema/prioritarios/`: versión corta (temas 4, 5, 7 y 8 + fórmulas + resultados) con plan de estudio día por día;
sin contenido propio salvo `intro.md`: `extraer.py` arma el .md en `.build/` desde el completo (L'Hôpital se movió al
Tema 4 para que la versión corta no dependa del 6). Compilar primero el completo (figuras). `pdftotext` pierde raíces (E1 · Ej. 3 es $2x^2/\sqrt{x^2-1}$):
leer los enunciados en imagen.

**2do parcial** (Taylor, integrales, ecuaciones diferenciales, integral definida, series):
- `2do_parcial/fuentes/` (local, no versionado): 10 fotos del apunte de la clase de repaso con el modelo
  de examen, renombradas `ejN_tema[_hojaM].jpeg`, el resumen de alumno del 2do parcial y
  `practica_2do_parcial_2026.pdf` (práctica de la cátedra, F. Cavallaro, 1 hoja, 5 ejercicios) y
  `modelo_impreso_20261128.jpeg` (foto de otro parcial modelo impreso, sin encabezado, 5 ejercicios) y
  `repaso_2do_parcial_20261107.pdf` (hoja de la clase de repaso del 7/nov, F. Cavallaro, 5 ejercicios).
  Estos tres últimos todavía no tienen resolución.
- `2do_parcial/modelo/`: `Modelo_2do_Parcial.md` → `make` → PDF de estudio. Los 7 ejercicios en orden de
  cronograma (no el de las hojas), cada uno en dos páginas: lo que hay que saber → resolución → respuesta →
  figura → «si cambian los datos» → «Ojo» (errores del apunte incluidos). Hoja de fórmulas al final.
  `figuras.py` comprueba cada resultado con assert. El segundo miembro del Ej. 4 ($\tfrac{3}{2}x^2$) se
  reconstruyó de la derivada que figura en el apunte.
- `2do_parcial/examen/`: `Resolucion_2do_Parcial.md` → `make` → PDF con la resolución del parcial rendido el
  29/nov/2026 (consignas en `fuentes/examen_consignas_20261129.jpg`). Mismo formato que `modelo/`, sin «lo que hay
  que saber» ni hoja de fórmulas. En el Ej. 2 la recta tangente vino escrita «$y = -2 + 1$»: se tomó $y = -2x + 1$.

## Fuentes

Todo local, no versionado; nombres en minúscula con guion bajo.
- `material_catedra/`: `cronograma_2026.pdf` (schedule), `apunte_funciones_cavallaro.pdf` (Ing. F. Cavallaro),
  `definiciones_y_teoremas.pdf`, `formulas.pdf`, `series_numericas_cafferata.pdf` (S. Cafferata Ferri, edUTecNe, §8.2).
- `1er_parcial/fuentes/`: `modelo_ejemplo_1.pdf` … `modelo_ejemplo_8.pdf` (los «1ºparcial - Ejemplo N» del campus,
  con respuestas; el 6, el 7 y el 8 no traen el número en el encabezado), `2023-08-07_k1021_parcial_tema{1,2}.pdf`
  (T2 = T1 con otros datos) y `resumen_1er_parcial_martin_y_herrera.pdf` (resumen de alumno). El rendido del 17/oct
  = Ejemplo 3 salvo el Ej. 2. Resueltos: solo el Ejemplo 3 / rendido (`resoluciones/`, `Correcciones_1er_Parcial.md`).
- `2do_parcial/fuentes/` (además de lo listado arriba): `modelo_ejemplo_1.pdf` … `modelo_ejemplo_7.pdf` (campus) y
  `2016-11-08_o1021_…`, `2017-11-16_k1024_…`, `2017-11-18_k1026_parcial_resolucion_van_os.pdf` (escaneos con la
  resolución manuscrita de B. van Os). Ninguno resuelto.

## Convenciones específicas — correcciones del 1er parcial (`1er_parcial/`)

Documento `Correcciones_1er_Parcial.md` → `make` → `build/Correcciones_1er_Parcial.pdf`; figuras en `figuras_correcciones.py`. Corrige los errores del parcial del 17/oct/2026: los ejercicios 1, 3, 4 y 5 son los del modelo `1° parcial - Ejemplo 3.pdf` (en disco, `fuentes/modelo_ejemplo_3.pdf`); el ejercicio 2 fue distinto (distancia mínima de $P(0;6)$ a $x^2 - y^2 = 16$); en el 4, la rama $x > 0$ vino como $\operatorname{sen} x / x$ (equivalente a la $-\cos(x + \pi/2)/x$ del modelo).

- **Brevedad:** solo lo que el usuario pide, sin secciones extra (tabla resumen, errores comunes, mapa conceptual, verificaciones no pedidas) y sin diagramas ASCII. Por ejercicio: enunciado → desarrollo → error → respuesta → figura.
- **Colores:** recuadro rojo `> [!CAUTION]` con "**Mi error:** …" (uno por error del parcial; no repetir dentro del recuadro una fórmula que ya está arriba: se colorea la de arriba con `{\color{BrickRed} …}`); recuadro verde `> [!TIP]` con "**Respuesta:** …"; resultados intermedios destacados (raíces, derivadas, valores de parámetros, primera aparición de una expresión clave) con `{\color{RoyalBlue} …}`; valores obtenidos en recuadro verde `{\color{ForestGreen}\boxed{…}}` (ej. $y = 3$, $x = 5$, cada recta tangente).
- **Desarrollo:** pasos intermedios visibles (expandir cuadrados, `aligned` para cadenas de igualdades); valores exactos con raíz para coordenadas, decimales aproximados para distancias.
- **Figuras:** una por ejercicio, al final o junto al planteo, **sin nota al pie** (`![](figuras/…png)` sin texto alternativo); sin elementos que no se mencionan en el texto (ej. asíntotas); etiquetas sin pisar curvas ni líneas; los puntos que el usuario probó "por fuerza bruta" en el parcial van en violeta con su distancia en decimales.
- **PDF:** sin índice (`table-of-contents: false` en `pdf.yaml`) y sin fuentes (bloque `<!-- solo-md -->`); cada ejercicio en dos hojas, el N en las páginas 2N−1 y 2N (`<!-- salto-pagina -->` antes de cada ejercicio y, si hace falta, dentro); la notación de Leibniz de las reglas de la cadena (y la $\frac{d}{dy}$ del Ej. 2) va solo en el `.md`, el PDF muestra la versión con prima (`<!-- solo-pdf … -->`).
- **Eficiencia:** una sesión por ejercicio; confirmar el enunciado exacto antes de resolver; revisar figuras con el menor número de renders posible.
