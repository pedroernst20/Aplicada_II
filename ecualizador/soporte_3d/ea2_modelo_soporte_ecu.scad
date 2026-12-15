// Soporte impreso para la placa del ecualizador (178 x 105 mm).
//
// Las posiciones de la placa están en mm como en KiCad: origen en la esquina de
// arriba a la izquierda del contorno, y hacia abajo = hacia el frente (donde
// están los potes). k() las pasa al modelo, donde Y crece hacia atrás.
// Una y negativa es detrás del borde trasero de la placa: ahí va la bandeja
// de cables con los ganchos y el atril del OLED.
//
// Criterio: dejar lugar de sobra para los cocodrilos. Debajo de cada pad la
// base tiene un escote del pad más 8 mm para cada lado y hacia adentro, y nada
// del soporte entra en el lugar de un cocodrilo (ver cocodrilos()). En TP12 y
// TP14 además van soldados los cables de ±15 V que vienen del TP4.
//
// Uso: abrir en OpenSCAD, elegir "pieza", F6 y Exportar como STL.
//   base   -> la base con columnas, apoyos, bandeja, ganchos y atril
//   pernos -> 6 pernos acostados (4 + 2 de repuesto)
//   todo   -> vista de armado con la placa y los cocodrilos fantasma
// La pieza de prueba para calibrar los pernos está en el modelo del TP4
// (practico/tps/tp4/soporte_3d): los pernos y las columnas son iguales.

/* [Pieza] */
pieza = "todo"; // [todo, base, pernos]
mostrar_placa = true;
mostrar_cocodrilos = true;

/* [Alturas] */
espesor_base = 3;
altura_placa = 20;      // de la mesa a la cara inferior de la placa
espesor_pcb = 1.6;
holgura_apoyo = 0.3;    // los apoyos sin perno quedan esta medida más bajos

/* [Pernos] */
agujero_columna = 3.0;  // ajustar con la pieza de prueba del TP4
perno_d = 2.9;          // la placa tiene agujeros de 3,2 mm
perno_prof = 8;         // cuánto entra el perno en la columna
cabeza_largo = 7;       // la cabeza es una barra que apoya sobre la placa
cabeza_alto = 1.8;
plano_perno = 2.4;      // el perno se imprime acostado y aplanado a este espesor

/* [Cocodrilos] */
margen_coco = 8;        // escote alrededor de cada pad, para cada lado y hacia adentro
coco_ancho_adentro = 10;  // ancho de la mandíbula sobre la placa
coco_ancho_afuera = 16;   // ancho del cuerpo con el capuchón, fuera de la placa
coco_largo = 50;          // cuánto sale el cocodrilo fuera del borde

/* [Bandeja y OLED] */
bandeja_x = [75, 178];  // la bandeja empieza lejos de los cocodrilos de atrás
bandeja_fondo = 32;     // cuánto sale detrás de la placa
ganchos_x = [84, 92, 146, 158, 170];
ganchos_y = -6;         // fila de ganchos, detrás del borde trasero
oled = true;
oled_x = 117.5;         // centro del módulo (detrás de J7)
oled_y = -12;           // línea donde apoya el borde de abajo del módulo
oled_z = 33;            // altura del borde de abajo del módulo sobre la mesa
oled_ang = 60;          // inclinación de la pantalla respecto de la mesa
oled_ancho = 27.3;      // módulo OLED 0,96" I2C
oled_alto = 27.8;

$fn = 48;

// ---------------- datos de la placa (ecualizador.kicad_pcb) ----------------
W = 178;
H = 105;
function k(p) = [p[0], H - p[1]];

// agujeros M3, radio de columna y giro de la cabeza del perno (0: a lo largo
// de y, 90: a lo largo de x), para que la cabeza no quede hacia un pad.
// H1 H2 H3 H4. H1 y H3 van más finas porque TP14 y TP2 están cerca.
agujeros = [[4, 4], [52.07, 25.40], [4, 101.5], [174, 101.5]];
r_columna = [2.75, 3.5, 2.75, 3.5];
giro_cabeza = [0, 0, 90, 0];

// apoyos sin perno [x, y, radio], en lugares sin pads, vías ni cables de la
// reparación de los potes cerca:
apoyos = [
    [172.5, 3.5, 3],    // esquina sin agujero, al lado del USB de la Blue Pill
    [94.7, 4.0, 3],     // detrás del pulsador MODO
    [47, 101.5, 3],     // borde de los potes
    [79, 101.5, 3],
    [117, 101.5, 3],
    [155, 101.5, 3],    // entre RV3 y H4
    [36, 40, 3],        // cerca de U1
    [143, 41.5, 3],     // cerca de U4
    [107, 69, 2.5],     // entre U3 y los potes
];

// pads de cocodrilo [x0, x1, y0, y1, borde]; borde 0: izquierdo (x = 0),
// 1: derecho (x = W), 2: trasero (y = 0), 3: delantero (y = H)
pads = [
    [9.7, 15.7, 1.1, 9.1, 2],     // TP14 -15V (va el cable del TP4)
    [30, 36, 1.1, 9.1, 2],        // TP12 +15V (va el cable del TP4)
    [52.9, 58.9, 1.1, 9.1, 2],    // TP13 GND
    [1, 7, 72.2, 80.2, 0],        // TP1 GEN
    [1, 7, 88.7, 96.7, 0],        // TP2 GEN_GND
];

// ---------------- geometría ----------------
module rect_k(x0, x1, y0, y1) {
    translate([x0, H - y1]) square([x1 - x0, y1 - y0]);
}

// escote de un pad: el pad más el margen para cada lado y hacia adentro, y
// hasta bien afuera del borde. ma y mb son los márgenes de costado (lado de
// coordenada menor y mayor), para achicarlos donde hay una columna.
module escote(p, ma = margen_coco, mb = margen_coco, m = margen_coco) {
    b = p[4];
    if (b == 0) rect_k(-60, p[1] + m, p[2] - ma, p[3] + mb);
    if (b == 1) rect_k(p[0] - m, W + 60, p[2] - ma, p[3] + mb);
    if (b == 2) rect_k(p[0] - ma, p[1] + mb, -60, p[3] + m);
    if (b == 3) rect_k(p[0] - ma, p[1] + mb, p[2] - m, H + 60);
}

module escotes() {
    escote(pads[0], ma = 2.7);   // TP14: deja el brazo que lleva a la columna H1
    escote(pads[1], mb = 9);     // se pisa con el de TP13, sin tira suelta en el medio
    escote(pads[2]);
    escote(pads[3]);
    escote(pads[4], mb = 1);     // TP2: deja el borde de adelante para la columna H3
}

module contorno() {
    // redondea esquinas de afuera (2 mm) y rincones de adentro (1,5 mm)
    offset(r = 2) offset(delta = -2) offset(r = -1.5) offset(delta = 1.5)
    union() {
        difference() {
            union() {
                rect_k(0, W, 0, H);
                rect_k(bandeja_x[0], bandeja_x[1], -bandeja_fondo, 0.5);
            }
            escotes();
        }
        for (i = [0 : len(agujeros) - 1])
            translate(k(agujeros[i])) circle(r = r_columna[i] + 1);
        for (a = apoyos) translate(k(a)) circle(r = a[2] + 2);
    }
}

module columna(r) {
    difference() {
        union() {
            cylinder(r = r, h = altura_placa);
            translate([0, 0, espesor_base]) cylinder(r1 = r + 1, r2 = r, h = 2);
        }
        translate([0, 0, altura_placa - perno_prof - 1]) cylinder(d = agujero_columna, h = perno_prof + 2);
        translate([0, 0, altura_placa - 0.5]) cylinder(d1 = agujero_columna, d2 = agujero_columna + 1, h = 0.51);
    }
}

module apoyo(r) {
    cylinder(r = r, h = altura_placa - holgura_apoyo);
    translate([0, 0, espesor_base]) cylinder(r1 = r + 1.5, r2 = r, h = 2);
}

// gancho para cables que corren a lo largo de X: dos paredes con uñas arriba.
// Se aprietan los cables hacia abajo entre las uñas (abertura de 3,6 mm).
module gancho_2d() {
    for (s = [-1, 1]) scale([s, 1])
        polygon([[3, 0], [4.6, 0], [4.6, 10], [1.8, 10], [1.8, 9.2], [3, 8]]);
}

module gancho() {
    translate([0, 0, espesor_base - 0.01])
        rotate([90, 0, 90]) linear_extrude(5, center = true) gancho_2d();
}

// ---- atril del OLED ----
// Coordenadas locales: x a lo ancho, y subiendo por la cara, z hacia el
// usuario. El módulo apoya sus bordes laterales sobre dos rieles y el borde de
// abajo sobre una repisa; el centro queda abierto para los pines y los cables.
mw = oled_ancho / 2 + 0.6;
oled_L = oled_alto + 0.6;

// riel debajo del margen del módulo; la guía va encima, por fuera del módulo
module atril_riel(s) {
    translate([s > 0 ? mw - 3 : -mw - 3, -4, -3]) cube([6, oled_L + 4, 3]);
}

module atril_guia(s) {
    translate([s > 0 ? mw : -mw - 3, -4, 0]) cube([3, oled_L + 4, 2.5]);
}

module atril_repisa() {
    translate([-mw - 3, -4, -3]) cube([2 * mw + 6, 4, 6]);
}

module en_atril() {
    translate([k([oled_x, oled_y])[0], k([oled_x, oled_y])[1], oled_z]) rotate([oled_ang, 0, 0]) children();
}

module hasta_el_piso() {
    hull() {
        children();
        translate([0, 0, espesor_base - 0.01]) linear_extrude(0.02) projection() children();
    }
}

module atril_oled() {
    // solo el riel y la repisa bajan al piso: si la guía entra en el hull,
    // queda una rampa donde tiene que apoyar el módulo
    for (s = [-1, 1]) {
        hasta_el_piso() en_atril() atril_riel(s);
        en_atril() atril_guia(s);
    }
    hasta_el_piso() en_atril() atril_repisa();
}

module base() {
    difference() {
        union() {
            linear_extrude(espesor_base) contorno();
            for (i = [0 : len(agujeros) - 1]) translate(k(agujeros[i])) columna(r_columna[i]);
            for (a = apoyos) translate(k(a)) apoyo(a[2]);
            for (x = ganchos_x) translate(k([x, ganchos_y])) gancho();
            if (oled) atril_oled();
        }
        for (i = [0 : len(agujeros) - 1])
            translate(k(agujeros[i])) translate([0, 0, altura_placa - perno_prof - 1])
                cylinder(d = agujero_columna, h = perno_prof + 2);
        // nada por debajo de la mesa
        translate([-50, -50, -20]) cube([300, 300, 20]);
    }
}

// perno acostado sobre la cama: cabeza en x = 0, vástago hacia +X
module perno() {
    L = espesor_pcb + perno_prof - 0.5;
    translate([0, 0, plano_perno / 2])
    intersection() {
        union() {
            translate([0, -cabeza_largo / 2, -plano_perno / 2]) cube([cabeza_alto, cabeza_largo, plano_perno]);
            rotate([0, 90, 0]) {
                translate([0, 0, cabeza_alto - 0.01]) cylinder(d = perno_d, h = L - 0.6 + 0.01);
                translate([0, 0, cabeza_alto + L - 0.6]) cylinder(d1 = perno_d, d2 = perno_d - 1, h = 0.6);
            }
        }
        translate([-1, -cabeza_largo, -plano_perno / 2]) cube([cabeza_alto + L + 2, 2 * cabeza_largo, plano_perno]);
    }
}

module perno_armado(giro = 0) {
    rotate([0, 0, giro]) translate([0, 0, altura_placa + espesor_pcb + cabeza_alto])
        rotate([0, 90, 0]) translate([0, 0, -plano_perno / 2]) perno();
}

module pernos_armados() {
    for (i = [0 : len(agujeros) - 1]) translate(k(agujeros[i])) perno_armado(giro_cabeza[i]);
}

module pernos(n = 6) {
    for (i = [0 : n - 1]) translate([0, i * (cabeza_largo + 3), 0]) perno();
}

// ---------------- cocodrilos fantasma ----------------
// Lugar que ocupa un cocodrilo en cada pad: uno mordiendo de costado (mandíbula
// sobre la placa y cuerpo afuera) y otro colgando del borde hasta la mesa.
// Nada del soporte tiene que entrar acá.

// franja frente a un pad, de ancho a, entre d0 y d1 medidos desde el borde de
// la placa hacia afuera (negativo = sobre la placa)
module zona_coco(p, a, d0, d1) {
    b = p[4];
    cx = (p[0] + p[1]) / 2;
    cy = (p[2] + p[3]) / 2;
    if (b == 0) rect_k(-d1, -d0, cy - a / 2, cy + a / 2);
    if (b == 1) rect_k(W + d0, W + d1, cy - a / 2, cy + a / 2);
    if (b == 2) rect_k(cx - a / 2, cx + a / 2, -d1, -d0);
    if (b == 3) rect_k(cx - a / 2, cx + a / 2, H + d0, H + d1);
}

// distancia del borde de la placa al lado de adentro del pad
function fondo_pad(p) = p[4] == 0 ? p[1] : p[4] == 1 ? W - p[0] : p[4] == 2 ? p[3] : H - p[2];

module cocodrilo(p) {
    zb = altura_placa;
    zt = altura_placa + espesor_pcb;
    dp = fondo_pad(p);
    // mandíbulas sobre el pad, arriba y abajo de la placa
    translate([0, 0, zb - 8]) linear_extrude(8) zona_coco(p, coco_ancho_adentro, -dp, 0.01);
    translate([0, 0, zt]) linear_extrude(8) zona_coco(p, coco_ancho_adentro, -dp, 0.01);
    // cuerpo afuera del borde
    translate([0, 0, zb - 8]) linear_extrude(espesor_pcb + 16) zona_coco(p, coco_ancho_afuera, 0, coco_largo);
    // colgando del borde hasta la mesa
    translate([0, 0, 0.01]) linear_extrude(zb - 0.01) zona_coco(p, coco_ancho_adentro, -dp, 12);
}

module cocodrilos() {
    for (p = pads) cocodrilo(p);
}

// ---------------- placa fantasma (solo vista previa) ----------------
module placa_fantasma() {
    z = altura_placa;
    zt = z + espesor_pcb;
    color("green", 0.5) translate([0, 0, z]) linear_extrude(espesor_pcb) difference() {
        rect_k(0, W, 0, H);
        for (h = agujeros) translate(k(h)) circle(d = 3.2);
    }
    for (p = pads) color("orange") translate([0, 0, zt]) linear_extrude(0.2) rect_k(p[0], p[1], p[2], p[3]);
    // potes a 90°: cuerpo, eje y perilla
    for (x0 = [54.9, 90.6, 126.1]) {
        color("darkgreen") translate([0, 0, zt]) linear_extrude(17) rect_k(x0, x0 + 17, 93.8, 103.8);
        color("silver") translate([x0 + 8.5, H - 103.8, zt + 8.5]) rotate([90, 0, 0]) cylinder(d = 6, h = 21.4);
        color("gray") translate([x0 + 8.5, H - 111, zt + 8.5]) rotate([90, 0, 0]) cylinder(d = 15, h = 14);
    }
    // Blue Pill en sus zócalos J5 y J6
    color("black") translate([0, 0, zt]) linear_extrude(8.5) rect_k(124.5, 175.3, 10.8, 13.3);
    color("black") translate([0, 0, zt]) linear_extrude(8.5) rect_k(124.5, 175.3, 26, 28.6);
    color("royalblue") translate([0, 0, zt + 8.5]) linear_extrude(1.6) rect_k(124, 177, 10.5, 29);
    color("silver") translate([0, 0, zt + 10.1]) linear_extrude(3) rect_k(173.5, 178.5, 16, 23.5);
    // zócalo del OLED (J7), UART (J8), pulsador, jack de entrada sobre su huella
    color("black") translate([0, 0, zt]) linear_extrude(8.5) rect_k(112.4, 122.6, 10.8, 13.3);
    color("black") translate([0, 0, zt]) linear_extrude(8.5) rect_k(101.6, 109.2, 10.8, 13.3);
    color("black") translate([0, 0, zt]) linear_extrude(5) rect_k(91.7, 97.7, 10.7, 16.7);
    color("dimgray") translate([0, 0, zt]) linear_extrude(11) rect_k(-2, 13, 52.4, 64.4);
    // integrados
    for (x0 = [29.2, 64.7, 100.3, 135.8]) color("black") translate([0, 0, zt]) linear_extrude(8) rect_k(x0, x0 + 17.8, 54.6, 64.8);
    // módulo OLED en el atril
    if (oled) en_atril() {
        color("navy") translate([-oled_ancho / 2, 0.3, 0]) cube([oled_ancho, oled_alto, 1.6]);
        color("black") translate([-13, 4, 1.6]) cube([26, 19, 1.2]);
    }
}

// ---------------- salida ----------------
if (pieza == "base") base();
if (pieza == "pernos") pernos();
if (pieza == "todo") {
    color("dimgray") base();
    color("lightgray") pernos_armados();
    if (mostrar_placa) %placa_fantasma();
    if (mostrar_cocodrilos) %color("red", 0.3) cocodrilos();
}
