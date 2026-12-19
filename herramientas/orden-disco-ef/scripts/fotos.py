#!/usr/bin/env python3
"""Paso 5: clasificar fotos con fotos de referencia (solo lectura, todo local).

Uso: python3 fotos.py _reportes/inventario.csv --referencias CARPETA_REF [-o _reportes/fotos.csv]
       [--motor opencv|insightface] [--umbral N] [--grupal 5]

CARPETA_REF: una subcarpeta por persona con 1 a 10 fotos o recortes de su cara (ref/papa/, ref/hija/...).
  La forma más fácil de armarla es con personas.py (agrupa las caras solo y tú solo pones nombres).
  Subcarpetas que empiezan con "iglesia", "evento" u "otros" son gente que NO es de la familia:
  si aparecen, ayudan a mandar la foto a iglesia_y_eventos. Las que empiezan con "_" se ignoran.
Resultado por foto:
  familia_confirmada  aparece alguien de la familia y la foto tiene menos de --grupal caras
  revisar_grupales    familia en foto grupal, o coincidencia dudosa
  iglesia_y_eventos   hay caras pero ninguna de la familia
  revisar_manual      sin caras detectables o foto ilegible
Motor por defecto: OpenCV YuNet + SFace (apto para uso comercial). Requiere: pip install opencv-python numpy
"""
import argparse
import os

import numpy as np

from caras import Motor, leer_imagen
from comun import escribir_csv, leer_csv

EXT_OK = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
NO_FAMILIA = ("iglesia", "evento", "otros")


def es_familia(persona):
    return not persona.lower().startswith(NO_FAMILIA)


def cargar_modelo(nombre="opencv"):
    return Motor(nombre)


def rostros(motor, ruta):
    img = leer_imagen(ruta)
    if img is None:
        return None
    return [e for e, _ in motor.detectar(img)]


def referencias(motor, carpeta):
    refs = []
    for raiz, _, archivos in os.walk(carpeta):
        persona = os.path.basename(raiz) if os.path.abspath(raiz) != os.path.abspath(carpeta) else "familia"
        if persona.startswith("_"):
            continue
        for n in archivos:
            if os.path.splitext(n)[1].lower() in EXT_OK:
                emb = rostros(motor, os.path.join(raiz, n))
                if emb:
                    refs.append((persona, emb[0]))
    return refs


def clasificar(embs, refs, umbral, grupal):
    """Decide el destino de una foto (o de un video) a partir de sus caras."""
    mejor_fam, familia, otros = 0.0, set(), set()
    for e in embs:
        mejor_p, quien = 0.0, None
        for persona, r in refs:
            s = float(np.dot(e, r))
            if s > mejor_p:
                mejor_p, quien = s, persona
        if quien and mejor_p >= umbral:
            (familia if es_familia(quien) else otros).add(quien)
        if quien and es_familia(quien):
            mejor_fam = max(mejor_fam, mejor_p)
    if familia and len(embs) < grupal:
        destino = "familia_confirmada"
    elif familia or (mejor_fam >= umbral - 0.08 and not otros):
        destino = "revisar_grupales"
    else:
        destino = "iglesia_y_eventos"
    return {"rostros": len(embs), "personas": ", ".join(sorted(familia | otros)),
            "mejor_similitud": round(mejor_fam, 3), "destino": destino}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("--referencias", required=True)
    ap.add_argument("-o", default="_reportes/fotos.csv")
    ap.add_argument("--motor", default="opencv", choices=["opencv", "insightface"])
    ap.add_argument("--umbral", type=float, default=None, help="más alto = más estricto")
    ap.add_argument("--grupal", type=int, default=5, help="caras desde las que una foto es grupal")
    a = ap.parse_args()

    motor = cargar_modelo(a.motor)
    umbral = a.umbral or motor.umbral
    refs = referencias(motor, a.referencias)
    if not refs:
        raise SystemExit("No se detectó ninguna cara en las fotos de referencia.")
    print(f"Referencias: {len(refs)} caras de {len({p for p, _ in refs})} persona(s). Motor {a.motor}, umbral {umbral}")
    ref_abs = os.path.abspath(a.referencias)
    fotos = [f for f in leer_csv(a.inventario) if f["ext"] in EXT_OK and not f["ruta"].startswith(ref_abs)]
    filas = []
    for i, f in enumerate(fotos, 1):
        embs = rostros(motor, f["ruta"])
        fila = {"ruta": f["ruta"], "rostros": 0, "personas": "", "mejor_similitud": "", "destino": "revisar_manual"}
        if embs:
            fila.update(clasificar(embs, refs, umbral, a.grupal))
        filas.append(fila)
        if i % 100 == 0:
            print(f"... {i}/{len(fotos)} fotos")
    escribir_csv(a.o, filas, ["ruta", "rostros", "personas", "mejor_similitud", "destino"])
    cuenta = {}
    for x in filas:
        cuenta[x["destino"]] = cuenta.get(x["destino"], 0) + 1
    print("Fotos: " + ", ".join(f"{k}={v}" for k, v in sorted(cuenta.items())) + f" -> {a.o}")


if __name__ == "__main__":
    main()
