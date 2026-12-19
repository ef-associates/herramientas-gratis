#!/usr/bin/env python3
"""Paso 5: clasificar fotos con fotos de referencia de la familia (solo lectura, todo local).

Uso: python3 fotos.py _reportes/inventario.csv --referencias CARPETA_REF [-o _reportes/fotos.csv]
       [--umbral 0.45] [--grupal 5]

CARPETA_REF: 1 a 3 fotos nítidas por persona, en subcarpetas con su nombre (ref/papa/, ref/mama/...)
             o sueltas. Nada sale de la computadora.
Resultado por foto:
  familia_confirmada  aparece alguien de la familia y la foto tiene menos de --grupal rostros
  revisar_grupales    aparece alguien de la familia en una foto grupal, o la coincidencia es dudosa
  iglesia_y_eventos   hay rostros pero ninguno de la familia
  revisar_manual      sin rostros detectables o foto ilegible
Requiere: pip install insightface onnxruntime opencv-python-headless
Ojo: el código de insightface es MIT, pero sus modelos preentrenados son solo para uso
no comercial (personal o de investigación). Sirve para ordenar fotos propias, no para un producto de pago.
"""
import argparse
import os

from comun import escribir_csv, leer_csv

EXT_OK = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}


def cargar_modelo():
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
    app.prepare(ctx_id=-1, det_size=(640, 640))
    return app


def rostros(app, ruta):
    import cv2
    img = cv2.imread(ruta)
    if img is None:
        return None
    h, w = img.shape[:2]
    escala = 1600 / max(h, w)
    if escala < 1:
        img = cv2.resize(img, (int(w * escala), int(h * escala)))
    caras = sorted(app.get(img), key=lambda c: -(c.bbox[2] - c.bbox[0]) * (c.bbox[3] - c.bbox[1]))
    return [c.normed_embedding for c in caras]  # la cara más grande primero


def referencias(app, carpeta):
    refs = []
    for raiz, _, archivos in os.walk(carpeta):
        persona = os.path.basename(raiz) if raiz != carpeta else "familia"
        for n in archivos:
            if os.path.splitext(n)[1].lower() in EXT_OK:
                emb = rostros(app, os.path.join(raiz, n))
                if emb:
                    refs.append((persona, emb[0]))  # rostro principal (el más grande)
    return refs


def clasificar(embs, refs, umbral, grupal):
    """Decide el destino de una foto (o de un video) a partir de sus rostros."""
    import numpy as np
    mejor, personas = 0.0, set()
    for e in embs:
        for persona, r in refs:
            s = float(np.dot(e, r))
            mejor = max(mejor, s)
            if s >= umbral:
                personas.add(persona)
    if personas and len(embs) < grupal:
        destino = "familia_confirmada"
    elif personas or mejor >= umbral - 0.1:
        destino = "revisar_grupales"
    else:
        destino = "iglesia_y_eventos"
    return {"rostros": len(embs), "personas": ", ".join(sorted(personas)),
            "mejor_similitud": round(mejor, 3), "destino": destino}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventario")
    ap.add_argument("--referencias", required=True)
    ap.add_argument("-o", default="_reportes/fotos.csv")
    ap.add_argument("--umbral", type=float, default=0.45, help="similitud mínima para confirmar")
    ap.add_argument("--grupal", type=int, default=5, help="rostros desde los que una foto es grupal")
    a = ap.parse_args()

    app = cargar_modelo()
    refs = referencias(app, a.referencias)
    if not refs:
        raise SystemExit("No se detectó ningún rostro en las fotos de referencia.")
    print(f"Referencias: {len(refs)} rostros de {len({p for p, _ in refs})} persona(s)")
    filas = []
    fotos = [f for f in leer_csv(a.inventario) if f["ext"] in EXT_OK
             and os.path.abspath(a.referencias) not in f["ruta"]]
    for i, f in enumerate(fotos, 1):
        embs = rostros(app, f["ruta"])
        fila = {"ruta": f["ruta"], "rostros": 0, "personas": "", "mejor_similitud": "", "destino": ""}
        if embs is None or not embs:
            fila["destino"] = "revisar_manual"
        else:
            fila.update(clasificar(embs, refs, a.umbral, a.grupal))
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
