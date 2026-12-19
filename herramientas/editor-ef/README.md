# editor-ef

Super herramienta editorial: una sola skill que une todas estas, copiadas completas y dirigidas por un solo `SKILL.md`:

| Pieza | Origen | Licencia | Dónde quedó |
|---|---|---|---|
| Claude-Book (ideación, análisis, biblia, planificador, escritor, linter de estilo, continuidad, personajes, estado, mejora de variedad) | github.com/ThomasHoussin/Claude-Book | MIT | `modulos/01`, `02`, `03` (carpetas `claude-book/`), `scripts/style_checker.py`, `modulos/05-produccion/epub.css` |
| claude-book-skill (no ficción, voz del autor, ingesta, reglas de escritura, español, compilación) | github.com/luquiluke/claude-book-skill | MIT | `modulos/01-arquitectura/claude-book-skill/`, `scripts/compile_book.py` |
| book-editor y humanizer (edición por capas, limpieza de IA) | github.com/nuwrldnf8r/book_editor_skill | MIT | `modulos/03-edicion/book-editor/`, `modulos/02-humanizador/humanizer/`, `scripts/check_tells.py`, `scripts/prose_stats.py` |
| copy-editing (pulir sin rehacer) | github.com/coreyhaines31/marketingskills | MIT | `modulos/03-edicion/copy-editing/` |
| egm-review, egm-review-loop, egm-resolve (revisión crítica con revisores aislados) | github.com/google/elephant-goldfish-model | Apache 2.0 | `modulos/03-edicion/egm/` |
| canvas-design (portadas y carteles PNG/PDF) | github.com/anthropics/skills | Apache 2.0 | `modulos/04-portada/canvas-design/` |
| Director, ahorro de tokens, Módulo 4 de imagen, `check_tells_es.py` | propio | MIT | `SKILL.md`, `scripts/check_tells_es.py` |

Directorios de consulta (solo enlaces): ComposioHQ/awesome-claude-skills, travisvn/awesome-claude-skills.

- Versión: 2.0 (19/12/2026). Copias tomadas de la rama principal de cada repo en esa fecha.
- Textos de licencia: carpeta `licencias/`.
- Dependencias opcionales gratuitas: Python 3, python-docx (MIT), Pandoc (GPL), Calibre (GPL).
- Las fuentes tipográficas de canvas-design (OFL) no se copiaron para no pesar; la skill funciona con las fuentes del sistema.

## Cómo usarla

- Claude Code / Codex: copiar la carpeta `editor-ef/` completa a `.claude/skills/` del proyecto (o `~/.claude/skills/`).
- Claude (app): subir la carpeta comprimida como skill.
- Luego pedir en lenguaje normal: "escribe el capítulo 3", "humaniza esto", "haz la portada", "déjalo listo para publicar". El `SKILL.md` elige el módulo.
