"""Estima la frecuencia del canal 1 (amarillo) en capturas del Rigol a partir del periodo
en pixeles, calibrando con capturas de frecuencia conocida y la misma base de tiempo."""
import sys
import numpy as np
from PIL import Image

RAW = sys.argv[1]


def periodo_px(n):
    im = np.asarray(Image.open(f"{RAW}/NewFile{n}.bmp").convert("RGB")).astype(int)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    amarillo = (r > 180) & (g > 180) & (b < 90)
    amarillo[:20, :] = False      # barra de arriba
    amarillo[200:, :] = False     # barra de abajo
    xs, ys = [], []
    for x in range(12, 308):
        col = np.nonzero(amarillo[:, x])[0]
        if col.size:
            xs.append(x)
            ys.append(col.mean())
    xs, ys = np.array(xs), np.array(ys)
    medio = (ys.max() + ys.min()) / 2
    s = ys - medio
    # cruces de bajada en pantalla (la senal sube), con interpolacion lineal
    cruces = [xs[i] + s[i] / (s[i] - s[i + 1]) * (xs[i + 1] - xs[i])
              for i in range(len(s) - 1) if s[i] > 0 >= s[i + 1]]
    d = np.diff(cruces)
    return float(np.median(d)), len(cruces)


# base de 2 ms/div: 4 (290,7 Hz) y 6 (500 Hz) calibran a 5
# base de 200 us/div: 9 (3,472 kHz) calibra a 10
grupos = [([(4, 290.7), (6, 500.0)], 5), ([(9, 3472.0)], 10)]
for calib, n in grupos:
    k = []
    for m, f in calib:
        p, nc = periodo_px(m)
        k.append(f * p)          # f * periodo_px = px por segundo... constante de la base
        print(f"NewFile{m}: {f:8.1f} Hz, periodo {p:6.2f} px ({nc} cruces)")
    kk = float(np.mean(k))
    p, nc = periodo_px(n)
    print(f"NewFile{n}: periodo {p:6.2f} px ({nc} cruces) -> {kk / p:8.1f} Hz")
