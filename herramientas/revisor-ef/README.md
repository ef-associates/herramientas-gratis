# revisor-ef

Control de calidad y corrección de productos digitales en una sola skill: recorre la app, entrega el informe de fallas, quita el aspecto de IA y corrige lo aprobado.

| Pieza | Origen (commit del 19/12/2026) | Licencia | Dónde quedó |
|---|---|---|---|
| replica-test | github.com/Jakeschincariol/replica-skill (77c9436) | MIT | `modulos/01-recorrido/replica-test/` |
| dogfood y agent-browser (v0.45.1) | github.com/vercel-labs/agent-browser (bc164e7) | Apache 2.0 | `modulos/01-recorrido/dogfood/`, `agent-browser/` |
| webapp-testing | github.com/anthropics/skills (c82f95b) | Apache 2.0 | `modulos/01-recorrido/webapp-testing/` |
| Hallmark (v2.0.0) | github.com/Nutlope/hallmark (04977e1) | MIT | `modulos/02-diseno-humano/hallmark/` |
| unslop | github.com/heydamir/unslop (7b01aa9) | CC BY 4.0 (citar al autor: Damir Sokolovsky) | `modulos/02-diseno-humano/unslop/` |
| impeccable (v4.13.16) | github.com/pbakaus/impeccable (46fe6de) | Apache 2.0 | `modulos/02-diseno-humano/impeccable/` |
| taste-design | github.com/google-labs-code/stitch-skills (10b1e07) | Apache 2.0 | `modulos/02-diseno-humano/taste-design/` |
| frontend-design | github.com/anthropics/skills (c82f95b) | Apache 2.0 | `modulos/02-diseno-humano/frontend-design/` |
| Director (`SKILL.md`) | propio | MIT | `SKILL.md` |

- Versión: 1.0 (19/12/2026). Licencias completas en `licencias/`.
- El archivo principal de cada skill copiada se renombró de SKILL.md a GUIA.md para que todo funcione como una sola skill.

## Cómo usarla

- Claude Code o Codex: copiar la carpeta `revisor-ef/` a `.claude/skills/` y pedir "revisa esta app", "recórrela", "quítale el aspecto de IA".
- Claude (app): subir la carpeta comprimida como skill.
