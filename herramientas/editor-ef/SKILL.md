---
name: editor-ef
description: Sistema editorial completo en una sola skill. Usar para escribir, editar, humanizar (sin rastros de IA), controlar conceptos repetidos, diseñar portadas o imágenes de concepto y preparar la producción y exportación de libros y textos largos, con ahorro estricto de tokens.
---

# editor-ef: escritura, edición humana, portada y producción

Una sola herramienta para llevar un libro (o cualquier texto largo) desde la idea hasta el archivo listo para publicar. Funciona por módulos: se usa solo el que pide la tarea.

## Regla 0: ahorro de tokens (siempre primero)

1. En cada turno cargar solo: `manuscrito/00-biblia.md`, `edicion/conceptos/mapa-conceptos.md` y el capítulo activo. Nada más salvo que la tarea lo exija.
2. No leer carpetas ni archivos enteros si basta un fragmento: buscar primero la línea, sección o término.
3. Compactar el contexto: recortar logs, quitar repeticiones y espacios sobrantes antes de procesar.
4. Respuestas austeras: sin introducciones ni cierres de relleno. Reportes cortos.
5. Trabajo pesado y mecánico (borradores toscos, listas de sinónimos, formateo, resúmenes) puede ir a un modelo rápido o gratuito si existe; el ritmo literario, la estructura y el pulido final los hace el modelo principal.
6. Nunca sobrescribir el borrador original sin dejar registro en `edicion/`.

## Estructura del proyecto

```
libro/
├── README.md
├── manuscrito/
│   ├── 00-biblia.md            promesa, lector ideal, tono, glosario
│   └── capitulos/              01-intro.md, 02-....md (un archivo por capítulo)
├── edicion/
│   ├── pasada-1-estructura/    reportes de flujo, ritmo y huecos
│   ├── pasada-2-estilo/        voz humana, claridad, limpieza de IA
│   ├── pasada-3-correccion/    ortografía, puntuación, consistencia
│   └── conceptos/mapa-conceptos.md
├── produccion/
│   ├── sinopsis.md
│   ├── metadatos-tienda.md
│   ├── landing-page.md
│   └── maquetacion/            portada, lomo, contraportada, prompts de imagen
└── scripts/                    exportación (Pandoc / Calibre)
```

Si la estructura no existe, crearla al empezar. Si el usuario trabaja sin carpetas (en chat), aplicar los mismos pasos por bloques.

## Módulo 1: arquitectura y escritura

1. Antes de escribir, crear o leer `00-biblia.md`: promesa del libro (qué gana el lector), lector ideal, tono y voz del autor, glosario de términos clave, índice y arco.
2. Escribir un capítulo por archivo en `manuscrito/capitulos/`, respetando la biblia.
3. Cada capítulo: una idea central, un arco claro (entrada, desarrollo, giro o ejemplo, salida) y un puente al siguiente.
4. Si falta información del autor (anécdotas, datos, postura), preguntar en lugar de inventar.

## Módulo 2: humanizador (voz humana y cero rastros de IA)

Ritmo y estructura humana:
- Variar la longitud de oraciones y párrafos; evitar bloques simétricos que cierran igual.
- Evitar índices o secciones con el mismo largo y la misma forma.
- Preferir ejemplos concretos (nombres, lugares, cifras, escenas) sobre generalidades.

Lenguaje claro:
- Cambiar palabras rebuscadas o tecnicismos innecesarios por sinónimos simples y naturales.
- Conservar intactos los términos del glosario de `00-biblia.md`.

Limpieza de rastros de IA (eliminar o reescribir):
- Muletillas: "en el vertiginoso mundo de...", "es importante destacar", "cabe señalar", "en definitiva", "sin lugar a dudas".
- Fórmula "no se trata solo de X, sino de Y" y revelaciones del tipo "no es X, es Y".
- Listas mecánicas de tres elementos y paralelismos forzados.
- Cierres moralizantes vacíos y preguntas retóricas de relleno.
- Exceso de adjetivos, guiones largos encadenados y negritas decorativas.
- Conservar siempre los giros, el humor y las expresiones propias del autor.

Control de conceptos (cero repeticiones):
- Mantener `edicion/conceptos/mapa-conceptos.md` con una fila por idea: concepto | capítulo donde se definió | metáfora o ejemplo usado.
- Si un concepto reaparece, no explicarlo de nuevo: remitir en una línea o profundizar desde un ángulo nuevo.
- No repetir la misma metáfora ni el mismo ejemplo en dos capítulos.

## Módulo 3: edición en 3 pasadas

Nunca editar sobre el original: cada pasada guarda su versión y su reporte en su carpeta.

1. Pasada 1, estructura (`edicion/pasada-1-estructura/`): orden lógico, ritmo, transiciones, huecos, partes que sobran o faltan.
2. Pasada 2, estilo (`edicion/pasada-2-estilo/`): aplicar el Módulo 2 completo.
3. Pasada 3, corrección (`edicion/pasada-3-correccion/`): ortografía, puntuación, consistencia de nombres, fechas y cifras, formato Markdown limpio.

Entregable por capítulo y pasada:
- Reporte breve de cambios (qué y por qué, en viñetas cortas).
- Versión limpia.
- Lista corta de dudas; los cambios mayores (cortar secciones, cambiar el sentido) se consultan antes de aplicarse.

## Módulo 4: dirección de arte, portada e imagen de concepto

Convierte un título, subtítulo, pasaje, concepto o ficha técnica en una imagen lista para generar: portada de libro, ilustración interior, render de mueble o espacio, escena histórica o bíblica.

1. Análisis: género y subgénero, lector objetivo, emoción principal, época, materiales. Proponer 2 o 3 direcciones creativas.
2. Estilo según el caso:
   - Histórico o bíblico: pintura al óleo cinematográfica o fotorrealismo de época, claroscuro tipo Rembrandt, texturas de piedra, lino, pergamino, rostros expresivos, atmósfera solemne.
   - Mobiliario o arquitectura de interiores: render fotorrealista, luz natural de ventana, vetas y acabados exactos (melamina, roble, etc.), proporciones reales y escala humana, sin distorsión óptica.
   - Portada comercial: jerarquía clara (zona superior para título, punto focal central, zona inferior para autor y sello), márgenes libres para el texto.
3. Sistema visual: paleta con HEX (dominante, secundario, acento), tipografía legible en miniatura, zonas seguras.
4. Estructura de cada prompt (en inglés para el generador):
   - Estilo y medio.
   - Sujeto principal y composición.
   - Materiales, colores y texturas.
   - Iluminación y atmósfera.
   - Encuadre y formato: 2:3 o 3:4 portada vertical, 16:9 renders y panorámicas, 1:1 detalle.
   - Negativos: sin texto incrustado en la imagen, sin piezas deformadas ni elementos flotantes. El texto de portada se compone aparte.
5. Entregables (en `produccion/maquetacion/`):
   - Dirección de arte y paleta HEX.
   - Propuesta de composición y jerarquía.
   - Prompt final listo para el generador de imágenes disponible.
   - Maqueta de cubierta completa: portada, lomo (ancho según número de páginas y papel) y contraportada (gancho, sinopsis breve, bio o créditos). Para muebles: guía de armado.

No reproducir portadas, personajes ni marcas existentes: siempre diseños originales.

## Módulo 5: producción y exportación

1. Preliminares: portadilla, créditos, dedicatoria, prólogo, índice.
2. `produccion/sinopsis.md`: versión de 1 línea, de 1 párrafo y de contraportada.
3. `produccion/metadatos-tienda.md`: título, subtítulo, categorías, palabras clave, descripción, precio sugerido. Pensado para tiendas internacionales.
4. `produccion/landing-page.md`: gancho, beneficios, muestra, llamada a la acción.
5. Exportación gratuita: unir capítulos y convertir con Pandoc (EPUB, DOCX, PDF) y Calibre (MOBI, AZW3). Ejemplo:
   `pandoc manuscrito/capitulos/*.md -o libro.epub --metadata title="Título"`
   Guardar los comandos usados en `scripts/`.

## Flujo rápido

- "Escribe el capítulo X" → Módulo 1 (+ Módulo 2 al redactar).
- "Edita / humaniza / quita lo de IA" → Módulo 3 (las 3 pasadas) o solo la pasada pedida.
- "Haz la portada / la imagen de..." → Módulo 4.
- "Déjalo listo para publicar" → Módulo 5.
