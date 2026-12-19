"""Pasa a blanco y negro las capturas del Rigol y la figura de la reparacion.
Uso: python -I recolor_bn.py <carpeta con las figuras en color> <carpeta de salida>"""
import os
import sys

import numpy as np
from PIL import Image

ENT, SAL = sys.argv[1], sys.argv[2]
os.makedirs(SAL, exist_ok=True)


def cargar(nombre):
    return np.asarray(Image.open(os.path.join(ENT, nombre)).convert("RGB")).astype(float) / 255


def guardar(g, nombre):
    ruta = os.path.join(SAL, nombre)
    Image.fromarray(np.clip(g * 255 + 0.5, 0, 255).astype(np.uint8), "L").save(ruta, optimize=True)
    print("guardada:", ruta, g.shape[1], "x", g.shape[0])


# Capturas del osciloscopio: fondo blanco; canal 2 (cian) en negro, canal 1 (amarillo) en gris
for nombre in ("osc_tp4_3w.png", "osc_tp4_recorte.png"):
    a = cargar(nombre)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(axis=2), a.min(axis=2)
    sat = mx - mn
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    ch1 = (sat > 0.3) & (r > 0.4) & (g > 0.4) & (b < np.minimum(r, g) - 0.2)
    ch2 = (sat > 0.3) & (g > 0.4) & (b > 0.4) & (r < np.minimum(g, b) - 0.2)
    otro = (sat > 0.3) & ~ch1 & ~ch2
    salida = 1 - lum ** 1.6                      # neutros invertidos: el fondo negro queda blanco
    salida[ch2] = 1 - mx[ch2]
    salida[ch1] = 1 - 0.55 * mx[ch1]
    salida[otro] = 1 - 0.8 * mx[otro]
    guardar(salida, nombre)

# Reparacion: los colores (rojo, verde, naranja) pasan a negro; el cobre queda en grises
nombre = "reparacion_cortes_plano_masa.png"
a = cargar(nombre)
mx, mn = a.max(axis=2), a.min(axis=2)
sat = mx - mn
lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
peso = np.clip((sat - 0.12) / 0.35, 0, 1)
salida = (0.35 + 0.65 * lum) * (1 - peso)     # cobre mas claro para que resalten las marcas en negro
# recortar a la zona de las marcas (deja afuera el titulo de arriba y el resto de la placa)
filas = np.where((peso > 0.5).any(axis=1))[0]
cols = np.where((peso > 0.5).any(axis=0))[0]
filas = filas[filas > 60]                       # el titulo esta en las primeras filas
M = 90
y0, y1 = max(filas[0] - M, 0), min(filas[-1] + M, salida.shape[0])
x0, x1 = max(cols[0] - M, 0), min(cols[-1] + M, salida.shape[1])
guardar(salida[y0:y1, x0:x1], nombre)
