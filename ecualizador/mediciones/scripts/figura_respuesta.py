"""Respuesta del 15/12 con los potenciometros en 0 dB (U3 nuevo): ganancia VEQ/TP1 medida contra la
calculada con las tres bandas en ganancia 1. Uso: python figura_respuesta.py salida.png"""
import math
import sys
import importlib.util

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

PI2 = 2 * math.pi
F_A = 1 / (PI2 * 120e3 * 4.7e-9)
F_T = 1 / (PI2 * 10e3 * 4.7e-9)


def veq(f):
    s_a, s_t = 1j * f / F_A, 1j * f / F_T
    lp_a, hp_a = 1 / (1 + s_a) ** 2, s_a ** 2 / (1 + s_a) ** 2
    hp_b = s_t ** 2 / (1 + s_t) ** 2
    s = 1j * PI2 * f
    lp_b = 1 / (s * s * 10e3 * 12e3 * 6.8e-9 * 2.7e-9 + s * 2.7e-9 * (10e3 + 12e3 + 12e3) + 1)
    h_in = 100e3 / (110e3 + 1 / (s * 1e-6))
    return 20 * np.log10(np.abs(2.2 * h_in * (lp_a - lp_b * hp_a + hp_b)))


AJUSTE = [(50.0, 1.08, 2.12), (1000.0, 1.08, 2.08), (15060.0, 1.16, 2.28)]          # capturas 32, 33, 43
CONTROL = [(200.0, 1.08, 2.12), (500.0, 1.08, 2.12), (2976.0, 1.12, 2.44), (5051.0, 1.12, 2.40),
           (19840.0, 1.16, 2.36)]                                                   # capturas 35, 36, 41, 42, 44
TEXTO, TEXTO2, GRILLA = "black", "0.3", "0.86"
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": TEXTO2, "axes.labelcolor": TEXTO,
                     "xtick.color": TEXTO2, "ytick.color": TEXTO2})
fig, ax = plt.subplots(figsize=(3.45, 2.1), dpi=300)
f = np.logspace(math.log10(15), math.log10(25e3), 600)
ax.plot(f, veq(f), color="black", lw=1.0, label="calculada")
db = lambda p: 20 * math.log10(p[2] / p[1])
ax.plot([p[0] for p in AJUSTE], [db(p) for p in AJUSTE], ls="none", marker="o", ms=4.6, mfc="white",
        mec="black", mew=0.9, label="ajuste de 0 dB")
ax.plot([p[0] for p in CONTROL], [db(p) for p in CONTROL], ls="none", marker="s", ms=4.0, mfc="black",
        mec="black", label="medida")
ax.set_xscale("log")
ax.set_xlim(15, 25e3)
ax.set_ylim(4, 8)
marcas = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
ax.xaxis.set_major_locator(FixedLocator(marcas))
ax.xaxis.set_major_formatter(FixedFormatter(["20", "50", "100", "200", "500", "1k", "2k", "5k", "10k", "20k"]))
ax.xaxis.set_minor_locator(NullLocator())
ax.set_yticks([4, 5, 6, 7, 8])
ax.grid(True, color=GRILLA, lw=0.6)
ax.set_axisbelow(True)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.set_xlabel("Frecuencia [Hz]")
ax.set_ylabel("VEQ / entrada [dB]")
ax.legend(loc="lower center", fontsize=6.5, frameon=False, ncol=3, handletextpad=0.3, columnspacing=1.0)
fig.tight_layout(pad=0.3)
fig.savefig(sys.argv[1])
for p in AJUSTE + CONTROL:
    print(p[0], round(db(p), 2), round(float(veq(np.array([p[0]]))[0]), 2))
