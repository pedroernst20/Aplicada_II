"""Figuras de simulacion del informe en blanco y negro, al tamano de una columna.
Lee los .raw que ya estan en sim/_corridas (no vuelve a simular) y usa las funciones de
correr_simulaciones.py sin tocar el repositorio.
Uso: python -I figuras_bn.py <carpeta sim> <carpeta de salida>"""
import importlib.util
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

SIM, SAL = sys.argv[1], sys.argv[2]
os.makedirs(SAL, exist_ok=True)
spec = importlib.util.spec_from_file_location("cs", os.path.join(SIM, "correr_simulaciones.py"))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)
RAW = os.path.join(SIM, "_corridas")

GRIS, GRIS_CLARO, GRILLA = "0.45", "0.72", "0.86"
RAYA, PUNTO = (0, (4, 1.6)), (0, (1, 1.2))
plt.rcParams.update({
    "font.size": 7.5, "axes.linewidth": 0.6, "axes.edgecolor": "0.3", "axes.labelcolor": "black",
    "xtick.color": "0.3", "ytick.color": "0.3", "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "legend.frameon": False, "legend.fontsize": 6.8, "savefig.dpi": 300,
})


def ejes(ax):
    ax.grid(True, color=GRILLA, lw=0.5)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)


def eje_frecuencia(ax):
    ax.set_xscale("log")
    ax.set_xlim(15, 25e3)
    marcas = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
    ax.xaxis.set_major_locator(FixedLocator(marcas))
    ax.xaxis.set_major_formatter(FixedFormatter(["20", "50", "100", "200", "500", "1k", "2k", "5k", "10k", "20k"]))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("Frecuencia [Hz]")


def guardar(fig, nombre):
    ruta = os.path.join(SAL, nombre)
    fig.savefig(ruta)
    plt.close(fig)
    print("guardada:", ruta)


# ---- respuesta con cada potenciometro en sus extremos
corr = cs.leer_raw(os.path.join(RAW, "eq_ac.raw"))
nombres = ["plano", "graves_max", "graves_min", "medios_max", "medios_min", "agudos_max", "agudos_min"]
cur = {n: (c["X"], cs.db(c["V(EQOUT)"])) for n, c in zip(nombres, corr)}
fig, ax = plt.subplots(figsize=(3.45, 2.55))
ax.plot(*cur["plano"], color=GRIS_CLARO, lw=2.6, zorder=1)
estilo = {"graves": ("-", 1.0), "medios": (RAYA, 1.0), "agudos": (PUNTO, 1.2)}
for banda, (ls, lw) in estilo.items():
    for ext in ("max", "min"):
        ax.plot(*cur[f"{banda}_{ext}"], color="black", ls=ls, lw=lw, zorder=2)
for x, t in ((40, "graves"), (1000, "medios"), (12000, "agudos")):
    ax.text(x, 22.3, t, ha="center", va="bottom", fontsize=7)
eje_frecuencia(ax)
ax.set_ylim(-13, 25)
ax.set_yticks(range(-10, 21, 5))
ax.set_ylabel("VEQ / entrada [dB]")
ejes(ax)
manos = [Line2D([], [], color=GRIS_CLARO, lw=2.6), Line2D([], [], color="black", lw=1.0),
         Line2D([], [], color="black", lw=1.0, ls=RAYA), Line2D([], [], color="black", lw=1.2, ls=PUNTO)]
ax.legend(manos, ["potes al medio", "graves", "medios", "agudos"], loc="lower center", ncol=2,
          handlelength=2.6, columnspacing=1.2, borderaxespad=0.15)
fig.tight_layout(pad=0.3)
guardar(fig, "eq_bode.png")

# ---- detectores de banda, potes al medio
c = cs.leer_raw(os.path.join(RAW, "eq_tran_bandas.raw"))[0]
t = c["X"]
fig, ax = plt.subplots(figsize=(3.45, 2.05))
for x in (0.25, 0.5, 0.75):
    ax.axvline(x, color=GRILLA, lw=0.7, zorder=0)
ax.plot(t, c["V(ADC_B)"], color="black", lw=0.8, zorder=3)
ax.plot(t, c["V(ADC_M)"], color="black", lw=0.9, ls=RAYA, zorder=3)
ax.plot(t, c["V(ADC_T)"], color=GRIS, lw=1.4, zorder=2)
for x, txt in ((0.125, "100 Hz"), (0.375, "1 kHz"), (0.625, "8 kHz"), (0.875, "silencio")):
    ax.text(x, 0.86, txt, ha="center", va="center", fontsize=7)
for x, txt in ((0.125, "PA0, graves"), (0.375, "PA1, medios"), (0.625, "PA2, agudos")):
    ax.text(x, 0.70, txt, ha="center", va="center", fontsize=6.8)
ax.set_xlim(0, 1)
ax.set_ylim(-0.03, 0.95)
ax.set_xlabel("Tiempo [s]")
ax.set_ylabel("Tensión al ADC [V]")
ax.grid(True, axis="y", color=GRILLA, lw=0.5)
ax.set_axisbelow(True)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
manos = [Line2D([], [], color="black", lw=0.8), Line2D([], [], color="black", lw=0.9, ls=RAYA),
         Line2D([], [], color=GRIS, lw=1.4)]
ax.legend(manos, ["PA0", "PA1", "PA2"], loc="upper right", ncol=1, handlelength=2.2,
          bbox_to_anchor=(1.0, 0.82))
fig.tight_layout(pad=0.3)
guardar(fig, "bandas_centro.png")

# ---- detector de recorte
c = cs.leer_raw(os.path.join(RAW, "eq_tran_recorte.raw"))[0]
t = c["X"]
fig, axs = plt.subplots(3, 1, figsize=(3.45, 3.35), sharex=True, gridspec_kw={"height_ratios": [1.7, 1, 1]})
a = axs[0]
a.plot(t, c["V(VEQ)"], color=GRIS_CLARO, lw=0.3, rasterized=True, zorder=1)
a.plot(t, c["V(CC)"], color="black", lw=1.0, zorder=3)
a.plot(t, c["V(REF)"], color="black", lw=1.0, ls=RAYA, zorder=3)
a.set_ylim(-1.6, 1.6)
a.set_ylabel("[V]")
manos = [Line2D([], [], color=GRIS_CLARO, lw=3), Line2D([], [], color="black", lw=1.0),
         Line2D([], [], color="black", lw=1.0, ls=RAYA)]
a.legend(manos, ["VEQ", "CC, pico retenido", "REF, umbral"], loc="lower left", ncol=3,
         bbox_to_anchor=(-0.02, 1.0), handlelength=2.0, columnspacing=0.9, borderaxespad=0.1)
axs[1].plot(t, c["V(EXTI)"], color="black", lw=0.9)
axs[1].set_ylabel("PB12 [V]")
axs[2].plot(t, 1e3 * np.abs(c["I(DLED)"]), color="black", lw=0.9)
axs[2].set_ylabel("LED [mA]")
axs[2].set_xlabel("Tiempo [s]")
axs[2].set_xlim(0, 1)
for a in axs:
    ejes(a)
fig.tight_layout(pad=0.3, h_pad=0.4)
guardar(fig, "recorte.png")
