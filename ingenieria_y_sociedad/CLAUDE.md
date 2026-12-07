# CLAUDE.md — Ingeniería y Sociedad

## Estado

Arocena (1 doc) + 7 textos con preguntas MC (`texto0`–`texto6`, §1–§80).

- `parciales/` (7/dic/2026): `Parciales_IyS.md` → `make` → PDF con las 50 preguntas del 1er parcial (completar,
  cada una con el texto del que sale, T0–T6 o «Clase») y las 15 del 2do (Arocena, MC). Respuestas contrastadas con
  los textos: todas coinciden; la 40 del 1er parcial lleva una nota (el texto dice sector moderno-industrial y
  antiguo-agrícola, no «urbano y rural»). Las 21 y 31 (Obelisco, «Conexiones») son de clase, sin contrastar.
- `resumen_textos/` (7/dic/2026): `Resumen_Textos_IyS.md` → `make` → PDF corto (11 págs.) con qué es cada texto y sus
  ideas clave, en orden temático 1, 3, 0, 2, 4, 5, 6 y Arocena. Arocena se resumió leyendo el libro completo: la nota
  `01_arocena_cambio_tecnologico.md` tiene datos que no coinciden con el libro (Modelo T, fechas de Menlo Park y del
  segundo ciclo, la lista de obstáculos es de Sábato y Mackenzie) y analogías contables; no se corrigió.

## Fuentes

- `1er_parcial/fuentes/`: `respuestas_1er_parcial_20261207.md` (preguntas y respuestas del 1er parcial),
  `banco_preguntas_alumnos.ods` y `banco_preguntas_alumnos_mezclado.ods` (banco de preguntas de los alumnos; base de
  `guia_estudio_1er_parcial.md`). `2do_parcial/fuentes/respuestas_2do_parcial_20261207.md` (2do parcial, Arocena).
- `bibliografia_obligatoria/`: Textos 0–6 numerados y Arocena (`Arocena vertical …pdf` trae al final la guía de
  50 preguntas de análisis de la cátedra para Mecánica; `AROCENA.pdf` es un escaneo sin texto).
- Los 7 textos del 1er parcial, cada uno con `textoN_preguntas_mc.md`: Ramallo y Giacomino «El valor social de la
  Ingeniería» (T0, §57–§63), Bitocchi «Ciencia. Noción, origen, paradigmas y encuadre social» (T1, §1–§27),
  «Estado - Nación» (T2, §28–§36), Ramallo y Repetto «Ciencia y Tecnología en interacción» (T3, §37–§47), Gottardo
  et al. «Globalización» (T4, §48–§56), Izaguirre y Vasen «Políticas de CTI» (T5, §64–§71), Ramallo, Cardaci e
  Izaguirre «La sostenibilidad como marco para la acción del ingeniero» (T6, §72–§80).

## Convenciones específicas — preguntas MC

- **5 opciones** por pregunta (a, b, c, d, e) — nunca 4.
- Una sola correcta, marcada con `**negritas**`, símbolo `✓` y referencia de línea del PDF numerado: *(líneas X–Y)*.
- **Numeración de secciones continua** entre textos: no reiniciar desde §1 en cada texto nuevo; continuar desde §(N+1) donde terminó el texto anterior.
- Una pregunta por sección (recuadro numerado ☐N del texto); el stem testa el concepto central, no detalles periféricos.
- Los distractores deben ser plausibles (requieren pensar) pero sin ambigüedad excesiva; no es necesario que provengan literalmente del texto, basta coherencia conceptual.
