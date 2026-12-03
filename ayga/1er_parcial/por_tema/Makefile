# PDF de estudio del 1er parcial de AyGA: los parciales del campus agrupados por
# tema, cada tema con su teoría. Reglas comunes en pipeline_pdf/comun.mk.
#
# El .md se genera con armar_por_tema.py a partir de ../por_parcial/ (resoluciones,
# marcas de temas y apéndices) y de teoria.md (introducción y teoría de cada tema):
# las correcciones se hacen allá y se regeneran con make.

DOC    := Parciales_1er_Parcial_por_tema
ORIGEN := ../por_parcial/Parciales_1er_Parcial.md

# Fecha del documento para builds reproducibles: 03/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796266800

include ../../../pipeline_pdf/comun.mk

$(DOC).md: armar_por_tema.py teoria.md $(ORIGEN)
	python3 armar_por_tema.py

# Las figuras son las del documento por parcial (en PDF vectorial).
.PHONY: figuras-origen
figuras-origen:
	@$(MAKE) --no-print-directory -C ../por_parcial figuras

$(TEX): $(wildcard ../por_parcial/figuras/*.pdf) | figuras-origen
