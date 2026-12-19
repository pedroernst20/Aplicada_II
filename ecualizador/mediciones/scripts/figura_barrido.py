"""Figura del barrido del 14/12: ganancia VEQ/TP1 medida contra la calculada con los valores
de la placa, con el potenciometro de la banda al medio y los otros dos al minimo.
Uso: python figura_barrido.py salida.png"""
import math
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

PI2 = 2 * math.pi
G_MIN = 22 / 122            # realce y corte: 22k + B100K + 22k
F_A = 1 / (PI2 * 120e3 * 4.7e-9)   # 282 Hz
F_T = 1 / (PI2 * 10e3 * 4.7e-9)    # 3,39 kHz


def veq(f, gb, gm, gt):
    s_a, s_t = 1j * f / F_A, 1j * f / F_T
    lp_a, hp_a = 1 / (1 + s_a) ** 2, s_a ** 2 / (1 + s_a) ** 2
    hp_b = s_t ** 2 / (1 + s_t) ** 2
    s = 1j * PI2 * f                       # MFB: R1 = R2 = 10k, R3 = 12k, C1 = 6n8, C2 = 2n7
    lp_b = 1 / (s * s * 10e3 * 12e3 * 6.8e-9 * 2.7e-9 + s * 2.7e-9 * (10e3 + 12e3 + 12e3) + 1)
    h_in = 100e3 / (110e3 + 1 / (s * 1e-6))  # R1 10k, C3 1u, R3 100k
    return 20 * np.log10(np.abs(2.2 * h_in * (gb * lp_a - gm * lp_b * hp_a + gt * hp_b)))


# (f [Hz], Vpp entrada, Vpp salida), capturas 0 a 13
MEDIDO = {
    "graves": [(20.08, 0.512, 1.12), (50.0, 0.512, 1.06), (100.0, 0.544, 1.04), (277.8, 0.528, 0.740)],
    "medios": [(290.7, 0.528, 0.720), (500.0, 0.528, 1.00), (1000.0, 0.552, 1.14), (2000.0, 0.552, 1.00)],
    "agudos": [(3472.0, 0.552, 0.700), (5000.0, 0.608, 1.08), (9901.0, 0.624, 0.740), (19690.0, 0.568, 0.328)],
}
RAYA, PUNTO = (0, (4, 1.6)), (0, (1, 1.2))
SERIES = {   # blanco y negro: estilo de linea, ancho, marcador, relleno, ganancias (graves, medios, agudos), rotulo
    "graves": ("-", 1.0, "o", "black", (1, G_MIN, G_MIN), "graves al medio"),
    "medios": (RAYA, 1.0, "s", "white", (G_MIN, 1, G_MIN), "medios al medio"),
    "agudos": (PUNTO, 1.2, "^", "0.6", (G_MIN, G_MIN, 1), "agudos al medio"),
}
TEXTO, TEXTO2, GRILLA = "black", "0.3", "0.86"

plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": TEXTO2, "axes.labelcolor": TEXTO,
                     "xtick.color": TEXTO2, "ytick.color": TEXTO2})
fig, ax = plt.subplots(figsize=(3.45, 2.55), dpi=300)
f = np.logspace(math.log10(15), math.log10(25e3), 600)

for clave, (estilo, ancho, marca, relleno, g, rotulo) in SERIES.items():
    ax.plot(f, veq(f, *g), color="black", lw=ancho, ls=estilo, zorder=2)
    pf = [p[0] for p in MEDIDO[clave]]
    pdb = [20 * math.log10(p[2] / p[1]) for p in MEDIDO[clave]]
    ax.plot(pf, pdb, ls="none", marker=marca, ms=4.4, mfc=relleno, mec="black", mew=0.8, zorder=3)
    ax.plot([], [], color="black", lw=ancho, ls=estilo, marker=marca, ms=4.4, mfc=relleno, mec="black",
            mew=0.8, label=rotulo)

# rotulos directos, en color de texto, junto a cada curva
for x, y, t in ((38, 8.2, "graves"), (1000, 8.2, "medios"), (11000, 8.2, "agudos")):
    ax.text(x, y, t, color=TEXTO, ha="center", va="center", fontsize=7)

ax.set_xscale("log")
ax.set_xlim(15, 25e3)
ax.set_ylim(-14, 10)
marcas = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
ax.xaxis.set_major_locator(FixedLocator(marcas))
ax.xaxis.set_major_formatter(FixedFormatter(["20", "50", "100", "200", "500", "1k", "2k", "5k", "10k", "20k"]))
ax.xaxis.set_minor_locator(NullLocator())
ax.set_yticks(range(-10, 11, 5))
ax.grid(True, color=GRILLA, lw=0.6)
ax.set_axisbelow(True)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.set_xlabel("Frecuencia [Hz]")
ax.set_ylabel("VEQ / entrada [dB]")
ax.legend(loc="lower right", fontsize=6.3, frameon=False, handletextpad=0.3, borderaxespad=0.2, ncol=2,
          columnspacing=0.8)
fig.tight_layout(pad=0.3)
fig.savefig(sys.argv[1])
print("guardada:", sys.argv[1])
