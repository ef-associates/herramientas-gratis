---
name: markitdown-ef
description: Antes de leer un PDF, Word, Excel, PowerPoint, HTML, CSV o EPUB largo, convertirlo a texto Markdown limpio con MarkItDown (Microsoft) para gastar muchos menos tokens. Usar siempre que un documento pese más de unas pocas páginas.
---

# MarkItDown E&F (ahorro de tokens)

Herramienta oficial de Microsoft (github.com/microsoft/markitdown, licencia MIT). Convierte documentos a Markdown sin conexión a internet.

## Cuándo
- Documento de más de 3 páginas, Excel con varias hojas, presentaciones o páginas HTML guardadas.
- No hace falta para textos cortos ni para imágenes: ahí se lee directo.

## Cómo
1. Convertir: `python -m markitdown "archivo.pdf" -o "archivo.md"` (en la PC del titular está instalado para el usuario).
   Si no está: `python -m pip install --user "markitdown[pdf,docx,xlsx,pptx]"`.
2. Leer solo el .md, y de él solo las partes que la tarea necesita (buscar con grep o por títulos).
3. Guardar el .md al lado del original solo si se va a volver a usar; si no, en una carpeta temporal.

## Reglas
- No usar los complementos que mandan archivos a servicios externos (Azure Document Intelligence o modelos de IA para describir imágenes) sin permiso del titular.
- Los documentos de E&F no se suben a ningún servicio para convertirlos.
