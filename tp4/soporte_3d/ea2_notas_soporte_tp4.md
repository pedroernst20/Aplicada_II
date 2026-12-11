# Soporte impreso de la placa del TP4

Base para apoyar el amplificador (122 × 68 mm) en la mesa con los pads de cocodrilo libres por todos lados y el disipador nuevo sostenido.

## Archivos

| Archivo | Qué es |
| :--- | :--- |
| `ea2_modelo_soporte_tp4.scad` | Modelo paramétrico (OpenSCAD). Elegir `pieza` y exportar. |
| `ea2_modelo_soporte_tp4_base.stl` | Base con columnas y apoyos. |
| `ea2_modelo_soporte_tp4_pernos.stl` | 6 pernos (4 + 2 de repuesto). |
| `ea2_modelo_soporte_prueba_pernos.stl` | Pieza de prueba para calibrar el calce de los pernos. Sirve también para el ecualizador. |
| `ea2_modelo_soporte_tp4_vista.png` | Vista de armado con la placa y los cocodrilos fantasma. |

Cada pieza está también en `.step`, con el mismo nombre, para quien imprime. `ecualizador/soporte_3d/ea2_modelo_soportes_todo.step` tiene todas las piezas juntas, y `ecualizador/soporte_3d/ea2_guia_impresion_soportes.md` explica cómo imprimirlas.

## Criterio: cocodrilos primero

Los cables rojos de ±15 V al ecualizador van soldados en TP201 (+15 V) y TP203 (−15 V). La fuente también se conecta ahí con cocodrilos, así que en esos pads va el cocodrilo encima del cable. Por eso el soporte deja lugar de sobra en todos los pads:

- **Altura:** la placa queda a 20 mm de la mesa. Debajo entra la mandíbula de abajo del cocodrilo y caben los dedos.
- **Escotes:** debajo de cada pad la base tiene un escote del pad más 8 mm para cada lado y hacia adentro, que sigue hacia afuera del borde. TP201–TP203 comparten uno solo a lo largo del frente, igual que TP206 y TP207 a la izquierda. El de TP201 tiene 3 mm del lado derecho, para dejar el puente a la columna H204.
- **Cocodrilos fantasma** (en rojo en la vista):
  - uno muerde de costado: mandíbula de 10 mm de ancho sobre el pad y cuerpo de 16 mm que sale 50 mm afuera del borde;
  - otro cuelga del borde hasta la mesa.

  El modelo se verifica para que ninguna parte del soporte entre ahí.
- **Cabezas de los pernos:** quedan giradas para no apuntar hacia un pad.

## Otras decisiones

- **Fijación:** 4 columnas en H201–H204, cada una con un perno impreso que pasa por el agujero de 3,2 mm de la placa y entra a presión en la columna.
- **Apoyos:** 2 apoyos sin perno, en (66; 45,5) y (100; 35,5). Quedan 0,3 mm más bajos que las columnas.
- **Disipador nuevo:** sale unos 30 mm detrás de la placa, entre x = 33 y 126 según las fotos. Sin la mesa, la placa se vuelca hacia atrás. La base sigue 34 mm por debajo del disipador, así que el conjunto no se vuelca aunque el disipador no apoye en nada.
- **Jack J201:** está sobre su huella, unido con el cable gris, así que ya no lleva plataforma aparte. Conviene pegarlo con un punto de silicona caliente para que no se mueva al enchufar.

## Pendiente antes de imprimir

- **Apoyo debajo del disipador:** el modelo tiene dos tacos que lo sostienen y descargan las patas de los TO-220, pero están apagados (`soporte_disipador = false`). Para prenderlos hace falta medir, con la placa a 20 mm, a qué altura de la mesa queda la cara de abajo del disipador. Ese valor va en `disipador_z`. También conviene confirmar desde dónde hasta dónde va (`disipador_x`) y cuánto sale detrás de la placa (`disipador_prof`).

## Impresión

1. **Pieza de prueba primero.** El bloque tiene agujeros de 2,8, 3,0 y 3,2 mm. El agujero donde el perno entra apretado a mano sin romperse es el valor de `agujero_columna` (ahora está en 3,0). Si el perno no pasa por el agujero de la placa, bajá `perno_d` (ahora 2,9). Usá el mismo valor en el modelo del ecualizador.
2. **Base:** apoyada plana como sale del STL, sin soportes. PLA o PETG, capa de 0,2 mm, 3 perímetros y 20 % de relleno.
3. **Pernos:** acostados como salen del STL, sin soportes.
