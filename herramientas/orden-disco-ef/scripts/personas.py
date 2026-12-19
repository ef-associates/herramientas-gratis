#!/usr/bin/env python3
"""Paso 5a: agrupa solas las caras parecidas para que solo tengas que ponerles nombre.

Uso: python3 personas.py _reportes/inventario.csv -o _reportes/personas [--max-fotos 3000]
       [--motor opencv|insightface] [--min 3]

Resultado: una carpeta por grupo (grupo_001, grupo_002...) con recortes de esa cara, ordenados del
grupo más grande al más chico, y _sin_grupo para caras sueltas.
Qué hacer después:
  1. Abrir la carpeta y RENOMBRAR cada grupo con el nombre de la persona (papa, mama, hija...).
  2. Grupos de gente de la iglesia o eventos: renombrar a iglesia_1, evento_boda, otros_...
  3. Grupos que no sirven: dejarlos con su nombre grupo_NNN o borrar los recortes (son copias).
  4. Si dos grupos son la misma persona, juntar los recortes en una sola carpeta.
  5. Usar esa carpeta como --referencias en fotos.py y videos.py.
Los recortes son copias pequeñas: las fotos originales no se tocan.
"""
import argparse
import os

import cv2
import numpy as np

from caras import Motor, leer_imagen
from comun import leer_csv

EXT_OK = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}


def agrupar(embs, umbral):
    """Agrupamiento simple por centroides: une cada cara al grupo más parecido si supera el umbral."""
    centros, miembros = [], []
    for i, e in enumerate(embs):
        if centros:
            sims = np.array(centros) @ e
            j = int(np.argmax(sims))
            if sims[j] >= umbral:
                miembros[j].append(i)
                c = np.mean([embs[k] for k in miembros[j]], axis=0)
                centros[j] = c / (np.linalg.norm(c) + 1e-9)
                continue
        centros.append(e)
        miembros.append([i])
    return miembros


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("-o", default="_reportes/personas")
    ap.add_argument("--motor", default="opencv", choices=["opencv", "insightface"])
    ap.add_argument("--max-fotos", type=int, default=3000, help="muestra de fotos a revisar")
    ap.add_argument("--min", type=int, default=3, help="caras mínimas para formar grupo")
    ap.add_argument("--recortes", type=int, default=12, help="recortes por grupo")
    a = ap.parse_args()

    motor = Motor(a.motor)
    fotos = [f["ruta"] for f in leer_csv(a.inventario) if f["ext"] in EXT_OK]
    if len(fotos) > a.max_fotos:  # muestra repartida en todo el disco
        paso = len(fotos) / a.max_fotos
        fotos = [fotos[int(i * paso)] for i in range(a.max_fotos)]
    embs, origen = [], []
    for i, ruta in enumerate(fotos, 1):
        img = leer_imagen(ruta)
        if img is None:
            continue
        for e, caja in motor.detectar(img):
            embs.append(e)
            origen.append((ruta, caja))
        if i % 200 == 0:
            print(f"... {i}/{len(fotos)} fotos, {len(embs)} caras")
    if not embs:
        raise SystemExit("No se encontraron caras.")
    grupos = sorted(agrupar(embs, motor.umbral + 0.05), key=len, reverse=True)

    os.makedirs(a.o, exist_ok=True)
    n_grupos = 0
    for g in grupos:
        if len(g) >= a.min:
            n_grupos += 1
            destino = os.path.join(a.o, f"grupo_{n_grupos:03d}")
        else:
            destino = os.path.join(a.o, "_sin_grupo")
        os.makedirs(destino, exist_ok=True)
        for k, idx in enumerate(g[:a.recortes]):
            ruta, (x, y, w, h) = origen[idx]
            img = leer_imagen(ruta)
            m = int(max(w, h) * 0.3)
            recorte = img[max(0, y - m):y + h + m, max(0, x - m):x + w + m]
            if recorte.size:
                nombre = f"{len(os.listdir(destino)) + 1:03d}_{os.path.splitext(os.path.basename(ruta))[0][:40]}.jpg"
                cv2.imencode(".jpg", recorte)[1].tofile(os.path.join(destino, nombre))
    print(f"{len(embs)} caras en {len(fotos)} fotos -> {n_grupos} grupos en {a.o}")
    print("Ahora renombra cada carpeta grupo_NNN con el nombre de la persona (o iglesia_..., otros_...).")


if __name__ == "__main__":
    main()
