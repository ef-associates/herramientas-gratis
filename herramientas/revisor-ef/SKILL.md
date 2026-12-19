---
name: revisor-ef
description: Revisa productos digitales (apps, páginas web, landings, paneles) para ver si funcionan bien y los corrige. Usar para recorrer una app pantalla por pantalla, encontrar fallas con capturas y pasos para repetirlas, hacer pruebas automáticas con navegador, y quitar el aspecto de IA del diseño (tipografía, colores, espaciado, textos) para que se vea hecho a mano.
---

# revisor-ef: control de calidad y corrección

Une en una sola herramienta: replica-test, dogfood (con agent-browser), webapp-testing, Hallmark, unslop, impeccable, taste-design y frontend-design. Cada skill original está copiada completa en `modulos/`; su archivo principal se llama `GUIA.md`. Licencias en `licencias/`.

Este archivo es el director: decide qué módulo usar y qué `GUIA.md` leer. No cargar un módulo que la tarea no pida. Rutas relativas a la carpeta de la skill.

============================================================
REGLAS
============================================================

1. Primero el informe, después los arreglos. Nunca corregir nada sin entregar antes el informe de fallas y recibir el visto bueno del usuario.
2. Mejorar sin quitar: no borrar funciones, pantallas ni contenidos que ya funcionan. Cada corrección debe dejar todo lo anterior andando.
3. Ahorro de tokens: leer solo la `GUIA.md` del paso actual y solo la sección necesaria. Capturas y registros largos van a archivos, no al chat.
4. Cuentas y datos reales: en una app en producción, no crear pagos ni borrar datos. Usar cuentas de prueba. Las contraseñas las escribe el usuario.
5. Enfoque internacional: revisar textos, formatos de fecha, moneda e idioma pensando en clientes de todo el mundo.

============================================================
FLUJO COMPLETO (cuando piden "revisa esta app")
============================================================

Paso 1. Recorrido funcional (elegir uno, o combinar):
  - replica-test → `modulos/01-recorrido/replica-test/GUIA.md`
    Recorre la app pantalla por pantalla contra su lista de funciones y entrega un informe de fallas priorizado. Es el recorrido por defecto.
  - dogfood → `modulos/01-recorrido/dogfood/GUIA.md` (usa la herramienta de `modulos/01-recorrido/agent-browser/GUIA.md`)
    Navega como un usuario común y anota cada error con capturas, video y pasos para repetirlo.
  - webapp-testing → `modulos/01-recorrido/webapp-testing/GUIA.md`
    Pruebas automáticas con Playwright: formularios, botones, consola y red. Ideal para apps locales y para repetir pruebas después de cada arreglo.

Paso 2. Revisión de diseño (aspecto de IA):
  - Hallmark, modo auditoría → `modulos/02-diseno-humano/hallmark/GUIA.md` ("hallmark audit"): puntúa contra su prueba anti-slop, sin tocar nada.
  - unslop → `modulos/02-diseno-humano/unslop/GUIA.md`: detecta degradados violetas, brillos, emojis como etiquetas, letras genéricas, espaciado irregular.
  - impeccable → `modulos/02-diseno-humano/impeccable/GUIA.md`: jerarquía, tipografía, color, accesibilidad, estados vacíos, móvil.

Paso 3. Informe único al usuario (archivo `informe-revision.md` o un doc):
  - Fallas funcionales: qué pasa, dónde, cómo repetirlo, gravedad (bloquea / molesta / detalle), captura.
  - Fallas de diseño: lo que delata IA y lo que dificulta el uso.
  - Lista de arreglos propuesta, en orden: primero lo que bloquea, después lo que molesta, al final lo estético.
  Preguntar qué se arregla.

Paso 4. Corrección (solo lo aprobado):
  - Funcional: arreglar en el código; para fallas difíciles, diagnosticar la causa antes de cambiar.
  - Diseño: unslop (orden: espaciado, color, íconos, textos, tipografía, maquetación, detalles, imágenes, movimiento) o Hallmark modo rediseño ("hallmark redesign"). Para un estilo propio con personalidad: taste-design → `modulos/02-diseno-humano/taste-design/GUIA.md` y frontend-design → `modulos/02-diseno-humano/frontend-design/GUIA.md`.

Paso 5. Verificación: repetir el recorrido del Paso 1 (webapp-testing sirve para repetirlo automático) y confirmar que lo arreglado funciona y que nada de lo anterior se rompió. Entregar el antes y después.

============================================================
ATAJOS
============================================================

| Pedido | Usar |
|---|---|
| "¿Funciona bien mi app?" / "recórrela" | Paso 1 con replica-test + Paso 3 |
| "Úsala como cliente y anota errores" | dogfood |
| "Prueba automática" / "repite las pruebas" | webapp-testing |
| "Se ve hecho con IA" / "humanízala" | Hallmark audit + unslop, luego Paso 4 de diseño |
| "Pule el diseño" / accesibilidad | impeccable |
| "Dale un estilo propio" / fuentes con personalidad | taste-design + frontend-design |
| "Diseña algo nuevo que no parezca IA" | Hallmark (modo por defecto) |

============================================================
HERRAMIENTAS QUE NECESITAN INSTALACIÓN (gratis)
============================================================

- agent-browser (para dogfood): `npm install -g agent-browser` (Apache 2.0).
- Playwright (para webapp-testing): `pip install playwright` y `playwright install chromium` (Apache 2.0).
- Hallmark e impeccable traen scripts Node en sus carpetas `scripts/`; requieren Node 18 o superior.
Si no se puede instalar nada, el recorrido se hace con el navegador que tenga la sesión y las guías igual aplican.
