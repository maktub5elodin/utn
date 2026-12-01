# Versión corta del PDF por tema: solo los cuatro temas que caen en todos los
# modelos (4, 5, 7 y 8), con un plan de estudio hasta el recuperatorio.
# Reglas comunes en pipeline_pdf/comun.mk: make | make clean
#
# No tiene contenido propio salvo intro.md: extraer.py arma el .md (en .build/,
# no versionado) con intro.md + esas secciones de ../Parciales_1er_Parcial.md, y
# usa las figuras de ../figuras/ (generarlas antes con `make` en la carpeta de arriba).

SALIDA := Prioritarios_1er_Parcial
DOC    := .build/$(SALIDA)

# Fecha del documento para builds reproducibles: 01/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796094000

include ../../../../pipeline_pdf/comun.mk

$(DOC).md: intro.md extraer.py ../Parciales_1er_Parcial.md | $(INTER)
	python3 extraer.py
