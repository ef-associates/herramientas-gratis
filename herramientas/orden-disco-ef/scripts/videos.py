#!/usr/bin/env python3
"""Paso 5b: clasificar videos (solo lectura, todo local).

Uso: python3 videos.py _reportes/inventario.csv [--referencias CARPETA_REF] [-o _reportes/videos.csv]
       [--cuadros 6] [--motor opencv|insightface] [--umbral N] [--grupal 5]

- Lee duración, resolución y fecha de grabación con ffprobe (gratis, viene con ffmpeg).
- Ordena por año y mes de grabación (si no hay fecha interna, usa la fecha del archivo).
- Con --referencias: toma --cuadros fotogramas repartidos en el video, busca rostros con el mismo
  modelo que fotos.py y propone familia_confirmada / revisar_grupales / iglesia_y_eventos / revisar_manual.
- Marca como "clip_corto" los videos de menos de 15 s (suelen ser pruebas o WhatsApp).
Requiere: ffmpeg/ffprobe. Para caras, lo mismo que fotos.py (motor OpenCV por defecto, apto para uso comercial).
"""
import argparse
import json
import os
import subprocess
import tempfile

from comun import escribir_csv, leer_csv


def probe(ruta):
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format",
                        "-show_streams", ruta], capture_output=True, text=True, timeout=60)
    if r.returncode:
        return None
    d = json.loads(r.stdout or "{}")
    fmt = d.get("format", {})
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
    tags = {k.lower(): val for k, val in (fmt.get("tags") or {}).items()}
    tags.update({k.lower(): val for k, val in (v.get("tags") or {}).items()})
    return {
        "duracion_s": round(float(fmt.get("duration") or 0), 1),
        "resolucion": f"{v.get('width', '?')}x{v.get('height', '?')}",
        "grabado": (tags.get("creation_time") or tags.get("com.apple.quicktime.creationdate") or "")[:19],
    }


def cuadros(ruta, duracion, n, carpeta):
    salidas = []
    for i in range(n):
        t = duracion * (i + 1) / (n + 1)
        out = os.path.join(carpeta, f"c{i}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", ruta, "-frames:v", "1",
                        "-q:v", "3", out], capture_output=True, timeout=60)
        if os.path.exists(out):
            salidas.append(out)
    return salidas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("--referencias", default="")
    ap.add_argument("-o", default="_reportes/videos.csv")
    ap.add_argument("--cuadros", type=int, default=6)
    ap.add_argument("--motor", default="opencv", choices=["opencv", "insightface"])
    ap.add_argument("--umbral", type=float, default=None)
    ap.add_argument("--grupal", type=int, default=5)
    a = ap.parse_args()

    app = refs = None
    if a.referencias:
        from fotos import cargar_modelo, referencias
        app = cargar_modelo(a.motor)
        refs = referencias(app, a.referencias)
        a.umbral = a.umbral or app.umbral
        if not refs:
            raise SystemExit("No se detectó ningún rostro en las fotos de referencia.")

    filas = []
    vids = [f for f in leer_csv(a.inventario) if f["tipo"] == "video"]
    for i, f in enumerate(vids, 1):
        fila = {"ruta": f["ruta"], "duracion_s": "", "resolucion": "", "grabado": "", "periodo": "",
                "rostros": "", "personas": "", "mejor_similitud": "", "destino": "por_fecha", "nota": ""}
        info = probe(f["ruta"])
        if not info:
            fila.update(destino="revisar_manual", nota="video dañado o formato no legible")
            filas.append(fila)
            continue
        fila.update(info)
        fecha = info["grabado"] or f["modificado"]
        fila["periodo"] = fecha[:7].replace("-", "/") if fecha else "sin_fecha"
        if not info["grabado"]:
            fila["nota"] = "fecha tomada del archivo"
        if info["duracion_s"] and info["duracion_s"] < 15:
            fila["nota"] = (fila["nota"] + "; clip_corto").strip("; ")
        if app and info["duracion_s"]:
            from fotos import clasificar, rostros
            with tempfile.TemporaryDirectory() as tmp:
                embs, vistos = [], 0
                for c in cuadros(f["ruta"], info["duracion_s"], a.cuadros, tmp):
                    e = rostros(app, c) or []
                    vistos = max(vistos, len(e))
                    embs += e
            if embs:
                r = clasificar(embs, refs, a.umbral, a.grupal)
                r["rostros"] = vistos  # máximo de rostros en un mismo cuadro
                if r["destino"] == "familia_confirmada" and vistos >= a.grupal:
                    r["destino"] = "revisar_grupales"
                fila.update(r)
            else:
                fila["destino"] = "revisar_manual"
                fila["nota"] = (fila["nota"] + "; sin rostros en los cuadros").strip("; ")
        filas.append(fila)
        if i % 20 == 0:
            print(f"... {i}/{len(vids)} videos")
    escribir_csv(a.o, filas, ["ruta", "duracion_s", "resolucion", "grabado", "periodo", "rostros",
                              "personas", "mejor_similitud", "destino", "nota"])
    cuenta = {}
    for x in filas:
        cuenta[x["destino"]] = cuenta.get(x["destino"], 0) + 1
    horas = sum(float(x["duracion_s"] or 0) for x in filas) / 3600
    print(f"Videos: {len(filas)} ({horas:.1f} h). " + ", ".join(f"{k}={v}" for k, v in sorted(cuenta.items()))
          + f" -> {a.o}")


if __name__ == "__main__":
    main()
