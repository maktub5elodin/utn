# PDF de estudio para el recuperatorio del 2do parcial de AM1: el parcial rendido, el modelo
# de la clase de repaso, los modelos del campus, las hojas de la cátedra y tres parciales
# viejos agrupados por tema, cada tema con su teoría desde cero.
# Reglas comunes en pipeline_pdf/comun.mk: make | make figuras | make clean
#
# figuras.py: comprueba con assert cada resultado del documento y dibuja una figura por ejercicio.
# temas.py: lee las marcas <!-- temas: ... --> del .md, comprueba la tabla de la introducción
# y genera el gráfico del apéndice B.
# Los enunciados están en ../fuentes/ (locales, no se versionan).

DOC        := Parciales_2do_Parcial
FIG_SCRIPT := figuras.py
FIG_NAMES  := $(sort $(patsubst figuras/%.png,%,$(filter-out figuras/fig_frecuencia_temas.png,\
              $(shell grep -o 'figuras/fig_[a-z0-9_]*\.png' $(DOC).md))))

# Fecha del documento para builds reproducibles: 06/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796526000

include ../../../pipeline_pdf/comun.mk


# Frecuencia de temas: depende de las marcas del .md, no de figuras.py.
FREC := figuras/fig_frecuencia_temas.pdf figuras/fig_frecuencia_temas.png

$(FREC) &: temas.py $(DOC).md
	python3 temas.py

$(TEX): $(FREC)
figuras: $(FREC)
