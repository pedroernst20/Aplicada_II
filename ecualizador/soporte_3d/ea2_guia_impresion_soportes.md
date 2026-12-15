# Impresión de los soportes de las placas (EA2)

Son dos bases que levantan dos placas electrónicas 20 mm de la mesa, más pernos que las sujetan. Todo está en mm, escala 1:1. Cada pieza está en `.step` y en `.stl`.

## Piezas

| Pieza | Archivo | Cant. | Tamaño |
| :--- | :--- | :--- | :--- |
| Pieza de prueba (imprimir primero) | `tp4/soporte_3d/ea2_modelo_soporte_prueba_pernos` | 1 | 36 × 30 × 10 mm |
| Base del amplificador (TP4) | `tp4/soporte_3d/ea2_modelo_soporte_tp4_base` | 1 | 129 × 103 × 20 mm |
| Base del ecualizador | `ecualizador/soporte_3d/ea2_modelo_soporte_ecu_base` | 1 | 179 × 139 × 59 mm |
| Pernos | `ea2_modelo_soporte_tp4_pernos` y `ea2_modelo_soporte_ecu_pernos` | 6 + 6 | 11 × 57 × 2,4 mm cada tanda |

`ecualizador/soporte_3d/ea2_modelo_soportes_todo.step` tiene todas las piezas juntas, una al lado de la otra. En el slicer hay que separarlas ("dividir en objetos"): las dos bases no entran juntas en una cama. La base del ecualizador sola necesita una cama de 180 × 140 mm como mínimo.

## Configuración

- **Orientación:** como vienen. Las bases van apoyadas planas sobre su cara de abajo y los pernos acostados, que ya vienen aplanados de un lado para eso. No hay que rotar nada.
- **Sin soportes:** ninguna pieza los necesita. El atril de la base del ecualizador y las uñas de los ganchos tienen voladizos de 45° como máximo. Conviene apagar los soportes automáticos.
- **Material:** PLA anda bien. Si hay PETG, mejor: la base del TP4 queda debajo de un disipador que llega a unos 50 °C, aunque no lo toca.
- **Bases:** capa de 0,2 mm, 3 perímetros (las columnas son finas, de 20 mm de alto y con un agujero de 3 mm adentro) y 20 % de relleno.
- **Pernos:** son chicos. Van con 100 % de relleno, a velocidad baja y con brim si no se pegan bien.

## Calce de los pernos (lo importante)

El perno pasa por el agujero de 3,2 mm de la placa y entra a presión en un agujero de 3,0 mm en la columna. Como los agujeros impresos suelen salir más chicos, primero hay que imprimir la pieza de prueba: un bloque con tres agujeros grabados de 2,8, 3,0 y 3,2 mm y un perno.

Hay que probar el perno en el agujero de 3,0. Tiene que entrar apretado a mano, sin romperse:

- **Si entra apretado:** se imprime todo como está.
- **Si no entra:** en el slicer, "X-Y hole compensation" en +0,1 mm (Orca/Bambu) para las bases. Si no, después de imprimir se pasa a mano una mecha de 3 mm por el agujero de cada columna.
- **Si entra flojo:** compensación en −0,1 mm. Si no, después una gota de cianoacrilato al armar.

Si el perno ni siquiera pasa por el agujero de 3,2, hay que avisar antes de imprimir los pernos.
