"""Actualiza en resultados_simulacion.md las cifras del detector de recorte con 68k/5k1.
Cada reemplazo tiene que aparecer exactamente una vez; conserva los CRLF."""
import sys

ruta = sys.argv[1]
with open(ruta, encoding="utf-8", newline="") as f:
    texto = f.read()

cambios = [
    ("1N4148, 220 nF // 1M; umbral 82k / 6k2 desde +15 V, 1M de realimentación | Umbral: 5,66 V pico en el parlante (2 W en 8 Ω) / 4,97 (ganancia del TP4) = 1,14 V pico |",
     "1N4148, 220 nF // 1M; umbral 68k / 5k1 desde +15 V (diseño: 82k / 6k2), 1M de realimentación | Umbral de diseño: 5,66 V pico en el parlante (2 W en 8 Ω) / 4,97 (ganancia del TP4) = 1,14 V pico. Con los valores de la placa: 1,10 V pico (1,9 W) |"),
    ("| Dispara con VEQ de | **1,14 V pico** → 5,67 V en el parlante = **2,01 W** |",
     "| Dispara con VEQ de | **1,10 V pico** → 5,49 V en el parlante = **1,89 W** |"),
    ("| Suelta con VEQ de | 0,97 V pico (1,46 W) |",
     "| Suelta con VEQ de | 0,98 V pico (1,48 W) |"),
    ("| Umbral sin recorte / con recorte | 1,126 V / 0,971 V |",
     "| Umbral sin recorte / con recorte | 1,105 V / 0,978 V |"),
    ("hasta que EXTI sube | **4,7 µs** (el anteproyecto",
     "hasta que EXTI sube | **6,9 µs** (el anteproyecto"),
    ("| Ráfaga de 5 ms: el LED queda prendido | **66 ms** (se ve) |",
     "| Ráfaga de 5 ms: el LED queda prendido | **67 ms** (se ve) |"),
    ("El umbral depende de los +15 V (divisor 82k / 6k2)",
     "El umbral depende de los +15 V (divisor 68k / 5k1)"),
    ("![Detector de recorte](figuras/recorte.png)",
     "Con R34 = 68k y R35 = 5k1, los valores que se pusieron en la placa (el diseño usaba 82k y 6k2).\r\n\r\n![Detector de recorte](figuras/recorte.png)"),
]
for viejo, nuevo in cambios:
    n = texto.count(viejo)
    if n != 1:
        sys.exit(f"'{viejo[:50]}...' aparece {n} veces")
    texto = texto.replace(viejo, nuevo)

with open(ruta, "w", encoding="utf-8", newline="") as f:
    f.write(texto)
print("ok:", len(cambios), "reemplazos")
