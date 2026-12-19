# impronta-ef

Ingeniería inversa e imitación con sello propio en una sola skill: estudia un producto ajeno, lo reconstruye desde cero con código propio, lo mejora donde falla y lo lanza con marca propia.

| Pieza | Origen (commit del 19/12/2026) | Licencia | Dónde quedó |
|---|---|---|---|
| Replica: recon, entrepreneur, architect, design, build, backend, test, diff, brand, launch, deploy | github.com/Jakeschincariol/replica-skill (77c9436) | MIT | `modulos/01`, `02`, `03` |
| reverse-engineer-marketing, competitor-profiling | github.com/coreyhaines31/marketingskills (90606af) | MIT | `modulos/01-ingenieria-inversa/` |
| extract-design-md, design-md | github.com/google-labs-code/stitch-skills (10b1e07) | Apache 2.0 | `modulos/01-ingenieria-inversa/` |
| Director (`SKILL.md`) con reglas de imitar sin copiar | propio | MIT | `SKILL.md` |

- Versión: 1.0 (19/12/2026). Licencias completas en `licencias/`.
- El archivo principal de cada skill copiada se renombró de SKILL.md a GUIA.md para que todo funcione como una sola skill.
- Regla central: se imita la idea y la función, nunca el código, los textos, los logos ni las imágenes del original.

## Cómo usarla

- Claude Code o Codex: copiar la carpeta `impronta-ef/` a `.claude/skills/` y pedir "quiero mi versión de X", "mapea esta app", "ponle nuestra marca".
- Claude (app): subir la carpeta comprimida como skill.
