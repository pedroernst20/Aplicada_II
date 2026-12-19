import sys, statistics as st

ruta = sys.argv[1]
filas, malas = [], 0
for linea in open(ruta, encoding="ascii", errors="replace"):
    linea = linea.strip()
    if not linea or linea.startswith("#"):
        continue
    campos = linea.split(",")
    if len(campos) != 15:
        malas += 1
        continue
    try:
        filas.append([int(c) for c in campos])
    except ValueError:
        malas += 1

print(f"lineas validas: {len(filas)}  malformadas: {malas}")
t = [f[0] for f in filas]
dt = [b - a for a, b in zip(t, t[1:])]
cuenta = {}
for d in dt:
    cuenta[d] = cuenta.get(d, 0) + 1
print(f"duracion: {(t[-1] - t[0]) / 1000:.2f} s  pasos de t_ms: {dict(sorted(cuenta.items()))}")
print(f"lineas por segundo: {len(filas) / ((t[-1] - t[0]) / 1000):.1f}")

nombres = ["t_ms", "graves_mV", "medios_mV", "agudos_mV", "graves_dB", "medios_dB", "agudos_dB",
           "pico_g", "pico_m", "pico_a", "clip", "vista", "fps", "recortes", "perdidos"]
for i in range(1, 15):
    col = [f[i] for f in filas]
    print(f"{nombres[i]:>10}: min {min(col):6d}  max {max(col):6d}  media {st.mean(col):8.1f}  desvio {st.pstdev(col):7.1f}")
