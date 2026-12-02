# Segunda práctica a medida para el 2do parcial de Física I: ocho ejercicios,
# dos por tema, con la información nueva de la cátedra (integrador 20, 21, 48 y
# 49, y el choque contra un bloque apoyado en un resorte).
# Reglas comunes en pipeline_pdf/comun.mk: make | make figuras | make clean

DOC        := Practica_2do_Parcial_v2
FIG_SCRIPT := figuras_practica_2.py
FIG_NAMES  := ej1_choque_resorte ej2_bala_resorte ej3_esfera_plano ej4_mu_necesario \
              ej5_energia ej6_resorte_vertical ej7_tronco ej8_balsa

# Fecha del documento para builds reproducibles: 1/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796094000

include ../../../pipeline_pdf/comun.mk

# Las figuras también dependen del estilo común de 2do_parcial/.
$(FIGS): ../figuras_comun.py
