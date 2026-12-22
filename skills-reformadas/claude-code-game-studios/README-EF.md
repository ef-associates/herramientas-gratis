# Claude Code Game Studios (reformado para E&F)

Origen: github.com/Donchitos/Claude-Code-Game-Studios, licencia MIT (ver LICENSE). Versión fija: commit abc0de7 (9/11/2026). Sin actualización automática.

Qué es: una plantilla para hacer un juego con Claude Code (o Codex) como si fuera un estudio: 49 agentes, unas 74 skills, hooks y reglas para Godot, Unity y Unreal.

Cambios de E&F:
- Se quitó .claude/hooks/update-check.sh, que se conectaba a GitHub en cada sesión para buscar versiones nuevas. session-start.sh lo salta si no existe.
- El resto de los hooks solo revisa y registra archivos del proyecto, sin conexión a internet.
- .claude/scripts/vendor-three.sh baja three.js de cdn.jsdelivr.net solo cuando se pide para un juego web; usarlo solo si el juego lo necesita.

Cómo usarlo: copiar esta carpeta como base de un juego nuevo (un repo por juego), abrir Claude Code o Codex en esa carpeta y pedir el juego. No instalar en ~/.claude ni en ~/.codex: es una plantilla por proyecto.
