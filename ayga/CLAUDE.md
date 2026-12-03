# CLAUDE.md — Álgebra y Geometría Analítica

## Estado

intro + Unidad I.

Estructura: `tp7/` (TP7 ej. 1 b, pipeline a PDF), `interactivos/` (HTML de rotación 2D/3D),
`material_catedra/` (PDFs de la cátedra, locales), `1er_parcial/`, `2do_parcial/`.

**1er parcial** (Parte A, Unidades I–V):
- `1er_parcial/fuentes/` (local, no versionado): los 7 modelos del campus renombrados por fecha
  (`AAAA-MM-DD_turno_instancia.pdf`; el nombre original del campus está en el documento) y la foto
  del parcial rendido el 08/08/2026, que es **idéntico al Tema 2 del 13/05/2019** (P1).
- `1er_parcial/por_parcial/`: un PDF con todos resueltos, por parcial (P1–P7 cronológicos; Tema 1 completo,
  Tema 2 abreviado salvo el de P1), figuras 3D por ejercicio de geometría (`figuras.py`, vista elegida por
  `vista_auto` y cada figura verificada con assert), apéndices: herramientas, frecuencia, resultados.
  Cada ejercicio del Tema 1 lleva `<!-- temas: COD … -->`; `temas.py` (códigos en `TEMAS`) arma la tabla y el gráfico.
  Los enunciados se cotejan con la imagen de la página, no con `pdftotext` (corrió una `t` de traspuesta).
- `1er_parcial/por_tema/` (03/dic/2026): los 35 ejercicios en **6 temas** (rectas y distancias; planos;
  haz y proyección; determinantes, rango y sistemas; LI, bases y coordenadas; subespacios), cada uno con
  «Lo que hay que saber» desde cero → ejercicios cronológicos (el P1 primero, marcado como el rendido) con su
  Tema 2 del examen abreviado al final → apéndice A (fórmulas) y B (resultados con el tema de cada uno).
  El `.md` lo **genera** `armar_por_tema.py`: extrae los ejercicios y apéndices del por parcial y la teoría de
  `teoria.md` (no editar el `.md` a mano; corregir el origen y correr `make`). Ubicación de cada ejercicio en
  `TEMAS_DOC`; se detiene si alguno queda sin ubicar o no toca el tema donde está. Usa las figuras de `por_parcial/`.

**2do parcial** (Parte B, Unidades VI–IX: transformaciones lineales, autovalores, cónicas, cuádricas, complejos):
- `2do_parcial/fuentes/` (local, no versionado): los 7 modelos del campus renombrados por fecha y el rendido,
  `2026_parcial_rendido_1246.pdf` (sin fecha en el PDF). Nombres originales del campus en la tabla de la introducción.
- `2do_parcial/por_tema/`: un PDF **por tema** (no por parcial: los 5 ejercicios son siempre los mismos 5 temas),
  porque el usuario llegó sin saber los temas. Cada tema: «Lo que hay que saber» desde cero → todos los ejercicios
  del tema (el del rendido, R, primero; P1–P7 cronológicos; Tema 2 del P2 abreviado) → apéndice A (fórmulas) y
  B (resultados por parcial). Códigos de ejercicio `P3 · Ej. 2`. `figuras.py`: cónicas, cuádricas y regiones
  complejas, cada una con assert contra la ecuación del enunciado; superficies rasterizadas (si no, xelatex se queda
  sin memoria). Las respuestas del P7 coinciden con las que trae el PDF de la cátedra.

## Fuentes

En `material_catedra/` (local, no versionado): `programa.pdf` (syllabus), `kozak_nociones.pdf` (Kozak, *Nociones de geometría analítica y álgebra lineal*, 738 páginas — always use `pages:` parameter), `guia_ejercicios.pdf`, `unidad_7_teoria.pdf`, `tp7_resueltos_parte_{1,2,3}.pdf`; cátedra site: `https://aga.frba.utn.edu.ar/`
