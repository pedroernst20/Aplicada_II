"""Vuelve a correr solo las dos simulaciones del detector de recorte (eq_tran_recorte y
eq_tran_histeresis) con lo que diga eq_detectores.inc, y actualiza esas dos entradas de
resultados.json sin tocar el resto. Regenera figuras/recorte.png."""
import importlib.util
import json
import os

SIM = r"C:\Users\valen\Documents\Valen\Facultad\4to\electronica_aplicada_2\practico\tps\ecualizador\sim"

spec = importlib.util.spec_from_file_location("correr_simulaciones", os.path.join(SIM, "correr_simulaciones.py"))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)

ruta_json = os.path.join(SIM, "resultados.json")
with open(ruta_json, encoding="utf-8") as f:
    previo = json.load(f)

cs.R.clear()
cs.R.update(previo)
os.makedirs(cs.FIGURAS, exist_ok=True)
print("Simulando el detector de recorte...")
cs.tran_recorte()
cs.tran_histeresis()

with open(ruta_json, "w", encoding="utf-8") as f:
    json.dump(cs.R, f, indent=2, ensure_ascii=False)

for clave in ("recorte", "histeresis"):
    print(f"\n{clave}:")
    for k, v in cs.R[clave].items():
        print(f"  {k:32s} antes {previo[clave].get(k)!s:>8}   ahora {v}")
