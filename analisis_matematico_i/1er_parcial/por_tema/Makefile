# PDF de estudio para el recuperatorio del 1er parcial de AM1: el parcial rendido,
# los modelos del campus y el parcial de 2023 agrupados por tema, cada tema con su
# teoría desde cero. Reglas comunes en pipeline_pdf/comun.mk: make | make figuras | make clean
#
# figuras.py: una figura por ejercicio, cada resultado del documento comprobado con assert.
# temas.py: lee las marcas <!-- temas: ... --> del .md, comprueba la tabla de frecuencias
# de la introducción y genera el gráfico del apéndice B.
# Los enunciados están en ../fuentes/ (locales, no se versionan).

DOC        := Parciales_1er_Parcial
FIG_SCRIPT := figuras.py
FIG_NAMES  := fig_asi_e1 fig_asi_e2 fig_asi_e5 fig_asi_r fig_asi_t1 fig_bol_e2 \
              fig_bol_e6 fig_bol_e7 fig_bol_r fig_bol_t1 fig_cont_e2 fig_cont_e4 \
              fig_cont_e6 fig_cont_e7 fig_cont_e8 fig_cont_r fig_est_e1 fig_est_e2 \
              fig_est_e4 fig_est_e5 fig_est_e6 fig_est_e7 fig_est_r fig_est_t1 \
              fig_lim_e1 fig_lim_e6 fig_lim_e7 fig_lim_t1 fig_opt_e1 fig_opt_e2 \
              fig_opt_e3 fig_opt_e4 fig_opt_e5 fig_opt_e6 fig_opt_e7 fig_opt_e8 \
              fig_opt_r fig_opt_t1 fig_rol_e1 fig_rol_e5 fig_tan_e1 fig_tan_e2 \
              fig_tan_e4 fig_tan_e5 fig_tan_e6 fig_tan_e7 fig_tan_e8 fig_tan_r \
              fig_tan_t1

# Fecha del documento para builds reproducibles: 30/nov/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796007600

include ../../../pipeline_pdf/comun.mk


# Frecuencia de temas: depende de las marcas del .md, no de figuras.py.
FREC := figuras/fig_frecuencia_temas.pdf figuras/fig_frecuencia_temas.png

$(FREC) &: temas.py $(DOC).md
	python3 temas.py

$(TEX): $(FREC)
figuras: $(FREC)
