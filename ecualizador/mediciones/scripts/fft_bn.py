"""Capturas de FFT del Rigol en blanco y negro: persistencia en gris, ultimo barrido en negro, fondo blanco.
Uso: python -I fft_bn.py <entrada.bmp> <salida.png>"""
import sys
import numpy as np
from PIL import Image

a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float) / 255
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(axis=2), a.min(axis=2)
sat = mx - mn
lum = 0.299 * r + 0.587 * g + 0.114 * b
nube = (b > 0.25) & (b < 0.6) & (g < 0.1) & (r < 0.35)
trazo = (b > 0.8) & (g < 0.15) & (r > 0.3)
ch1 = (sat > 0.3) & (r > 0.4) & (g > 0.4) & (b < np.minimum(r, g) - 0.2)
ch2 = (sat > 0.3) & (g > 0.4) & (b > 0.4) & (r < np.minimum(g, b) - 0.2)
otro = (sat > 0.3) & ~ch1 & ~ch2 & ~nube & ~trazo
s = 1 - lum ** 1.6
s[ch2] = 1 - mx[ch2]
s[ch1] = 1 - 0.55 * mx[ch1]
s[otro] = 1 - 0.75 * mx[otro]
s[nube] = 0.74
s[trazo] = 0.0
img = Image.fromarray(np.clip(s * 255 + 0.5, 0, 255).astype(np.uint8), "L")
img = img.resize((img.width * 3, img.height * 3), Image.NEAREST)
img.save(sys.argv[2], optimize=True)
print("guardada", sys.argv[2])
