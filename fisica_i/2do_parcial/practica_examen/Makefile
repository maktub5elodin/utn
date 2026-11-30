# Práctica a medida para el 2do parcial de Física I: ocho ejercicios nuevos, dos
# por tema del examen anunciado (choque con resorte, rígido, MAS, hidrostática).
# Reglas comunes en pipeline_pdf/comun.mk: make | make figuras | make clean

DOC        := Practica_2do_Parcial
FIG_SCRIPT := figuras_practica.py
FIG_NAMES  := ej1_choque_resorte ej2_rampa_resorte ej3_polea_bloque ej4_cilindro_plano \
              ej5_x_t ej6_resorte_vertical ej7_cubo_flota ej8_dinamometro

# Fecha del documento para builds reproducibles: 29/nov/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1795921200

include ../../../pipeline_pdf/comun.mk

# Las figuras también dependen del estilo común de 2do_parcial/.
$(FIGS): ../figuras_comun.py
