---
name: egm-ef
description: Antes de construir una app o producto, revisar el plan con el método Elefante-Pececito de Google (EGM): un agente con todo el contexto arma el plan y revisores sin contexto lo critican para encontrar huecos antes de escribir código. Usar para planear, revisar un diseño, un documento o una propuesta.
---

# EGM E&F (planes revisados antes de construir)

Base: Elephant-Goldfish Model de Google (github.com/google/elephant-goldfish-model, Apache 2.0, commit b60338c del 22/12/2026). Licencia en licencias/. Solo instrucciones: no se conecta a internet.

## Cómo se usa
- Las skills están en skills/<nombre>/SKILL.md y los revisores en agents/. Las rutas relativas de cada skill funcionan desde esta carpeta.
- Empezar por skills/egm/SKILL.md (decide el camino). Atajos: egm-brainstorm (idea a plan), egm-draft (escribir el plan), egm-review (revisión completa), egm-lite (revisión rápida, menos tokens), egm-drift-report (ver si el código se apartó del diseño).

## Reglas de E&F
- Ahorro de tokens: por defecto egm-lite; la revisión completa solo para productos que se van a vender o que manejan cuentas y pagos.
- Planes y revisiones en español; el producto final se piensa para vender al mundo.
- Después de la revisión, construir con las herramientas de E&F y pasar la lista corta de security-audit antes de publicar.
