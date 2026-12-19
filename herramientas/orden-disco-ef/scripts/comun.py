"""Utilidades comunes de orden-disco-ef (MIT). Solo lectura: nada aquí mueve ni borra."""
import csv
import hashlib
import os

TIPOS = {
    "documento": {".pdf", ".doc", ".docx", ".odt", ".rtf", ".txt", ".md", ".ppt", ".pptx"},
    "excel": {".xls", ".xlsx", ".xlsm", ".ods", ".csv", ".tsv"},
    "diseno": {".psd", ".psb", ".cdr", ".ai", ".svg", ".eps"},
    "video": {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".m4v", ".3gp", ".mts", ".m2ts", ".mpg", ".mpeg", ".webm", ".flv"},
    "foto": {".jpg", ".jpeg", ".png", ".heic", ".webp", ".tif", ".tiff", ".bmp"},
}

IGNORAR_DIRS = {"_cuarentena_duplicados", "_reportes", "DISCO_ORDENADO", "$RECYCLE.BIN",
                "System Volume Information", ".git", "node_modules"}


def tipo_de(ext):
    ext = ext.lower()
    for t, exts in TIPOS.items():
        if ext in exts:
            return t
    return "otro"


def sha256(ruta, bloque=1 << 20):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(bloque), b""):
            h.update(b)
    return h.hexdigest()


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def escribir_csv(ruta, filas, campos):
    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(filas)
