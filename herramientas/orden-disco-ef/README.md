# orden-disco-ef

Skill para auditar y ordenar discos duros: documentos, Excel, diseños PSD/CDR, fotos y videos (familia frente a iglesia y eventos). Primero simula, nunca borra y todo se puede deshacer.

| Pieza | Origen | Licencia | Dónde quedó |
|---|---|---|---|
| Servidor MCP Filesystem oficial (v2.5.0) | github.com/modelcontextprotocol/servers (src/filesystem) | MIT / Apache 2.0 | `mcp/filesystem-oficial/` |
| file-system-mcp-server | github.com/calebmwelsh/file-system-mcp-server | MIT | `mcp/file-system-mcp-server/` |
| fast-filesystem-mcp (v3.5.2) | github.com/efforthye/fast-filesystem-mcp | Apache 2.0 | `mcp/fast-filesystem-mcp/` |
| psd-tools (1.28.0) | github.com/psd-tools/psd-tools | MIT | dependencia (`pip install psd-tools`), usada en `scripts/diseno.py` |
| insightface (2.2) | github.com/deepinsight/insightface | código MIT; modelos solo uso no comercial | dependencia (`pip install insightface`), usada en `scripts/fotos.py` y `scripts/videos.py` |
| Similitud de documentos (TF-IDF + coseno) | idea de Pravallikab29/Document-Similarity-Analysis | ese repo no tiene licencia: no se copió código, se escribió desde cero con scikit-learn | `scripts/coincidencias.py` |
| Director y scripts (inventario, duplicados, coincidencias, diseño, fotos, videos, plan, ejecutar, deshacer) | propio | MIT | `SKILL.md`, `scripts/` |

- Versión: 1.0 (19/12/2026). Probada con una carpeta de muestra: inventario, duplicados, coincidencias, diseño, videos, plan, movimiento y deshacer.
- Licencias completas en `licencias/`.
- psd-tools e insightface no se copiaron dentro (pesan cientos de MB); se instalan con pip.

## Cómo usarla

- Claude Code o Codex: copiar la carpeta `orden-disco-ef/` a `.claude/skills/` y pedir "ordena mi disco" o "audita esta carpeta".
- Claude (app): subir la carpeta comprimida como skill. Para tocar el disco hace falta Claude Desktop con un servidor MCP de `mcp/` o con la terminal conectada.
- A mano: seguir los pasos de `SKILL.md` en una terminal.
