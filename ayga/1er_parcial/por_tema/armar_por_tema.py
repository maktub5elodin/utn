r"""Arma Parciales_1er_Parcial_por_tema.md: el 1er parcial de AyGA agrupado por tema.

No copia resoluciones a mano: extrae cada ejercicio de ../por_parcial/Parciales_1er_Parcial.md
(Tema 1 del examen completo + su Tema 2 abreviado) y lo ubica en uno de los seis temas de
TEMAS_DOC. La teoría de cada tema y la introducción están en teoria.md. Las correcciones se
hacen en el documento por parcial (o en teoria.md) y se regeneran con `make`.

Controles (se detiene si falla alguno):
- todo ejercicio del documento por parcial está en exactamente un tema;
- cada ejercicio tiene, en su marca <!-- temas: ... -->, algún código del tema donde se lo ubica;
- todo código de marca pertenece a algún tema (o es VF, el formato);
- cada tema de teoria.md existe y se usa.

Uso: python3 armar_por_tema.py   (o `make` desde esta carpeta)
"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI.parent / "por_parcial" / "Parciales_1er_Parcial.md"
TEORIA = AQUI / "teoria.md"
SALIDA = AQUI / "Parciales_1er_Parcial_por_tema.md"

# Tema del documento: (clave del bloque en teoria.md, título, dónde cae en el examen,
# códigos de las marcas que le corresponden, ejercicios (parcial, número) en orden cronológico).
TEMAS_DOC = [
    ("REC", "Rectas en el espacio: posición relativa y distancias", "Ej. 1 o 2",
     {"REC", "DIST"}, [("P1", 1), ("P2", 2), ("P3", 2), ("P4", 2), ("P6", 1), ("P7", 1)]),
    ("PLANO", "Planos con condiciones", "Ej. 1 o 2",
     {"PLANO"}, [("P3", 1), ("P4", 1), ("P5", 2)]),
    ("HAZ", "Haz de planos y proyección ortogonal", "Ej. 1 o 2",
     {"HAZ", "PROY"}, [("P1", 2), ("P2", 1), ("P5", 1), ("P6", 2), ("P7", 2)]),
    ("DET", "Determinantes, rango y sistemas", "Ej. 3 (y el 4 del P6)",
     {"DET", "RANGO", "SIST"},
     [("P1", 3), ("P2", 3), ("P3", 3), ("P4", 3), ("P5", 3), ("P6", 3), ("P6", 4), ("P7", 3)]),
    ("LI", "Espacios vectoriales: independencia lineal, bases y coordenadas", "Ej. 4",
     {"LI", "COORD"}, [("P1", 4), ("P2", 4), ("P3", 4), ("P4", 4), ("P5", 4), ("P7", 4)]),
    ("SUBESP", "Subespacios: intersección, suma y complemento ortogonal", "Ej. 5",
     {"SUBESP", "INTSUM", "ORTC"},
     [("P1", 5), ("P2", 5), ("P3", 5), ("P4", 5), ("P5", 5), ("P6", 5), ("P7", 5)]),
]
SOLO_FORMATO = {"VF"}       # marca de formato (verdadero o falso), no es un tema
RENDIDO = "P1"              # el 1er parcial del 08/08/2026 repitió este examen (foto: su Tema 2)

# Antes de cada ejercicio, solo en el PDF: si queda menos de un cuarto de página,
# empieza en la siguiente (evita el título y el enunciado solos al pie).
NO_HUERFANO = """<!-- solo-pdf
```{=latex}
\\par\\penalty-100\\begingroup\\dimen0=\\pagegoal\\advance\\dimen0 by -\\pagetotal
\\ifdim\\dimen0<14\\baselineskip\\newpage\\fi\\endgroup
```
-->"""


def leer_origen():
    """Devuelve (parciales, ejercicios, tema2, apendice_a, filas_b).

    parciales: {P: descripción}; ejercicios: {(P, n): (título, marcas, cuerpo)};
    tema2: {(P, n): cuerpo}; apendice_a: texto; filas_b: [(P, n, t1, t2)].
    """
    lineas = ORIGEN.read_text(encoding="utf-8").split("\n")
    parciales, ejercicios, tema2 = {}, {}, {}
    apendice_a, filas_b = None, []
    parcial = None
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        if m := re.match(r"^## (P\d) — (.*)$", linea):
            parcial = m.group(1)
            parciales[parcial] = m.group(2)
        elif m := re.match(r"^### Ejercicio (\d) — (.*)$", linea):
            j, cuerpo = bloque(lineas, i + 1)
            marcas = [c for l in cuerpo if (mm := re.match(r"^<!-- temas: (.+?) -->$", l))
                      for c in mm.group(1).split()]
            cuerpo = [l for l in cuerpo if not l.startswith("<!-- temas:")]
            ejercicios[(parcial, int(m.group(1)))] = (m.group(2), marcas, limpiar(cuerpo))
            i = j
            continue
        elif m := re.match(r"^#### Ej\. (\d)$", linea):
            j, cuerpo = bloque(lineas, i + 1)
            tema2[(parcial, int(m.group(1)))] = limpiar(cuerpo)
            i = j
            continue
        elif linea.startswith("## Apéndice A"):
            j, cuerpo = bloque(lineas, i + 1, corte=r"^## ")
            apendice_a = limpiar(cuerpo)
            i = j
            continue
        elif m := re.match(r"^\| (P\d) \| (\d) \| (.*) \| (.*) \|$", linea):
            filas_b.append((m.group(1), int(m.group(2)), m.group(3), m.group(4)))
        i += 1
    return parciales, ejercicios, tema2, apendice_a, filas_b


def bloque(lineas, i, corte=r"^#{2,4} "):
    """Líneas desde i hasta el próximo título (o salto de página). Devuelve (fin, líneas)."""
    j = i
    while j < len(lineas) and not re.match(corte, lineas[j]) \
            and lineas[j].strip() != "<!-- salto-pagina -->":
        j += 1
    return j, lineas[i:j]


def limpiar(cuerpo):
    texto = "\n".join(cuerpo).strip("\n")
    # Figuras: rutas relativas a la carpeta de origen.
    return texto.replace("](figuras/", "](../por_parcial/figuras/")


def leer_teoria():
    partes = re.split(r"^<!-- bloque: (\w+) -->$", TEORIA.read_text(encoding="utf-8"), flags=re.M)
    return {partes[k]: partes[k + 1].strip("\n") for k in range(1, len(partes), 2)}


def cod(p, n):
    return f"{p} · Ej. {n}"


def main():
    parciales, ejercicios, tema2, apendice_a, filas_b = leer_origen()
    teoria = leer_teoria()

    # --- Controles ---
    assert len(parciales) == 7, f"parciales: {sorted(parciales)}"
    assert len(ejercicios) == 35, f"ejercicios en el origen: {len(ejercicios)}"
    assert apendice_a and len(filas_b) == 35, "no se encontraron los apéndices del origen"
    tema_de = {}
    for t, (clave, _, _, codigos, lista) in enumerate(TEMAS_DOC, 1):
        assert clave in teoria, f"falta el bloque {clave} en teoria.md"
        for pe in lista:
            assert pe in ejercicios, f"{cod(*pe)} no existe en el origen"
            assert pe not in tema_de, f"{cod(*pe)} está en dos temas"
            assert set(ejercicios[pe][1]) & codigos, \
                f"{cod(*pe)} (marcas {ejercicios[pe][1]}) no toca el tema {clave}"
            tema_de[pe] = t
    faltan = set(ejercicios) - set(tema_de)
    assert not faltan, f"ejercicios sin ubicar: {sorted(faltan)}"
    todos_codigos = set().union(*(c for _, _, _, c, _ in TEMAS_DOC)) | SOLO_FORMATO
    for pe, (_, marcas, _) in ejercicios.items():
        assert marcas and set(marcas) <= todos_codigos, f"{cod(*pe)}: marcas {marcas}"
    assert set(teoria) == {"INTRO"} | {c for c, *_ in TEMAS_DOC}, f"bloques: {sorted(teoria)}"
    assert set(tema2) <= set(ejercicios)

    # Ejercicios que tocan cada tema (ubicados ahí o en otro).
    def tocan(codigos):
        return [pe for pe in sorted(ejercicios, key=lambda x: (x[0], x[1]))
                if set(ejercicios[pe][1]) & codigos]

    # --- Tabla de temas para la introducción ---
    tabla = ["| Tema | En el examen | Ejercicios | Sale en |",
             "|---|---|--------|--|"]
    for t, (_, titulo, donde, codigos, lista) in enumerate(TEMAS_DOC, 1):
        n_parc = len({p for p, _ in tocan(codigos)})
        ejs = ", ".join(f"{p}·{n}" for p, n in lista)
        tabla.append(f"| {t}. {titulo} | {donde} | {ejs} | {n_parc} de 7 parciales |")
    intro = teoria["INTRO"].replace("{{TABLA_TEMAS}}", "\n".join(tabla))
    assert "{{" not in intro

    out = []
    w = out.append
    w("# 1er parcial de Álgebra y Geometría Analítica — por tema, con la teoría")
    w("")
    w("<!-- Generado por armar_por_tema.py a partir de ../por_parcial/Parciales_1er_Parcial.md "
      "y teoria.md. No editar a mano: corregir el origen y correr make. -->")
    w("")
    w(intro)

    for t, (clave, titulo, donde, codigos, lista) in enumerate(TEMAS_DOC, 1):
        w("")
        w("<!-- salto-pagina -->")
        w("")
        w(f"## Tema {t} — {titulo}")
        w("")
        w(f"*En el examen:* {donde}. *Ejercicios:* {len(lista)}, de "
          f"{len({p for p, _ in lista})} parciales.")
        otros = [pe for pe in tocan(codigos) if tema_de[pe] != t]
        if otros:
            w("")
            w("*También en otros temas:* " + "; ".join(
                f"{cod(*pe)} — {ejercicios[pe][0]} (Tema {tema_de[pe]})" for pe in otros) + ".")
        w("")
        w("### Lo que hay que saber")
        w("")
        w(teoria[clave])
        for p, n in lista:
            titulo_ej, _, cuerpo = ejercicios[(p, n)]
            w("")
            w(NO_HUERFANO)
            w("")
            w(f"### {cod(p, n)} — {titulo_ej}")
            w("")
            w(f"*{p}:* {parciales[p]}.")
            if p == RENDIDO:
                w("")
                w("> [!NOTE]")
                w("> **Tomado en el parcial del 08/08/2026** (el P1 se repitió entero). La foto del "
                  "rendido es del Tema 2 del examen, al final de este ejercicio.")
            w("")
            w(cuerpo)
            if (p, n) in tema2:
                w("")
                if p == RENDIDO:
                    w("#### Tema 2 del examen — el de la foto del parcial rendido el 08/08/2026")
                else:
                    w("#### Tema 2 del examen")
                w("")
                w(tema2[(p, n)])

    # --- Apéndices ---
    w("")
    w("<!-- salto-pagina -->")
    w("")
    w("## Apéndice A — Hoja de fórmulas")
    w("")
    w(apendice_a)
    w("")
    w("<!-- salto-pagina -->")
    w("")
    w("## Apéndice B — Resultados")
    w("")
    w("Por parcial, en el orden de los ejercicios del examen; la columna «T.» es el tema de este "
      "documento. «—» indica que ese parcial no tiene Tema 2 en el campus. El parcial rendido el "
      "08/08/2026 repitió el P1; la foto que se tiene es del Tema 2 del examen.")
    w("")
    w("| Parcial | Ej. | T. | Tema 1 del examen | Tema 2 del examen |")
    w("|--------|:---:|:---:|--------------------------------------|--------------------------------------|")
    for p, n, t1, t2 in filas_b:
        assert (p, n) in tema_de, f"fila de resultados sin ejercicio: {cod(p, n)}"
        w(f"| {p} | {n} | {tema_de[(p, n)]} | {t1} | {t2} |")
    w("")
    w("<!-- solo-md -->")
    w("")
    w("---")
    w("")
    w("*Fuentes:* las resoluciones son las de `ayga/1er_parcial/por_parcial/` (enunciados de los siete "
      "PDFs del campus en `ayga/1er_parcial/fuentes/`, cotejados con la imagen de cada página; resultados "
      "y figuras comprobados con sympy y numpy). Temas y vocabulario de la teoría según el programa "
      "de la materia (`ayga/material_catedra/programa.pdf`, Unidades I–V, Parte A).")
    w("")
    w("<!-- /solo-md -->")
    w("")

    SALIDA.write_text("\n".join(out), encoding="utf-8")
    print(f"{SALIDA.name}: {len(tema_de)} ejercicios en {len(TEMAS_DOC)} temas")


if __name__ == "__main__":
    main()
