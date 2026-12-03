# Correcciones del 2do parcial de Física I (rendido el 2/dic/2026): cuatro
# ejercicios reconstruidos de memoria (hidrostática, MAS, cuerpo rígido, choque
# con resorte).
# Reglas comunes en pipeline_pdf/comun.mk: make | make figuras | make clean

DOC        := Correcciones_2do_Parcial
FIG_SCRIPT := figuras_correcciones.py
FIG_NAMES  := ej1_cilindro ej2_mas ej3_polea_doble ej4_choque_resorte

# Fecha del documento para builds reproducibles: 2/dic/2026 00:00 -03.
SOURCE_DATE_EPOCH := 1796180400

include ../../../pipeline_pdf/comun.mk

# Las figuras también dependen del estilo común de 2do_parcial/.
$(FIGS): ../figuras_comun.py
