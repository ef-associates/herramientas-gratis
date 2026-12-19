---
name: orden-disco-ef
description: Auditor y organizador de discos duros en una sola skill. Usar para inventariar una carpeta o disco, encontrar duplicados, cruzar documentos y Excel por empresa, concepto o nombre, agrupar estudios parecidos, clasificar diseños PSD/CDR, separar fotos y videos de familia de los de iglesia y eventos, y mover todo a una estructura ordenada solo después de aprobar el plan.
---

# orden-disco-ef: auditoría y orden de discos

Une en una herramienta: los servidores MCP de archivos (oficial Filesystem, file-system-mcp-server y fast-filesystem-mcp, copiados en `mcp/`), psd-tools, insightface y un análisis de similitud de documentos, más scripts propios que hacen el trabajo de punta a punta. Todo corre en la computadora del usuario: ningún archivo se sube a internet.

Rutas relativas a la carpeta de la skill. Scripts en `scripts/` (Python 3).

============================================================
REGLAS OBLIGATORIAS (MODO SEGURO)
============================================================

1. Primero se simula. Nada se mueve hasta tener `plan_movimientos.csv`, mostrar el resumen al usuario y recibir su aprobación expresa.
2. Nunca se borra nada. Los duplicados exactos (mismo SHA-256) van a `_cuarentena_duplicados/` conservando su ruta de origen.
3. Trazabilidad: se conserva el nombre original; si choca, se agrega `__origen-<carpeta>`. Cada movimiento queda en `registro_movimientos.csv` y se puede deshacer con `deshacer.py`.
4. Lo dudoso no se adivina: fotos y videos grupales dudosos van a `revisar_grupales`, CDR sin miniatura a `cdr_revision_manual`, archivos sin rostros o ilegibles a `revisar_manual`.
5. Empezar por una carpeta de prueba, no por todo el disco. Revisar el resultado con el usuario y recién después ampliar.
6. Ahorro de tokens: no leer archivos del usuario dentro del chat; correr los scripts y mostrar solo sus resúmenes y unas pocas filas de los CSV.
7. Privacidad: los reportes contienen rutas y nombres personales. Se guardan en el disco del usuario, nunca en un repositorio ni en la nube.

============================================================
DATOS QUE PEDIR AL USUARIO AL INICIAR
============================================================

- Ruta de la carpeta de prueba.
- Ruta de las fotos de referencia de la familia: 1 a 3 fotos nítidas por persona, de distintos ángulos, idealmente en subcarpetas con el nombre de cada persona.
- Lista de empresas, conceptos, nombres y NIT a vigilar. Se guarda en `claves.txt`, una por línea, opcionalmente `grupo: clave` (ej. `empresa: Acme S.A.`).
- Dónde crear `DISCO_ORDENADO` (otro disco o carpeta con espacio).

============================================================
ACCESO AL DISCO
============================================================

- Claude Code o una terminal en la computadora del usuario: correr los scripts directamente. Es lo más rápido.
- Claude Desktop sin terminal: instalar uno de los servidores MCP de `mcp/` apuntando SOLO a la carpeta de trabajo:
  - `mcp/filesystem-oficial/`: servidor de referencia (lectura, escritura, mover, listar con carpetas permitidas).
  - `mcp/file-system-mcp-server/`: en Python, con respaldos y utilidades de Windows.
  - `mcp/fast-filesystem-mcp/`: archivos grandes, lectura por bloques y respaldos.
  Instrucciones de instalación en el README de cada uno.

============================================================
INSTALACIÓN (una vez, todo gratis)
============================================================

```
pip install scikit-learn pypdf python-docx openpyxl psd-tools==1.28.0 insightface==2.2 onnxruntime opencv-python-headless numpy
```
Además ffmpeg (incluye ffprobe) para los videos.

============================================================
FLUJO (cada paso es un script; los pasos 1 a 6 solo leen)
============================================================

Ejecutar desde `scripts/`. `R` = carpeta de reportes (por defecto `_reportes`, conviene ponerla fuera de la carpeta analizada).

1. Inventario: `python3 inventario.py CARPETA -o R/inventario.csv`
   Ruta, tamaño, fecha, extensión, tipo (documento, excel, diseño, foto, video, otro) y SHA-256.
2. Duplicados: `python3 duplicados.py R/inventario.csv -o R/duplicados.csv`
   Conserva como original el más antiguo; el resto se propone para cuarentena.
3. Coincidencias en documentos, estudios y Excel: `python3 coincidencias.py R/inventario.csv --claves claves.txt --salida R`
   - `coincidencias_entidades.csv`: qué archivo contiene qué empresa, concepto o nombre (fuerte = 2 o más claves).
   - `grupos_excel_estudios.json`: estudios parecidos (TF-IDF + coseno, umbral ajustable con `--umbral`) y Excel/CSV con las mismas columnas u hojas.
4. Diseño: `python3 diseno.py R/inventario.csv -o R/diseno.csv --miniaturas R/miniaturas`
   PSD por tamaño, modo de color y capas; CDR con miniatura interna se agrupan, el resto a revisión manual.
5. Fotos: `python3 fotos.py R/inventario.csv --referencias REF -o R/fotos.csv`
   familia_confirmada, revisar_grupales, iglesia_y_eventos o revisar_manual.
6. Videos: `python3 videos.py R/inventario.csv --referencias REF -o R/videos.csv`
   Fecha de grabación, duración y resolución; con referencias revisa 6 cuadros por video y usa las mismas categorías que las fotos. Marca los clips de menos de 15 s.
7. Plan (simulación): `python3 plan.py --destino RUTA/DISCO_ORDENADO --reportes R`
   Escribe `plan_movimientos.csv` y muestra cuántos archivos van a cada carpeta. MOSTRAR AL USUARIO Y ESPERAR SU APROBACIÓN.
8. Ejecutar (solo con aprobación): `python3 ejecutar.py R/plan_movimientos.csv --aprobado` (o `--copiar` para dejar los originales).
9. Deshacer si hace falta: `python3 deshacer.py R/registro_movimientos.csv --aprobado`

Ajustes antes de aprobar: el usuario puede editar `plan_movimientos.csv` (cambiar destinos o borrar filas para no mover esos archivos) y luego ejecutar.

============================================================
ESTRUCTURA DESTINO
============================================================

```
DISCO_ORDENADO/
├── 01_DOCUMENTOS_Y_ESTUDIOS/
│   ├── por_empresa_o_concepto/<clave>/
│   ├── estudios_similares/grupo_NNN/
│   └── otros/<año>/
├── 02_DISENO_PSD_CDR/
│   ├── proyectos_agrupados/<carpeta__prefijo>/
│   └── cdr_revision_manual/
├── 03_FOTOS/
│   ├── familia_confirmada/
│   ├── revisar_grupales/
│   ├── iglesia_y_eventos/
│   └── revisar_manual/
├── 04_EXCEL_Y_DATOS/<grupo o clave o año>/
├── 05_VIDEOS/
│   ├── familia_confirmada/<año>/<mes>/
│   ├── revisar_grupales/<año>/<mes>/
│   ├── iglesia_y_eventos/<año>/<mes>/
│   ├── revisar_manual/<año>/<mes>/
│   └── <año>/<mes>/            (si no se usaron fotos de referencia)
└── _cuarentena_duplicados/<ruta original>/
```
Los reportes quedan en la carpeta `R` elegida (se sugiere `DISCO_ORDENADO/_reportes/`). Los archivos de tipo "otro" (programas, sistema) no se tocan.

============================================================
ENTREGA AL USUARIO
============================================================

Después del paso 7, un resumen corto: total de archivos y GB, cuántos van a cada carpeta, cuántos duplicados y MB liberables, cuántos quedan para revisión manual, y las 5 coincidencias de empresa o concepto más importantes. Luego preguntar si se ejecuta.

============================================================
LÍMITES QUE HAY QUE DECIR
============================================================

- CorelDRAW (.cdr) es un formato cerrado: sin miniatura interna no se puede ver su contenido.
- El reconocimiento facial puede fallar con fotos oscuras, de perfil, de niños que crecieron o con muchas personas: por eso existe `revisar_grupales`. Si hay muchos errores, ajustar `--umbral` (más alto = más estricto) o agregar más fotos de referencia.
- Los modelos de insightface son solo para uso no comercial: sirven para ordenar las fotos propias, no para un producto de pago.
- Los PDF escaneados (imagen, sin texto) no se pueden cruzar por contenido sin OCR; quedan en `otros/` o se agrupan por nombre.
