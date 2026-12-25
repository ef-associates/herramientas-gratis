# Avance

Hecho (19/12/2026): repo creado, con README, AGENTS.md y CLAUDE.md.
Hecho (20/12/2026): kit-n1/ — conector propio para la API oficial de Gemini Notebook (notebook.googleapis.com, versión preliminar). JavaScript sin dependencias (Node 18+ o Workers). Funciones: crear/leer/listar/renombrar cuadernos; agregar texto, enlace o PDF; leer, listar y esperar fuentes. Token OAuth en GEMINI_NOTEBOOK_TOKEN (Google no acepta llaves API); proyecto opcional en GEMINI_NOTEBOOK_PROJECT.
Hecho (22/12/2026): revisión automática — kit-n1 sumado al apartado 3 de ORGANIZACION.md y a HERRAMIENTAS.txt; control de seguridad sin hallazgos.
Hecho (22/12/2026): juegos-ef (83 skills de juegos, Apache 2.0) en herramientas/ y plantilla claude-code-game-studios reformada (sin hook de actualización por internet) en skills-reformadas/.
Hecho (22/12/2026): markitdown-ef (uso de MarkItDown de Microsoft para ahorrar tokens con documentos).
Hecho (22/12/2026): egm-ef (método Elefante-Pececito de Google para revisar planes).
Hecho (23/12/2026): tutorial-app-ef (grabador de tutoriales de apps con narración).
Hecho (25/12/2026): revisión automática — versión anotada en README de tutorial-app-ef y markitdown-ef; carpeta ideas/ sumada al apartado 3; control de seguridad sin hallazgos.
Próximo: cuando Google habilite consultas o borrado en la API, sumarlos a kit-n1.
Cómo continuar: leer AGENTS.md; importar con `import { crearCliente } from './kit-n1/index.js'`.
