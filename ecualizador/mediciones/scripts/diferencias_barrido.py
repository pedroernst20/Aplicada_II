import importlib.util, math, sys, io, contextlib
spec = importlib.util.spec_from_file_location("fb", sys.argv[1])
fb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], "/dev/null"]
with contextlib.redirect_stdout(io.StringIO()):
    try:
        spec.loader.exec_module(fb)
    except Exception:
        pass
for clave, (c, m, g, r) in fb.SERIES.items():
    for f, vi, vo in fb.MEDIDO[clave]:
        med = 20 * math.log10(vo / vi)
        cal = float(fb.veq(f, *g))
        print(f"{clave:7s} {f:9.1f} Hz  medido {med:+6.2f}  calculado {cal:+6.2f}  dif {med - cal:+6.2f}")
print("1 kHz, los tres al medio:", round(10 ** (float(fb.veq(1000.0, 1, 1, 1)) / 20), 3))
