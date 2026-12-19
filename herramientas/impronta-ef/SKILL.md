---
name: impronta-ef
description: Ingeniería inversa e imitación con sello propio. Usar para estudiar una app, web o producto de otro (pantallas, flujos, datos, diseño, marketing y quejas de sus usuarios), reconstruirlo desde cero con código propio, mejorarlo donde falla, ponerle marca, nombre y estilo propios, y lanzarlo.
---

# impronta-ef: estudiar, reconstruir y poner nuestra impronta

Une en una sola herramienta: las 11 skills de Replica (recon, entrepreneur, architect, design, build, backend, test, diff, brand, launch, deploy), reverse-engineer-marketing, competitor-profiling, extract-design-md y design-md. Cada skill original está copiada completa en `modulos/`; su archivo principal se llama `GUIA.md`. Licencias en `licencias/`.

Este archivo es el director: decide qué módulo usar y qué `GUIA.md` leer. No cargar un módulo que la tarea no pida. Rutas relativas a la carpeta de la skill.

============================================================
REGLAS DE ORO (imitar sí, copiar no)
============================================================

1. Se copia la idea, el flujo y la función; nunca el código, los textos, los logos, las imágenes, los íconos ni las fuentes de pago del original. Todo se escribe y diseña de nuevo.
2. Solo fuentes públicas o la cuenta propia del usuario: páginas públicas, capturas, tiendas de apps, ayuda, reseñas. Nada de saltar inicios de sesión ajenos, sacar datos privados ni violar términos de uso.
3. La impronta es obligatoria antes de lanzar: nombre propio, colores propios, voz propia y al menos una mejora real sacada de las quejas de los usuarios del original. Se pasa el barrido de restos del original (replica-brand) antes de publicar.
4. Revisar marcas: antes de elegir nombre, comprobar que no choque con marcas registradas (en las bases oficiales, por ejemplo WIPO Global Brand Database).
5. Enfoque internacional: el producto se piensa para venderse en todo el mundo.
6. Ahorro de tokens: leer solo la `GUIA.md` del paso actual.

============================================================
FLUJO COMPLETO (cuando piden "quiero mi versión de X")
============================================================

FASE 1. Ingeniería inversa (`modulos/01-ingenieria-inversa/`)
  1. replica-recon → `replica-recon/GUIA.md`: mapa de la app: pantallas, flujos, componentes, modelo de datos y lista de funciones.
  2. extract-design-md → `extract-design-md/GUIA.md` (y design-md → `design-md/GUIA.md`): saca el sistema de diseño de la web original a un archivo DESIGN.md: colores, tipografía, espaciado, componentes. Sirve para entender, no para calcar.
  3. reverse-engineer-marketing → `reverse-engineer-marketing/GUIA.md`: cómo creció el competidor, con fechas: lanzamientos, precios, canales, embudo, y dónde es débil.
  4. competitor-profiling → `competitor-profiling/GUIA.md`: ficha del competidor: precios, posicionamiento, funciones, reseñas, separando hechos de suposiciones.
  5. replica-entrepreneur → `replica-entrepreneur/GUIA.md`: lee lo que los usuarios reales odian y piden; ranking de quejas, plan de mejoras y ángulo para vender.
  Entrega de la fase: un resumen corto con el mapa, el diseño extraído, las debilidades y las 3 a 5 mejoras que serán nuestra impronta. Esperar aprobación.

FASE 2. Construcción (`modulos/02-construccion/`)
  6. replica-architect → `replica-architect/GUIA.md`: tecnología (simple y gestionada, preferir opciones gratuitas), base de datos, API y orden de construcción.
  7. replica-design → `replica-design/GUIA.md`: sistema de diseño propio (tokens y componentes) con recursos originales. Aquí entra la estética propia: colores, fuentes libres y estilo de la marca.
  8. replica-build → `replica-build/GUIA.md`: construye pantalla por pantalla, primero el flujo principal completo.
  9. replica-backend → `replica-backend/GUIA.md`: inicio de sesión, base de datos, pagos, correos e integraciones oficiales.
  10. replica-test → `replica-test/GUIA.md` y replica-diff → `replica-diff/GUIA.md`: pruebas y puntaje de paridad contra el original (cuánto cubrimos y qué falta). Para una revisión a fondo de calidad y diseño, usar también la herramienta revisor-ef.

FASE 3. Impronta y lanzamiento (`modulos/03-impronta-y-lanzamiento/`)
  11. replica-brand → `replica-brand/GUIA.md`: nombre, paleta, logo, voz y barrido de restos del original. OBLIGATORIO.
  12. replica-launch → `replica-launch/GUIA.md`: landing con el ángulo de venta, precios frente al original y fichas de tienda.
  13. replica-deploy → `replica-deploy/GUIA.md`: publicar en el dominio propio con control previo (pruebas en verde, barrido limpio, páginas legales).

============================================================
ATAJOS
============================================================

| Pedido | Usar |
|---|---|
| "¿Cómo funciona la app X?" / "mapéala" | replica-recon |
| "Sácale el diseño" | extract-design-md + design-md |
| "¿Cómo creció este competidor?" | reverse-engineer-marketing |
| "Ficha del competidor" | competitor-profiling |
| "¿Qué odian sus usuarios?" / "¿cómo la mejoro?" | replica-entrepreneur |
| "Constrúyela" | Fase 2 completa |
| "¿Qué tan parecida quedó?" | replica-diff |
| "Ponle nuestra marca" | replica-brand |
| "Lánzala" | replica-launch + replica-deploy |
