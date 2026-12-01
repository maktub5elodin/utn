# pipeline_pdf/ — pipeline compartido de PDF

Toda la lógica de armado de PDF vive en un solo lugar y la usan todos los documentos; no se copia a cada materia. Las mejoras se hacen acá, y después se recompilan los PDFs de todos los documentos que la usan para verificar que no cambiaron (o que cambiaron solo como se buscaba).

| Archivo | Qué hace |
|---|---|
| `base.yaml` | Configuración común de pandoc: plantilla, fuentes, tablas, índice, caracteres Unicode, lista de filtros |
| `comun.mk` | Reglas de `make`: figuras (opcional), `.md` → `.build/<doc>.tex` → `build/<doc>.pdf`, pasadas de xelatex, verificaciones (referencias, caracteres sin glifo); `make docx` → `build/<doc>.docx`. Un `Makefile` que agrega dependencias al `.tex` usa `$(TEX)` |
| `docx.yaml` | Configuración de pandoc para la salida Word (`make docx`): mismo `.md` y mismos filtros de contenido, sin la estética de LaTeX (fórmulas como ecuaciones nativas de Word, figuras en PNG). El `.docx` no se versiona |
| `filtros/*.lua` | `tablas-cebra` (filas alternadas), `png-a-pdf` (PNG en el `.md`, PDF vectorial en el documento; con figuras de un documento vecino, `../<carpeta>/figuras/X.png`, usa su PDF si existe y si no deja el PNG), `referencias-fig` (`@fig:x`), `solo-md` (bloques `<!-- solo-md -->` … `<!-- /solo-md -->` y diagramas ASCII no llegan al PDF; a la inversa, `<!-- solo-pdf` … `-->` entra al PDF y no se ve en el `.md`), `salto-pagina` (`<!-- salto-pagina -->` → salto de página en el PDF, invisible en el `.md`), `seleccion-catalogo` (tabla con fila marcada ► → solo esa fila, vertical), `destacados` (alertas de GitHub: `> [!CAUTION]` → recuadro rojo de error, `> [!TIP]` → recuadro verde de respuesta correcta, `> [!NOTE]` → texto azul en recuadro negro, para notas aparte; en GitHub ya se ven en color, en Word quedan como cita común), `portada-docx` (solo Word: subtítulo y fecha del `pdf.yaml`). Opcional, fuera de `base.yaml`: `marcadores` (fórmulas de los títulos en Unicode en el outline del PDF, ℝ⁴ en vez de `\mathbb{R}^4`; se activa en el `pdf.yaml` del documento con `filters: [<ruta relativa>/pipeline_pdf/filtros/marcadores.lua]`). `solo-md`, `salto-pagina`, `seleccion-catalogo` y `referencias-fig` actúan igual en PDF y en Word; `png-a-pdf` y `tablas-cebra` son solo de PDF |

Cada documento tiene solo dos archivos propios: un `Makefile` corto (define `DOC`, `SOURCE_DATE_EPOCH` y, si hay figuras, `FIG_SCRIPT`/`FIG_NAMES`, y termina con `include ../../pipeline_pdf/comun.mk`) y un `pdf.yaml` con título, subtítulo y fecha. Para un documento nuevo, copiar esos dos de `ingenieria_mecanica_i/tp_grupal_mecanica_rotacional_2/` y ajustarlos.

## Qué se versiona

Excepción a la regla general del `.gitignore` (PDFs e imágenes excluidos) para trabajos con pipeline de compilación (ej. `ayga/tp7/`, `ingenieria_mecanica_i/tp_grupal_mecanica_rotacional_2/`: `.md` → figuras Python → pandoc/xelatex → PDF, con `make`). Reglas generales en `.gitignore`, válidas para cualquier ejercicio nuevo con la misma estructura (no hace falta editarlo cada vez).

| Se versiona | Por qué |
|---|---|
| Fuentes: `.md`, scripts `.py`, `Makefile`, `pdf.yaml` (y `pipeline_pdf/` completo) | Son el trabajo en sí: texto liviano con diffs legibles |
| `build/*.pdf` (documento final) | Es el producto: se lee en GitHub sin compilar |
| `figuras/*.png` | Vista previa: el `.md` apunta a los PNG para que se vean en GitHub |

| No se versiona | Por qué |
|---|---|
| `figuras/*.pdf` | Intermedios vectoriales: ya están dentro del PDF final y `make` los regenera |
| `build/*.docx` | Versión editable, se regenera con `make docx` |
| `.build/` (`.tex`, `.aux`, `.log`, `.toc`) | Intermedios de cada compilación, en carpeta oculta junto a `build/`: así `build/` guarda solo entregables. El `.log` y el `.tex` se inspeccionan ahí cuando algo falla; `make` los necesita para no recompilar de más |
| `__pycache__/`, `#*.dxf` (autoguardado de LibreCAD) | Archivos temporales de herramientas |

**Requisito: builds reproducibles.** El `Makefile` fija `SOURCE_DATE_EPOCH` (y `FORCE_SOURCE_DATE=1`) para que xelatex, incluido el que usa matplotlib para las figuras, no embeba la fecha de compilación: así el PDF y los PNG salen idénticos byte a byte si el contenido no cambió, y `make` no genera cambios falsos en git. Todo Makefile nuevo que produzca archivos versionados debe hacer lo mismo. Fuera de `build/` y `figuras/`, PDFs y PNGs siguen ignorados (bibliografía, guías, fotos); no usar `git add -f` para saltear eso.

## Logos compartidos — `logos/`

Logos que puede usar cualquier documento o perfil. Cada logo es un `<logo>.tex` (TikZ vectorial, para el PDF) más un `<logo>_png.tex` que lo pasa a PNG para Word. Una regla de `comun.mk` genera `logos/.build/<logo>.png` (1200 ppp) **una sola vez**, la primera vez que un documento lo pide, y lo reutilizan todos; se regenera solo si cambia el `.tex`. No se versiona, y el `make clean` de un documento no lo borra.

| Archivo | Qué es |
|---|---|
| `logo_utn.tex` | Símbolo UTN («la Araña») con la geometría del manual de identidad oficial: `\logoutn{<alto>}` |

Para usarlo desde un perfil: en el PDF, leer `logos/<logo>.tex` (como `lab-fisica.lua`); en Word, poner `$(PIPELINE)/logos/.build/<logo>.png` en las dependencias (ej. `LOGO_PNG` en `lab_fisica/lab.mk`).

## Perfil `lab_fisica/` — informes de laboratorio de Física

Para los informes de la U.D.B. Física (Física I, y Física II si sigue el mismo reglamento). En vez de `comun.mk` directo, el `Makefile` del informe incluye `lab_fisica/lab.mk`, que reutiliza `comun.mk` con otra configuración. Para un TP nuevo, copiar `lab_fisica/plantilla/` y ajustar la ruta del `include`, `SOURCE_DATE_EPOCH` y el `pdf.yaml`.

| Archivo | Qué hace |
|---|---|
| `lab.mk` | Arma el nombre de salida desde `pdf.yaml` (`A1193-TP5-G5`; individual: `A1193-TP3-Apellido`; `archivo:` lo pisa) y usa el logo UTN compartido de `logos/` (en PNG para Word) |
| `pdf.yaml` / `docx.yaml` | Configuración de pandoc del perfil (reemplazan a `base.yaml` / `docx.yaml`): sin índice, Liberation Sans 10 pt, fórmulas en TeX Gyre Termes Math |
| `lab-fisica.lua` | Carátula de la U.D.B. (PDF, TikZ con las medidas del formulario oficial `carátula .docx`), página de título con tabla de integrantes y docentes, anexo de fotos firmadas; tablas con encabezado azul, `*Tabla N: …*` → pie gris, `> …` → recuadro de resultado; `## 1. Introducción` → sección (el `# Título` del `.md` se descarta) |
| `preambulo.tex` | Estética del PDF, la de los informes TP5/TP6: colores `#2E75B6` / `#1F3864`, encabezado con filete, pie con número de página |
| `docx_lab.py` | Word: carátula con la misma estructura de tablas que el formulario, en su propia sección; encabezado, pie y estilos del PDF. Las franjas largas de la carátula achican la letra, como en el PDF |

Los datos van en `metadata.laboratorio` del `pdf.yaml`: `curso`, `turno`, `dias`, `grupo` (se omite si el TP es individual), `tp`, `titulo`, `fecha`, `profesor`, `jtp`, `atp` (lista), `integrantes` (lista de `{apellido, nombre}`, **solo los presentes ese día**) y, opcionalmente, `anexo` (fotos de las hojas firmadas: la primera comparte página con el título del anexo, las demás van una por página). El `.docx` (`make docx`) es la versión editable para el grupo; el PDF es la principal. Para que también se vea bien al subirlo a Google Docs, el `.docx` evita lo que Google Docs no importa: el formato de las tablas (encabezado azul, bordes) va escrito celda por celda y no como estilo de tabla, y el logo va en línea, no anclado.

`plantilla/` es genérica (TP0, datos de ejemplo): sus compilaciones de prueba no se versionan (`pipeline_pdf/**/build/` en `.gitignore`); los informes reales viven en `fisica_i/laboratorio/<concurrencia>/` y ahí sí se versiona su `build/*.pdf`.

## Perfil `tp_mecanica/` — TP Final de Ingeniería Mecánica I

Para los informes del TP Final (cursos S1091/S1092): formato del manual de la cátedra (Times New Roman 12, justificado, interlineado 1,15, A4), carátula oficial, notas al pie reales, láminas apaisadas y controles que cortan el build. Un solo `.md` genera dos entregas (versiones `e2` y `e3`), cada una en PDF (principal) y en Word (editable, compatible con Google Docs). Lo usa `ingenieria_mecanica_i/proyecto/08_entregas_2_3/`.

| Archivo | Qué hace |
|---|---|
| `tp.mk` | `make` (las dos versiones, PDF y Word, y el resumen de controles), `make e2` / `make e3` (PDF), `make docx` (los dos Word). Nombre de salida desde `tp.versiones.<v>.archivo`. Genera el JSON de valores (`VALORES_SCRIPT`), la carátula, los PNG de las láminas para Word (`LAMINAS_DIR`, `LAMINAS`) y copias recortadas de figuras con margen blanco (`RECORTES`) |
| `pdf.yaml` / `docx.yaml` | Configuración de pandoc del perfil (reemplazan a `base.yaml` / `docx.yaml`); Times New Roman, fórmulas en TeX Gyre Termes Math |
| `tp-mecanica.lua` | Bloques `::: solo-e3` / `::: solo-e2`; valores `[13,2]{.v k=res.x.y}` comprobados contra el JSON (redondeo según los decimales escritos); tablas `: Epígrafe {#tbl:x}` y citas `@tbl:x`; controles de contenido (secciones obligatorias y por versión, láminas, largo de introducción/abstract/conclusión, vocabulario controlado fuera de `::: alternativas`, notas ↔ Bibliografía ∪ Links de interés, orden alfabético, imágenes, figuras citadas); página de título e índice; láminas (`![…](lamina.pdf){.lamina}`) a página completa apaisada; Bibliografía y Links con sangría francesa |
| `preambulo.tex` | Estética del PDF: interlineado 1,15 de Word (`\linespread{1.0945}`), párrafos en bloque, títulos en negrita sin color, pie «texto + número», notas de 10 pt, viñetas «•» |
| `docx_tp.py` | Completa la carátula oficial `.docx` de la cátedra con python-docx (marcadores rojos, profesor, ATP, alumnos, A4; en las versiones con `resumen: true`, el abstract en el campo «Resumen»); esa carátula, pasada a PDF con LibreOffice, es la página 1 del PDF. Arma el Word: estilos y formato directo por párrafo y por celda, carátula como primera sección, pie, secciones apaisadas, índice como campo TOC con los números de página ya cargados (paginado con LibreOffice) |
| `controles_tp.py` | Controles de los archivos terminados: A4, fuentes embebidas, pie en todas las páginas, renglones justificados (PDF); fuente, interlineado, justificado, notas, carátula, pie, índice (Word); `resumen` |

Los datos van en `metadata.tp` del `pdf.yaml`: `titulo`, `grupo`, `curso`, `pie`, `profesor`, `atp`, `alumnos` (`{nombre, legajo}`), `caratula` (el `.docx` oficial, local), `versiones` (`archivo`, `entrega`, `revision`, `resumen`) y `controles` (límites y vocabulario). Requiere LibreOffice, python-docx y la fuente Times New Roman instalada (en `~/.local/share/fonts`). El `.docx` no se versiona; el PDF de cada versión, sí (`build/*.pdf`).
