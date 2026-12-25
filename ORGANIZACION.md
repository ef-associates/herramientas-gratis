ORGANIZACIÓN PÚBLICA
HERRAMIENTAS GRATIS — guía de lo disponible para usar
Repositorio público: sin cuentas, correos, claves ni datos internos
Actualización: 25/12/2026 (se revisa cada 3 días)
│
├── 1. PARA QUÉ SIRVE
│   ├── Tener a mano, en un solo lugar, todo lo gratuito y libre que se puede reutilizar
│   │   en cualquier proyecto: skills, scripts, programas y servicios con plan gratis.
│   ├── Cualquier IA (Claude, Codex, OpenCode u otra) lo lee antes de buscar
│   │   o instalar algo nuevo: primero lo que ya está aquí.
│   └── La organización interna (cuentas, tablero, esquema privado) vive en otro
│       repositorio privado y nunca se copia aquí.
│
├── 2. REGLAS (resumen de AGENTS.md)
│   ├── Nada privado: contraseñas, claves, tokens, correos, clientes, nombres de cuentas.
│   ├── Solo gratis y con licencia libre (MIT, Apache, BSD, GPL…), de fuente oficial
│   │   o muy usada y revisada. Anotar licencia y versión en cada README.
│   ├── Una carpeta por herramienta: herramientas/<nombre>/ con su README.md.
│   ├── Mejorar sin quitar: no borrar funciones que ya andan.
│   └── Al terminar: actualizar AVANCE.md, este archivo y HERRAMIENTAS.txt, y push a main.
│
├── 3. HERRAMIENTAS EN ESTE REPOSITORIO   (lista corta en HERRAMIENTAS.txt)
│   │
│   ├── Skills externas instaladas directo (23/12/2026, revisadas, sin riesgo; no se copian aquí):
│   │   ├── video-shotcraft (Vincentwei1021, Apache 2.0, ea1eaab) · claude-animated-shorts (mromidev, MIT, e3b817b)
│   │   ├── cinematic-film (Moh4696/cinematic-skill, MIT, bf43556) · agent-skills (addyosmani, MIT, 702dac3)
│   │   └── Están en Codex, OpenCode y Antigravity. Remotion: gratis para personas y empresas chicas.
│   │
│   ├── tutorial-app-ef — v1.0 (23/12/2026) — videos tutoriales de apps
│   │   ├── Uso: grabar la app en pantalla escena por escena y narrarla (Playwright + Piper + FFmpeg).
│   │   ├── LICENCIA: código propio de E&F; Playwright (Apache 2.0), Piper (MIT) y FFmpeg (LGPL/GPL) aparte.
│   │   └── Cómo usar: copiar tutorial-app-ef/ a la carpeta de skills; correr grabar.py con un guion.json.
│   │
│   ├── ideas/ — ideas de apps, sin construir (no son herramientas todavía)
│   │   └── asistente-jarvis.md (22/12/2026) → asistente con voz, IA local gratis y una potente solo para lo difícil.
│   │
│   ├── egm-ef — v1.0 (22/12/2026) — planes revisados antes de construir
│   │   ├── Uso: idea a plan, revisión de diseño o documento con revisores sin contexto.
│   │   ├── Base: Elephant-Goldfish Model de Google (Apache 2.0, commit b60338c), sin pruebas ni evaluaciones.
│   │   └── Cómo usar: copiar egm-ef/ a la carpeta de skills y pedir "revisa este plan".
│   │
│   ├── markitdown-ef — v1.0 (22/12/2026) — ahorro de tokens con documentos
│   │   ├── Uso: convertir PDF, Word, Excel, PowerPoint, HTML o EPUB a Markdown antes de leerlos.
│   │   ├── Base: MarkItDown de Microsoft (MIT, 0.1.10 en PyPI al 25/12/2026), instalado con pip;
│   │   │   sin complementos que suban archivos.
│   │   └── Cómo usar: copiar markitdown-ef/ a la carpeta de skills de cada IA.
│   │
│   ├── juegos-ef — v1.0 (22/12/2026) — videojuegos para vender
│   │   ├── Uso: hacer juegos en Godot, Unity, Unreal, Phaser, three.js, PixiJS, Roblox,
│   │   │   pygame y más; mecánicas, arte, sonido, IA, géneros y publicación en Steam o itch.io.
│   │   ├── Entrada única: herramientas/juegos-ef/SKILL.md (83 skills en skills/).
│   │   ├── LICENCIA: Apache 2.0 (awesome-gamedev-agent-skills, commit 2edd54a), en licencias/.
│   │   └── Cómo usar: copiar juegos-ef/ a la carpeta de skills y pedir "hazme un juego".
│   │
│   ├── claude-code-game-studios — skills-reformadas/ (22/12/2026) — plantilla de estudio
│   │   ├── Uso: base para juegos grandes, un repo por juego, con 49 agentes y hooks.
│   │   ├── Reforma: se quitó el hook que se conectaba a GitHub en cada sesión.
│   │   └── LICENCIA: MIT (Donchitos, commit abc0de7). Detalle en README-EF.md.
│   │
│   ├── revisor-ef — v1.0 (19/12/2026) — control de calidad y corrección
│   │   ├── Uso: ver si una app o web funciona, informe de fallas con capturas y pasos,
│   │   │   quitar el aspecto de IA del diseño y corregir solo lo aprobado.
│   │   ├── Entrada única: herramientas/revisor-ef/SKILL.md.
│   │   ├── 01-recorrido: replica-test, dogfood + agent-browser, webapp-testing.
│   │   ├── 02-diseno-humano: Hallmark, unslop, impeccable, taste-design, frontend-design.
│   │   ├── LICENCIAS: MIT, Apache 2.0 y CC BY 4.0 (unslop), textos en licencias/.
│   │   └── Cómo usar: copiar revisor-ef/ a .claude/skills/ y pedir "revisa esta app",
│   │       "recórrela" o "quítale el aspecto de IA".
│   │
│   ├── impronta-ef — v1.0 (19/12/2026) — ingeniería inversa con sello propio
│   │   ├── Uso: estudiar un producto ajeno, reconstruirlo desde cero, mejorarlo con las
│   │   │   quejas de sus usuarios y lanzarlo con marca propia. Imita, no copia código.
│   │   ├── Entrada única: herramientas/impronta-ef/SKILL.md.
│   │   ├── 01-ingenieria-inversa: replica-recon, replica-entrepreneur,
│   │   │   reverse-engineer-marketing, competitor-profiling, extract-design-md, design-md.
│   │   ├── 02-construccion: replica-architect, design, build, backend, test, diff.
│   │   ├── 03-impronta-y-lanzamiento: replica-brand, launch, deploy.
│   │   ├── LICENCIAS: MIT y Apache 2.0, textos en licencias/.
│   │   └── Cómo usar: copiar impronta-ef/ a .claude/skills/ y pedir "quiero mi versión
│   │       de X", "mapea esta app" o "ponle nuestra marca".
│   │
│   ├── orden-disco-ef — v1.1 (19/12/2026) — auditor y organizador de discos
│   │   ├── Uso: inventariar carpetas o discos, encontrar duplicados, cruzar documentos
│   │   │   y Excel por empresa o concepto, clasificar diseños PSD/CDR y separar fotos
│   │   │   y videos de familia de los de iglesia y eventos.
│   │   ├── Modo seguro: primero simula, nunca borra (cuarentena), todo se puede deshacer.
│   │   │   Corre en la PC; ningún archivo se sube a internet.
│   │   ├── Entrada única: herramientas/orden-disco-ef/SKILL.md.
│   │   ├── SCRIPTS (Python 3)
│   │   │   ├── inventario.py, duplicados.py, coincidencias.py (TF-IDF, desde cero).
│   │   │   ├── diseno.py (PSD con psd-tools), fotos.py, videos.py.
│   │   │   ├── caras.py y personas.py → agrupa caras; solo hay que poner nombres.
│   │   │   ├── revisar.py → pantalla de revisión Sí/No.
│   │   │   └── plan.py → ejecutar.py → deshacer.py.
│   │   ├── SERVIDORES MCP DE ARCHIVOS (en mcp/)
│   │   │   ├── Filesystem oficial v2.5.0 → MIT / Apache 2.0.
│   │   │   ├── file-system-mcp-server → MIT.
│   │   │   └── fast-filesystem-mcp v3.5.2 → Apache 2.0.
│   │   ├── CARAS: OpenCV YuNet (MIT) + SFace (Apache 2.0), uso comercial permitido;
│   │   │   modelos se descargan solos con verificación SHA-256.
│   │   │   insightface opcional: modelos SOLO uso no comercial.
│   │   ├── Dependencias: pip install scikit-learn pypdf python-docx openpyxl
│   │   │   psd-tools==1.28.0 opencv-python numpy; ffmpeg para videos.
│   │   ├── LICENCIAS: textos en licencias/.
│   │   └── Cómo usar: copiar a .claude/skills/ y pedir "ordena mi disco";
│   │       en la app de Claude hace falta Desktop con un MCP de mcp/ o la terminal.
│   │
│   ├── editor-ef — v2.0 (19/12/2026) — super skill editorial
│   │   ├── Uso: idear, planificar y escribir libros; humanizar sin rastros de IA;
│   │   │   editar en 3 pasadas; revisar continuidad; portadas; exportar.
│   │   ├── Entrada única: herramientas/editor-ef/SKILL.md (elige el módulo).
│   │   ├── MÓDULOS
│   │   │   ├── 01-arquitectura → Claude-Book (ideación, análisis, biblia, planificador,
│   │   │   │   escritor) y claude-book-skill (no ficción, voz del autor, español).
│   │   │   ├── 02-humanizador → humanizer y mejora de variedad (Claude-Book).
│   │   │   ├── 03-edicion → book-editor, copy-editing, egm-review
│   │   │   │   (revisores aislados) y revisores de continuidad y personajes.
│   │   │   ├── 04-portada → canvas-design (PNG/PDF).
│   │   │   └── 05-produccion → estilo EPUB y compilación.
│   │   ├── SCRIPTS (Python 3)
│   │   │   ├── check_tells_es.py → detector de rastros de IA en español (propio).
│   │   │   ├── check_tells.py y prose_stats.py → rastros y estadísticas de prosa.
│   │   │   ├── style_checker.py → linter de estilo.
│   │   │   └── compile_book.py → compilar el libro.
│   │   ├── LICENCIAS: MIT y Apache 2.0, textos en licencias/.
│   │   ├── Opcionales gratis: python-docx (MIT), Pandoc (GPL), Calibre (GPL).
│   │   └── Cómo usar: copiar la carpeta a .claude/skills/ o subirla comprimida
│   │       como skill; luego pedir en lenguaje normal.
│   │
│   └── kit-n1 — v0.1.0 (20/12/2026) — conector propio para Gemini Notebook (en kit-n1/)
│       ├── Uso: manejar cuadernos de Gemini Notebook desde apps o scripts por la API
│       │   oficial (notebook.googleapis.com, versión preliminar).
│       ├── Funciones: crear, leer, listar y renombrar cuadernos; agregar texto, enlace
│       │   o PDF; leer, listar y esperar fuentes. Reintenta solo si hay límite (429).
│       ├── Requisitos: Node 18+ o Workers, sin dependencias ni telemetría.
│       ├── Credencial: token OAuth en GEMINI_NOTEBOOK_TOKEN (Google no acepta llaves API);
│       │   proyecto opcional en GEMINI_NOTEBOOK_PROJECT. Nunca se sube al repo.
│       ├── LICENCIA: código propio de E&F (sin archivo de licencia ni README, por regla).
│       └── Cómo usar: import { crearCliente } from './kit-n1/index.js'.
│
├── 4. PROGRAMAS GRATUITOS DISPONIBLES (fuera del repo, para usar)
│   ├── 3D y diseño técnico
│   │   ├── Blender → GPL. Modelado, render y animación.
│   │   └── FreeCAD → LGPL. Diseño paramétrico y planos.
│   ├── Imagen y video
│   │   ├── OpenCV → Apache 2.0. Visión por computadora (caras en orden-disco-ef).
│   │   ├── ComfyUI → GPL-3.0. Generación de imágenes con modelos locales
│   │   │   (usa tarjeta de video: solo con autorización del titular).
│   │   └── DaVinci Resolve → gratuito, pero NO libre (licencia propietaria).
│   ├── Libros y documentos
│   │   ├── Pandoc → GPL. Conversión Markdown ↔ DOCX, EPUB, PDF.
│   │   └── Calibre → GPL. EPUB, MOBI, AZW3.
│   ├── Programación y datos
│   │   ├── Git → GPL-2.0.
│   │   ├── Python 3 → licencia PSF.
│   │   ├── PostgreSQL → licencia PostgreSQL. Pruebas locales.
│   │   └── OpenCode → MIT. Agente de programación con modelos gratuitos.
│   └── Seguridad
│       └── KeePassXC → GPL. Gestor de contraseñas cifrado y local.
│
├── 5. SERVICIOS EN LA NUBE CON PLAN GRATUITO
│   │   Usar el plan gratis hasta que haya ingresos. Límites: ver la web oficial,
│   │   cambian seguido.
│   ├── GitHub Free → repositorios, Actions (minutos gratis limitados).
│   ├── Cloudflare → Workers, Pages, D1 y KV tienen capa gratuita.
│   ├── Supabase Free → Postgres, autenticación y almacenamiento.
│   ├── Neon Free → Postgres serverless.
│   └── Resend Free → envío de correo desde apps (un dominio por equipo).
│
├── 6. DIRECTORIOS DE CONSULTA (solo enlaces, no se copian)
│   ├── github.com/anthropics/skills → skills oficiales (Apache 2.0).
│   ├── github.com/ComposioHQ/awesome-claude-skills
│   └── github.com/travisvn/awesome-claude-skills
│
├── 7. CÓMO AGREGAR UNA HERRAMIENTA
│   ├── Confirmar que es gratis, con licencia libre y de fuente confiable.
│   ├── Crear herramientas/<nombre>/ con README: qué hace, origen, licencia,
│   │   versión o fecha de la copia y cómo usarla. Copiar el texto de la licencia.
│   ├── Sumarla al apartado 3 de este archivo.
│   └── Actualizar AVANCE.md y push a main.
│
└── 8. MANTENIMIENTO
    ├── Revisión automática cada 3 días: compara herramientas/ con este archivo,
    │   agrega lo nuevo, corrige lo cambiado y actualiza la fecha.
    ├── Verifica que no haya datos privados en el repositorio.
    └── No borra herramientas ni funciones sin autorización del titular.
