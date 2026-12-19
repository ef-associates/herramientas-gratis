---
name: editor-ef
description: Super herramienta editorial en una sola skill. Usar para idear, planificar y escribir libros (ficción y no ficción), humanizar el texto sin rastros de IA, editar en 3 pasadas (estructura, estilo, corrección), revisar continuidad y personajes, diseñar portadas e imágenes de concepto, y compilar o exportar a EPUB, DOCX, PDF, MOBI y AZW3, con ahorro estricto de tokens.
---

# editor-ef: sistema editorial unificado

Esta skill une en una sola herramienta todas las skills de la lista: Claude-Book (multiagente de novela), claude-book-skill (no ficción y compilación), book-editor y humanizer (edición por capas y limpieza de IA), copy-editing (pulir sin rehacer), egm-review (revisión crítica con revisores aislados), canvas-design (portadas y carteles) y las reglas de ahorro de tokens.

El archivo es el director: decide qué módulo usar y le dice a la IA qué archivo de `modulos/` leer. Cada skill original está copiada completa dentro de `modulos/`; su archivo principal se llama `GUIA.md` (antes SKILL.md) para que todo quede como una sola skill. Licencias en `licencias/`. No cargar un módulo que la tarea no pida.

Todas las rutas de este archivo son relativas a la carpeta de la skill.

============================================================
REGLA 0: AHORRO DE TOKENS (manda sobre todo lo demás)
============================================================

1. En cada turno cargar solo: `manuscrito/00-biblia.md`, `edicion/conceptos/mapa-conceptos.md` y el capítulo activo. De `modulos/` abrir solo el archivo que indica la tabla de abajo, y de ese archivo solo la sección necesaria.
2. Buscar antes de abrir (grep por título, término o sección); no leer carpetas ni archivos enteros si basta un tramo. No releer lo que ya está en el contexto.
3. Filtrar salidas largas (tail, head, grep, wc). Pasar tablas compactas, no volcados.
4. Lo mecánico (borradores toscos, listas de sinónimos, formateo, conteos) se resuelve con los scripts de `scripts/` o con un modelo rápido o gratuito si lo hay. Estructura, ritmo y pulido final los hace el modelo principal.
5. Respuestas y reportes cortos, sin introducciones ni cierres de relleno.
6. Nunca sobrescribir el borrador original sin dejar copia y registro en `edicion/`.

============================================================
ESTRUCTURA DEL PROYECTO DE LIBRO
============================================================

```
libro/
├── README.md
├── manuscrito/
│   ├── 00-biblia.md            promesa, lector ideal, tono, glosario, personajes, mundo
│   └── capitulos/              01-intro.md, 02-....md (un archivo por capítulo)
├── estado/                     (ficción) estado por capítulo: personajes, saberes, situación, inventario
├── edicion/
│   ├── pasada-1-estructura/
│   ├── pasada-2-estilo/
│   ├── pasada-3-correccion/
│   └── conceptos/mapa-conceptos.md
├── produccion/
│   ├── sinopsis.md
│   ├── metadatos-tienda.md
│   ├── landing-page.md
│   └── maquetacion/            portada, lomo, contraportada, prompts de imagen
└── scripts/                    comandos de exportación usados
```

Si no existe, crearla al empezar (plantilla detallada en `modulos/01-arquitectura/claude-book-skill/references/project-template.md`). En chat sin carpetas, aplicar los mismos pasos por bloques.

============================================================
MAPA: QUÉ PEDIDO USA QUÉ MÓDULO Y QUÉ ARCHIVO LEER
============================================================

| Pedido | Módulo | Archivo a leer (solo ese) |
|---|---|---|
| Idea de libro desde cero, premisa, títulos | 1 | `modulos/01-arquitectura/claude-book/story-ideator/GUIA.md` |
| Analizar un libro o manuscrito existente | 1 | `modulos/01-arquitectura/claude-book/book-analyzer/GUIA.md` |
| Unir o actualizar la biblia | 1 | `modulos/01-arquitectura/claude-book/bible-merger/GUIA.md` |
| Libro de no ficción (método, ensayo, memoria, negocio) | 1 | `modulos/01-arquitectura/claude-book-skill/GUIA.md` |
| Cargar material previo del autor (notas, audios, textos) | 1 | `modulos/01-arquitectura/claude-book-skill/references/ingestion.md` |
| Copiar la voz del autor | 1 y 2 | `modulos/01-arquitectura/claude-book-skill/references/style-analysis.md` |
| Planificar un capítulo | 1 | `modulos/01-arquitectura/claude-book/agents/chapter-planner.md` |
| Escribir un capítulo | 1 | `modulos/01-arquitectura/claude-book/agents/chapter-writer.md` + `.../claude-book-skill/references/writing-rules.md` (+ `references/lang/es.md` si es en español) |
| Humanizar, quitar lo que suena a IA | 2 | `modulos/02-humanizador/humanizer/GUIA.md` (patrones en `reference/patterns.md`) |
| Texto plano o predecible, darle variedad | 2 | `modulos/02-humanizador/claude-book/perplexity-improver/GUIA.md` |
| Revisar estilo contra reglas | 2 | `modulos/02-humanizador/claude-book/agents/style-linter.md` |
| Edición completa por capas | 3 | `modulos/03-edicion/book-editor/GUIA.md` (detalle en `reference/`) |
| Pulir un texto corto sin rehacerlo | 3 | `modulos/03-edicion/copy-editing/GUIA.md` |
| Revisar continuidad (ficción) | 3 | `modulos/03-edicion/claude-book/agents/continuity-reviewer.md` |
| Revisar personajes (ficción) | 3 | `modulos/03-edicion/claude-book/agents/character-reviewer.md` |
| Actualizar el estado tras cada capítulo (ficción) | 3 | `modulos/03-edicion/claude-book/agents/state-updater.md` |
| Crítica profunda de un documento con revisores aislados | 3 | `modulos/03-edicion/egm/skills/egm-review/GUIA.md` (ciclo: `egm-review-loop`, resolución: `egm-resolve`) |
| Portada, cartel, imagen de concepto, render | 4 | Sección Módulo 4 de este archivo + `modulos/04-portada/canvas-design/GUIA.md` |
| Compilar, maquetar y exportar | 5 | Sección Módulo 5 de este archivo + `scripts/compile_book.py` |

============================================================
MÓDULO 1: ARQUITECTURA Y ESCRITURA
============================================================

1. Biblia primero (`manuscrito/00-biblia.md`): promesa (qué gana el lector), lector ideal, tono y voz, glosario, índice y arco. En ficción además: personajes, mundo, reglas y línea de tiempo.
2. Un capítulo por archivo. Cada capítulo: una idea central, arco claro (entrada, desarrollo, giro o ejemplo, salida) y puente al siguiente.
3. Ciclo por capítulo (ficción): planificar (chapter-planner) → escribir (chapter-writer) → revisar estilo (style-linter) → continuidad y personajes (Módulo 3) → actualizar `estado/` (state-updater).
4. No ficción: seguir el flujo de `modulos/01-arquitectura/claude-book-skill/GUIA.md` (ingesta, análisis de voz, plan, redacción, compilación).
5. Si falta información del autor (anécdotas, datos, postura), preguntar; nunca inventar hechos.

============================================================
MÓDULO 2: HUMANIZADOR (voz humana, cero rastros de IA)
============================================================

Resumen de reglas (el detalle completo está en `modulos/02-humanizador/`):
- Variar largo de oraciones y párrafos; nada de bloques simétricos que cierran igual.
- Ejemplos concretos (nombres, lugares, cifras, escenas) antes que generalidades.
- Sinónimos simples en lugar de palabras rebuscadas; conservar intacto el glosario.
- Eliminar: "en el vertiginoso mundo de", "es importante destacar", "cabe señalar", "sin lugar a dudas", la fórmula "no se trata solo de X, sino de Y", revelaciones "no es X, es Y", listas mecánicas de tres, cierres moralizantes, preguntas retóricas de relleno, exceso de adjetivos, guiones largos encadenados y negritas decorativas.
- Conservar los giros, el humor y las expresiones propias del autor.
- Control de conceptos en `edicion/conceptos/mapa-conceptos.md` (concepto | capítulo | metáfora usada). Si un concepto reaparece, remitir en una línea o profundizar desde otro ángulo; no repetir metáforas ni ejemplos.
- Verificación automática: `python3 scripts/check_tells_es.py <archivo>` (marcas de IA en español), `python3 scripts/check_tells.py <archivo>` (en inglés) y `python3 scripts/prose_stats.py <archivo>` (ritmo y variación).

============================================================
MÓDULO 3: EDICIÓN EN 3 PASADAS
============================================================

Nunca sobre el original: cada pasada guarda versión y reporte en su carpeta.

1. Pasada 1, estructura (`edicion/pasada-1-estructura/`): orden, ritmo, transiciones, huecos. Base: `book-editor/reference/developmental.md`.
2. Pasada 2, estilo (`edicion/pasada-2-estilo/`): Módulo 2 completo + `book-editor/reference/line-editing.md`.
3. Pasada 3, corrección (`edicion/pasada-3-correccion/`): ortografía, puntuación, consistencia de nombres, fechas y cifras, Markdown. Base: `book-editor/reference/copyedit-proof.md` y `scripts/style_checker.py`.

En ficción, entre pasadas: continuidad, personajes y estado.
Para una crítica muy exigente (por ejemplo antes de publicar), usar egm-review: revisores que no ven el trabajo previo, para que el texto no se califique a sí mismo.

Entregable por capítulo y pasada: reporte breve de cambios + versión limpia + dudas. Los cambios mayores (cortar secciones, cambiar el sentido) se consultan antes.

============================================================
MÓDULO 4: DIRECCIÓN DE ARTE, PORTADA E IMAGEN DE CONCEPTO
============================================================

Convierte título, subtítulo, pasaje, concepto o ficha técnica en una imagen lista: portada, ilustración interior, render de mueble o espacio, escena histórica o bíblica.

1. Análisis: género, lector, emoción principal, época, materiales. Proponer 2 o 3 direcciones creativas.
2. Estilo según el caso:
   - Histórico o bíblico: óleo cinematográfico o fotorrealismo de época, claroscuro tipo Rembrandt, piedra, lino, pergamino, rostros expresivos, atmósfera solemne.
   - Mobiliario o interiores: render fotorrealista, luz natural de ventana, vetas y acabados exactos (melamina, roble...), proporciones reales y escala humana, sin distorsión.
   - Portada comercial: zona superior para título, foco central fuerte, zona inferior para autor y sello, márgenes libres.
3. Sistema visual: paleta HEX (dominante, secundario, acento), tipografía legible en miniatura, zonas seguras.
4. Prompt (en inglés): estilo y medio; sujeto y composición; materiales, colores y texturas; luz y atmósfera; formato (2:3 o 3:4 portada, 16:9 render, 1:1 detalle); negativos (sin texto incrustado, sin piezas deformadas ni flotantes). El texto de la portada se compone aparte.
5. Ejecución: con el generador de imágenes disponible; para la pieza final compuesta (texto + imagen, PNG o PDF) seguir `modulos/04-portada/canvas-design/GUIA.md`.
6. Entregables en `produccion/maquetacion/`: dirección de arte, composición, prompt final, maqueta completa (portada, lomo según páginas y papel, contraportada con gancho, sinopsis y bio). Para muebles: guía de armado.

Siempre diseños originales, nunca copias de portadas, personajes o marcas existentes.

============================================================
MÓDULO 5: PRODUCCIÓN Y EXPORTACIÓN
============================================================

1. Preliminares: portadilla, créditos, dedicatoria, prólogo, índice.
2. `produccion/sinopsis.md`: 1 línea, 1 párrafo y contraportada.
3. `produccion/metadatos-tienda.md`: título, subtítulo, categorías, palabras clave, descripción y precio sugerido, para tiendas internacionales.
4. `produccion/landing-page.md`: gancho, beneficios, muestra, llamada a la acción.
5. Compilar a Word: `python3 scripts/compile_book.py contenido.txt libro.docx --title "T" --author "A"` (requiere `pip install python-docx`; formato de entrada en el encabezado del script).
6. Exportar gratis:
   - `pandoc manuscrito/capitulos/*.md -o libro.epub --metadata title="Título" --css modulos/05-produccion/epub.css`
   - `pandoc manuscrito/capitulos/*.md -o libro.docx`
   - Calibre: `ebook-convert libro.epub libro.azw3` (o .mobi, .pdf)
   Guardar los comandos usados en `scripts/` del libro.

============================================================
FLUJO RÁPIDO
============================================================

- "Tengo una idea" → Módulo 1 (ideación + biblia).
- "Escribe el capítulo X" → Módulos 1 y 2.
- "Edita / humaniza" → Módulo 3 (o solo la pasada pedida).
- "Revísalo a fondo" → egm-review.
- "Haz la portada / la imagen" → Módulo 4.
- "Déjalo listo para publicar" → Módulo 5.
