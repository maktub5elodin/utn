# Versión corta del PDF por tema: los cuatro temas de los ejercicios 2 a 5 (3, 4, 5 y 8) completos,
# y la teoría y el V o F del parcial rendido de los Temas 6 y 7, con un plan de estudio hasta el
# recuperatorio. Reglas comunes en pipeline_pdf/comun.mk: make | make clean
#
# No tiene contenido propio salvo intro.md: extraer.py arma el .md (en .build/, no versionado)
# con intro.md + esas secciones de ../Parciales_2do_Parcial.md, y usa las figuras de ../figuras/
# (generarlas antes con `make` en la carpeta de arriba).

SALIDA := Prioritarios_2do_Parcial
DOC    := .build/$(SALIDA)

# Fecha del documento para builds reproducibles: 06/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796526000

include ../../../../pipeline_pdf/comun.mk

$(DOC).md: intro.md extraer.py ../Parciales_2do_Parcial.md | $(INTER)
	python3 extraer.py
