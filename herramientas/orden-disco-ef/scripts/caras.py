"""Motor de caras de orden-disco-ef (MIT). Todo local.

Motor por defecto: OpenCV YuNet (detección, MIT) + SFace (reconocimiento, Apache 2.0).
Ambos se pueden usar en productos comerciales. Los modelos se descargan una vez desde el
repositorio oficial opencv/opencv_zoo y se verifican con SHA-256.
Motor opcional: insightface (más preciso, pero sus modelos son solo para uso no comercial).
"""
import hashlib
import os
import urllib.request

os.environ.setdefault("OPENCV_LOG_LEVEL", "ERROR")
import cv2  # noqa: E402
import numpy as np

CARPETA_MODELOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelos")
BASE = "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/"
MODELOS = {
    "yunet": ("face_detection_yunet/face_detection_yunet_2023mar.onnx",
              "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"),
    "sface": ("face_recognition_sface/face_recognition_sface_2021dec.onnx",
              "0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79"),
}
# Umbral recomendado por OpenCV para SFace con similitud coseno: 0.363
UMBRAL_POR_MOTOR = {"opencv": 0.363, "insightface": 0.45}


def modelo(nombre):
    rel, sha = MODELOS[nombre]
    ruta = os.path.join(CARPETA_MODELOS, os.path.basename(rel))
    if not os.path.exists(ruta):
        os.makedirs(CARPETA_MODELOS, exist_ok=True)
        print(f"Descargando modelo {nombre} (una sola vez)...")
        urllib.request.urlretrieve(BASE + rel, ruta + ".tmp")
        os.replace(ruta + ".tmp", ruta)
    h = hashlib.sha256(open(ruta, "rb").read()).hexdigest()
    if h != sha:
        os.remove(ruta)
        raise SystemExit(f"El modelo {nombre} descargado no coincide con el oficial; se borró. Reintentar.")
    return ruta


def leer_imagen(ruta, lado_max=1600):
    datos = np.fromfile(ruta, dtype=np.uint8)  # soporta rutas con tildes en Windows
    img = cv2.imdecode(datos, cv2.IMREAD_COLOR) if datos.size else None
    if img is None:
        return None
    h, w = img.shape[:2]
    esc = lado_max / max(h, w)
    if esc < 1:
        img = cv2.resize(img, (int(w * esc), int(h * esc)))
    return img


class Motor:
    """detectar(img) -> lista de (embedding normalizado, caja x,y,w,h), la cara más grande primero."""

    def __init__(self, nombre="opencv"):
        self.nombre = nombre
        self.umbral = UMBRAL_POR_MOTOR[nombre]
        if nombre == "opencv":
            self.det = cv2.FaceDetectorYN.create(modelo("yunet"), "", (320, 320), 0.8, 0.3, 5000)
            self.rec = cv2.FaceRecognizerSF.create(modelo("sface"), "")
        else:
            from insightface.app import FaceAnalysis
            self.app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
            self.app.prepare(ctx_id=-1, det_size=(640, 640))

    def detectar(self, img):
        salida = []
        if self.nombre == "opencv":
            h, w = img.shape[:2]
            self.det.setInputSize((w, h))
            _, caras = self.det.detect(img)
            for c in (caras if caras is not None else []):
                if c[2] < 40 or c[3] < 40:  # caras muy chicas: poco confiables
                    continue
                alineada = self.rec.alignCrop(img, c)
                e = self.rec.feature(alineada).flatten()
                salida.append((e / (np.linalg.norm(e) + 1e-9), tuple(int(v) for v in c[:4])))
        else:
            for f in self.app.get(img):
                x1, y1, x2, y2 = (int(v) for v in f.bbox)
                salida.append((f.normed_embedding, (x1, y1, x2 - x1, y2 - y1)))
        return sorted(salida, key=lambda s: -s[1][2] * s[1][3])
