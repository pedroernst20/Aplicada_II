# Soporte impreso de la placa del ecualizador

Base para la placa del ecualizador (178 × 105 mm). Deja los pads de cocodrilo libres y tiene una bandeja trasera con ganchos para los cables y un atril para el OLED, que va conectado con cables dupont.

## Archivos

| Archivo | Qué es |
| :--- | :--- |
| `ea2_modelo_soporte_ecu.scad` | Modelo paramétrico (OpenSCAD). Elegir `pieza` y exportar. |
| `ea2_modelo_soporte_ecu_base.stl` | Base con columnas, apoyos, bandeja, ganchos y atril. |
| `ea2_modelo_soporte_ecu_pernos.stl` | 6 pernos (4 + 2 de repuesto). |
| `ea2_modelo_soporte_ecu_vista.png` | Vista de armado con la placa y los cocodrilos fantasma. |

La pieza de prueba de los pernos está en `tp4/soporte_3d/ea2_modelo_soporte_prueba_pernos.stl`. Los pernos y las columnas son iguales a los del TP4.

Cada pieza está también en `.step`, con el mismo nombre, para quien imprime. `ecualizador/soporte_3d/ea2_modelo_soportes_todo.step` tiene todas las piezas juntas, y `ecualizador/soporte_3d/ea2_guia_impresion_soportes.md` explica cómo imprimirlas.

## Criterio: cocodrilos primero

Los cables rojos de ±15 V que vienen del TP4 van soldados en TP12 (+15 V) y TP14 (−15 V). Si se mide con cocodrilo, va encima del cable. El soporte deja lugar de sobra en todos los pads:

- **Altura:** la placa queda a 20 mm de la mesa.
- **Escotes de atrás:** debajo de TP12, TP13 y TP14 la base tiene un solo escote, del pad más 8 mm para cada lado y hacia adentro, que sigue hacia afuera del borde. Del lado de H1 el margen es de 2,7 mm, para dejar el brazo que une esa columna con la base.
- **Escote de la izquierda:** TP1 y TP2 comparten otro escote. Llega hasta 1 mm del borde de adelante de TP2, para dejar lugar a la columna H3.
- **Bandeja:** arranca en x = 75, a 16 mm de TP13, y los ganchos quedan todavía más lejos.
- **Cocodrilos fantasma** (en rojo en la vista):
  - uno muerde de costado: mandíbula de 10 mm sobre el pad y cuerpo de 16 mm que sale 50 mm afuera del borde;
  - otro cuelga del borde hasta la mesa.

  El modelo se verifica para que ninguna parte del soporte entre ahí.
- **Cabezas de los pernos:** quedan giradas para no apuntar hacia un pad.

## Otras decisiones

- **Fijación:** 4 columnas con perno impreso en H1–H4. H1 y H3 son más finas (radio de 2,75 mm) porque TP14 y TP2 están cerca.
- **Apoyos sin perno**, 0,3 mm más bajos que las columnas:
  - S1 en la esquina del USB.
  - S2 detrás del pulsador MODO.
  - 4 en el borde de los potes (x = 47, 79, 117 y 155).
  - 3 cerca de U1, U3 y U4.
- **Ganchos para cables:**
  - 5 ganchos en U a 6 mm del borde trasero, en x = 84, 92, 146, 158 y 170.
  - Por dentro miden 6 mm y las uñas dejan 3,6 mm de abertura. Los cables dupont se meten de a uno, apretando hacia abajo.
- **Atril del OLED:**
  - Está detrás de J7, inclinado 60°, con el borde de abajo del módulo a 33 mm de la mesa. Así se ve por encima de los cables enchufados en J7.
  - El módulo apoya los costados sobre dos rieles y el borde de abajo sobre una repisa.
  - El centro queda abierto (22 mm entre rieles) para los conectores.
- **Jack J3:** está sobre su huella, unido con el cable gris. Conviene un punto de silicona caliente.

## Pendiente antes de imprimir

- **Módulo OLED:** el modelo supone 27,3 × 27,8 mm. Los pines tienen que salir hacia atrás del módulo.
- **Cables de la reparación debajo de los potes:** si no van rectos de pad a pad, fijate que ningún apoyo del frente los aplaste.

## Impresión

- **Base:** apoyada plana como sale del STL, sin soportes. El atril y las uñas de los ganchos no tienen voladizos de más de 45°. PLA o PETG, capa de 0,2 mm, 3 perímetros y 15–20 % de relleno.
- **Pernos:** acostados como salen del STL. Primero calibrá el calce con la pieza de prueba del TP4.
