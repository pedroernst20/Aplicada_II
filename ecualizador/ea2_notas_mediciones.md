# Ecualizador: qué medir (11/12)

**Antes de medir cualquier cosa:** unir las masas de la fuente, el generador y el osciloscopio en un punto de GND de la placa (TP8, TP9, TP11 o TP16). Si no, aparecen cuadradas y continuas falsas.

**Nunca medir resistencia con la placa alimentada:** los 40 a 150 MΩ de ayer no valen.

## Puntos de prueba

| Punto | Señal |
|---|---|
| TP1 / TP2 | Entrada del generador / masa |
| TP3 | VI, salida del buffer |
| TP4 / TP5 / TP6 | Graves / medios / agudos, después del filtro |
| TP19 / TP20 | VBO / VTO, después del pote (medios no tiene TP) |
| TP7 y TP15 | VEQ, la salida al TP4 |
| TP10 | Pico de VEQ que mira el comparador |
| TP12 / TP13 / TP14 | +15 V / GND / −15 V |
| J6 pines 5, 6, 7 | PA0, PA1, PA2 (los detectores) |
| J5 pin 8 | PB5, el botón |
| J5 pin 20 | PB12, el aviso de recorte |
| U4 pin 1 | Salida del comparador (OK) |

---

## Hoy: buscar las fallas

### 1. Cobre de arriba que pone en corto la Blue Pill (lo primero)
Sin alimentación, sin la Blue Pill y sin el OLED, con el multímetro en ohms.

1. Una punta en el cobre sobrante de arriba. La otra en cada punto de esta tabla:

   | Punto | Red | Ω |
   |---|---|---|
   | J5 pin 1 | +3.3VA | |
   | J6 pin 18 | +3V3 | |
   | TP13 | GND | |
   | TP12 | +15 V | |
   | TP14 | −15 V | |

2. Si alguno da casi 0 Ω, el puente está en una soldadura de arriba de esa red. Buscalo con lupa y cortalo con el cúter:
   - +3.3VA: R41 pata 1, D4 pata 1, D6 pata 1, el alambre de V11, J7 pin 2, J5 pin 1.
   - +3V3: J6 pin 18, D8 pata 1, R39 pata 1.
3. Cuando el cobre de arriba no tenga continuidad con nada, unilo a GND con un cable corto soldado, así deja de flotar.
4. Poné la Blue Pill y alimentá:
   - tienen que prender sus LEDs y el OLED;
   - sin señal, el LED de recorte tiene que quedar apagado.

### 2. Botón
Con la Blue Pill puesta y alimentada, medí J5 pin 8 (PB5) contra GND:
- con el botón suelto tiene que dar 3,3 V;
- apretado, 0 V.

Si suelto da menos de 3 V, resoldá R41 pata 1 (va arriba) y revisá el alambre de V11. El firmware con el arreglo del botón se graba otro día.

### 3. Oscilación de U3
Con señal, mirá TP6 (agudos) y TP7 (VEQ). Si vuelve la cuadrada:
1. apretá U3 en el zócalo;
2. si sigue, cambiá el zócalo.

### 4. Continua en U1
Sin señal, los pines 3 y 5 de U1 contra GND tienen que dar 0 V (daban +0,3 a 0,4 V). Si siguen así:
1. limpiá con alcohol isopropílico y un cepillo, secá bien y volvé a medir;
2. si sigue, cambiá el zócalo de U1.

### 5. Pulsos de los detectores
Con música, osciloscopio en el pin 14 de U2, U3 y U4. Si entre picos se va a −13 V:
1. probá un 1N4148 entre los pines 13 (ánodo) y 14 (cátodo) en uno solo;
2. fijate si bajan los crujidos.

### 6. Pitido con el TP4
Después del punto 1, conectá el TP4 con los potes al mínimo y escuchá. Si sigue el pitido, desoldá C203 del TP4 (el sospechoso de la oscilación de 2 MHz) y volvé a probar.

---

## Si todo anda: mediciones para el informe

**Condiciones de todas las mediciones:**
- Generador: senoidal de 0,5 V pico (1 V pico a pico) en TP1, masa en TP2.
- Potes al medio, salvo que se diga otra cosa.
- **Sin el TP4 conectado**, salvo en F.
- Guardá las capturas del osciloscopio en PNG.

### A. Respuesta con los potes al medio
Medí VEQ pico en TP7. La ganancia es VEQ / 0,5 V; se espera ≈ 2,07 (6,3 dB) en todas las frecuencias.

| f | VEQ pico | Ganancia | dB |
|---|---|---|---|
| 20 Hz | | | |
| 50 Hz | | | |
| 100 Hz | | | |
| 282 Hz | | | |
| 500 Hz | | | |
| 1 kHz | | | |
| 2 kHz | | | |
| 3,39 kHz | | | |
| 5 kHz | | | |
| 10 kHz | | | |
| 20 kHz | | | |

### B. Rango de cada pote
Cada pote al máximo y al mínimo, con los otros al medio. Los dB son contra la medición de A a la misma frecuencia.

| Banda | f | Máx. esperado | Máx. medido | Mín. esperado | Mín. medido |
|---|---|---|---|---|---|
| Graves | 50 Hz | +14,7 dB | | −13,8 dB | |
| Medios | 1 kHz | +13,9 dB | | −10,8 dB | |
| Agudos | 10 kHz | +14,1 dB | | −11,5 dB | |

### C. Detectores
Continua con el multímetro en J6 pines 5, 6 y 7, contra GND. Entre paréntesis, lo esperado.

| Tono | PA0 (graves) | PA1 (medios) | PA2 (agudos) |
|---|---|---|---|
| 100 Hz | (0,58 V) | (0,08 V) | (0,02 V) |
| 1 kHz | (0,05 V) | (0,60 V) | (0,05 V) |
| 8 kHz | (0,02 V) | (0,07 V) | (0,53 V) |
| Sin señal | (≈ 0) | (≈ 0) | (≈ 0) |

### D. Umbral del recorte
A 1 kHz:
1. Subí el generador despacio hasta que prenda el LED. Medí VEQ pico en TP7, o la continua en TP10. Se espera **1,10 V**.
2. Bajalo hasta que se apague. Se espera **0,98 V**.
3. J5 pin 20 (PB12) tiene que dar 0 V sin recorte y 3,3 V con recorte.

| | Esperado | Medido |
|---|---|---|
| Prende | 1,10 V | |
| Se apaga | 0,98 V | |

### E. Retardo del aviso (tiene que ser menor que 20 µs)
- Canal 1 en U4 pin 1, canal 2 en el pin B13 de la Blue Pill.
- Disparo en el flanco de bajada del canal 1.
- Medí cuánto tarda en subir el canal 2.
- Opcional: canal 2 en J5 pin 20 (PB12), para ver solo lo que tarda el transistor.

Medido: ______ µs

### F. Potencia con el TP4
Conectá J4 a J108, con una carga de 8 Ω de 5 W o más. A 1 kHz:
1. Subí el generador hasta justo antes de que recorte la salida: tiene que dar 4 V rms o más, que son 2 W.
2. Anotá con qué tensión de salida prende el LED: se espera unos 5,5 V pico (1,9 W).

| | Esperado | Medido |
|---|---|---|
| Vo rms máxima sin recorte | ≥ 4 V | |
| Vo pico cuando prende el LED | ≈ 5,5 V | |

### G. Telemetría
Adaptador USB-TTL en J8 (GND, TX, RX), a 115200. Guardá unos segundos en un archivo (en PuTTY: Logging).

Fijate que:
- `t_ms` suba de a 20;
- `fps` dé cerca de 40;
- `perdidos` quede en 0.

### H. Después de grabar el firmware nuevo
- **Botón:** 2 minutos sin tocarlo; no tiene que cambiar de vista solo.
- **Vista ajuste:** repetí B leyendo los dB en el OLED y comparalos con el osciloscopio.

### I. Fotos para el informe
- Placa armada, de arriba y de abajo.
- OLED en la vista de barras con música, y en la vista de ajuste.
- El banco armado: fuente, generador, osciloscopio, TP4 y parlante.

### J. Datos que faltan en el informe
- Quién hizo cada parte.
- Por qué se cambiaron R34/R35 por 68k/5k1.
