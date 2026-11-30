# PDF de estudio del 2do parcial de AyGA: los parciales del campus agrupados por
# tema, cada tema con su teoría. Reglas comunes en pipeline_pdf/comun.mk.
#
# figuras.py: cónicas, cuádricas y regiones del plano complejo (cada figura
# verificada con assert contra la ecuación del documento).
# Los enunciados están en ../fuentes/ (locales, no se versionan).

DOC        := Parciales_2do_Parcial
FIG_SCRIPT := figuras.py
FIG_NAMES  := fig_conicas_elementos fig_r_e3 fig_cuadricas_galeria fig_r_e4 \
              fig_p1_e4 fig_p3_e4 fig_p4_e4 fig_p5_e4 fig_p7_e4 \
              fig_r_e5 fig_p1_e5 fig_p3_e5 fig_p4_e5 fig_p5_e5 fig_p6_e5 fig_p7_e5

# Fecha del documento para builds reproducibles: 29/nov/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1795921200

include ../../../pipeline_pdf/comun.mk

# Filtro propio (marcadores del outline con fórmulas en Unicode).
$(TEX): marcadores.lua
