"""Ganancia VEQ/TP1 esperada del ecualizador para cada posicion de los potes, con los
valores de la placa, y comparacion con el barrido del 14/12 (capturas 0 a 13)."""
import cmath
import math

PI2 = 2 * math.pi
G = {"max": 122 / 22, "medio": 1.0, "min": 22 / 122}   # realce/corte 22k + B100K + 22k


def sk_lp(f, f0):            # Sallen-Key seguidor, componentes iguales: Q = 0,5
    s = 1j * f / f0
    return 1 / (1 + s) ** 2


def sk_hp(f, f0):
    s = 1j * f / f0
    return s * s / (1 + s) ** 2


def mfb_lp(f):               # R1 = R2 = 10k, R3 = 12k, C1 = 6n8, C2 = 2n7 (sin el signo)
    w = PI2 * f
    r1, r2, r3, c1, c2 = 10e3, 10e3, 12e3, 6.8e-9, 2.7e-9
    s = 1j * w
    return (r2 / r1) / (s * s * r2 * r3 * c1 * c2 + s * c2 * (r2 + r3 + r2 * r3 / r1) + 1)


def h_in(f):                 # R1 10k en serie, C3 1u, R3 100k a masa
    zc = 1 / (1j * PI2 * f * 1e-6)
    return 100e3 / (10e3 + zc + 100e3)


F_A = 1 / (PI2 * 120e3 * 4.7e-9)      # 282 Hz
F_T = 1 / (PI2 * 10e3 * 4.7e-9)       # 3,39 kHz


def veq(f, gb, gm, gt):
    vi = h_in(f)
    lp_a, hp_a = sk_lp(f, F_A), sk_hp(f, F_A)
    lp_b, hp_b = mfb_lp(f), sk_hp(f, F_T)
    # VBO = -Gb LPa VI ; VM = -LPb HPa VI ; VMO = -Gm VM ; VTO = -Gt HPb VI ; VEQ = -2,2 (VBO + VMO + VTO)
    return 2.2 * vi * (gb * lp_a - gm * lp_b * hp_a + gt * hp_b)


def db(x):
    return 20 * math.log10(abs(x))


print(f"f cruce graves/medios {F_A:.1f} Hz, medios/agudos {F_T:.0f} Hz")
print("Plana (los tres al medio):", ", ".join(f"{f:g} Hz {db(veq(f, 1, 1, 1)):+.2f} dB" for f in (20, 100, 282, 1000, 3390, 10000, 20000)))

# (captura, f, Vpp entrada, Vpp salida)
medido = [(0, 20.08, 0.512, 1.12), (1, 50.0, 0.512, 1.06), (2, 100.0, 0.544, 1.04), (3, 277.8, 0.528, 0.740),
          (4, 290.7, 0.528, 0.720), (5, 290.7, 0.536, 0.220), (6, 500.0, 0.528, 1.00), (7, 1000.0, 0.552, 1.14),
          (8, 2000.0, 0.552, 1.00), (9, 3472.0, 0.552, 0.700), (10, 3472.0, 0.552, 0.160), (11, 5000.0, 0.608, 1.08),
          (12, 9901.0, 0.624, 0.740), (13, 19690.0, 0.568, 0.328)]

configs = {
    "graves al medio": (1, G["min"], G["min"]),
    "medios al medio": (G["min"], 1, G["min"]),
    "agudos al medio": (G["min"], G["min"], 1),
    "los tres al minimo": (G["min"], G["min"], G["min"]),
    "los tres al medio": (1, 1, 1),
}
print()
print("cap      f [Hz]  medido [dB] | " + " | ".join(f"{k:>18}" for k in configs))
for n, f, vin, vout in medido:
    med = db(vout / vin)
    fila = " | ".join(f"{db(veq(f, *c)):+18.1f}" for c in configs.values())
    print(f"{n:3d} {f:10.1f} {med:+11.1f}  | {fila}")
