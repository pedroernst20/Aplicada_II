// Soporte impreso para la placa del TP4 (amplificador clase AB, 122 x 68 mm).
//
// Las posiciones de la placa están en mm como en KiCad: origen en la esquina de
// arriba a la izquierda del contorno, y hacia abajo = hacia el frente (donde
// están TP201..TP203). k() las pasa al modelo, donde Y crece hacia atrás.
// Una y negativa es detrás del borde trasero de la placa (lado del disipador).
//
// Criterio: dejar lugar de sobra para los cocodrilos. Debajo de cada pad la
// base tiene un escote del pad más 8 mm para cada lado y hacia adentro, y nada
// del soporte entra en el lugar de un cocodrilo (ver cocodrilos()). En TP201 y
// TP203 además van soldados los cables de ±15 V al ecualizador.
//
// Uso: abrir en OpenSCAD, elegir "pieza", F6 y Exportar como STL.
//   base   -> la base con las columnas (imprimir apoyada como está)
//   pernos -> 6 pernos acostados (4 + 2 de repuesto)
//   prueba -> bloque con agujeros de 2,8 / 3,0 / 3,2 mm y un perno, para
//             calibrar el calce antes de imprimir la base
//   todo   -> vista de armado con la placa y los cocodrilos fantasma

/* [Pieza] */
pieza = "todo"; // [todo, base, pernos, prueba]
mostrar_placa = true;
mostrar_cocodrilos = true;

/* [Alturas] */
espesor_base = 3;
altura_placa = 20;      // de la mesa a la cara inferior de la placa
espesor_pcb = 1.6;
holgura_apoyo = 0.3;    // los apoyos sin perno quedan esta medida más bajos

/* [Pernos] */
agujero_columna = 3.0;  // ajustar con la pieza de prueba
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

/* [Disipador] */
// Disipador nuevo, medido en las fotos: va de x = 33 a 126 y sale unos 30 mm
// detrás del borde trasero. La base sigue por debajo para que no se vuelque.
disipador_x = [33, 126];
disipador_prof = 30;
// Apoyo directo debajo del disipador: activarlo recién con la medida real de
// la altura de su cara de abajo sobre la mesa (con la placa a altura_placa).
soporte_disipador = false;
disipador_z = 14;       // altura de la cara de abajo del disipador sobre la mesa
disipador_alto = 45;    // solo para la vista

$fn = 48;

// ---------------- datos de la placa (ampli.kicad_pcb) ----------------
W = 122;
H = 68;
function k(p) = [p[0], H - p[1]];

// agujeros M3, radio de columna y giro de la cabeza del perno (0: a lo largo
// de y, 90: a lo largo de x), para que la cabeza no quede hacia un pad.
// H201 H202 H203 H204
agujeros = [[4, 4], [118, 4], [20, 64], [118, 64]];
r_columna = [3.5, 3.5, 3.5, 3.5];
giro_cabeza = [90, 90, 0, 90];

// apoyos sin perno [x, y, radio]: lugares sin pads ni soldaduras debajo
apoyos = [[66, 45.5, 3], [100, 35.5, 3]];

// pads de cocodrilo [x0, x1, y0, y1, borde]; borde 0: izquierdo (x = 0),
// 1: derecho (x = W), 2: trasero (y = 0), 3: delantero (y = H)
pads = [
    [45, 51, 59.5, 67.5, 3],      // TP203 -15V (va el cable al ecualizador)
    [67, 73, 59.5, 67.5, 3],      // TP202 GND
    [89, 95, 59.5, 67.5, 3],      // TP201 +15V (va el cable al ecualizador)
    [0.5, 8.5, 35, 41, 0],        // TP206 GEN
    [0.5, 8.5, 49, 55, 0],        // TP207 GND
    [113.5, 121.5, 11, 17, 1],    // TP204 CARGA
    [113.5, 121.5, 44, 50, 1],    // TP205 GND
];

// ---------------- geometría ----------------
module rect_k(x0, x1, y0, y1) {
    translate([x0, H - y1]) square([x1 - x0, y1 - y0]);
}

// escote de un pad: el pad más el margen para cada lado y hacia adentro, y
// hasta bien afuera del borde. ma y mb son los márgenes de costado (lado de
// coordenada menor y mayor), para achicarlos donde hay que unir una columna.
module escote(p, ma = margen_coco, mb = margen_coco, m = margen_coco) {
    b = p[4];
    if (b == 0) rect_k(-60, p[1] + m, p[2] - ma, p[3] + mb);
    if (b == 1) rect_k(p[0] - m, W + 60, p[2] - ma, p[3] + mb);
    if (b == 2) rect_k(p[0] - ma, p[1] + mb, -60, p[3] + m);
    if (b == 3) rect_k(p[0] - ma, p[1] + mb, p[2] - m, H + 60);
}

module escotes() {
    for (i = [0 : len(pads) - 1])
        if (i == 2) escote(pads[i], mb = 3);   // TP201: deja el puente a la columna H204
        else escote(pads[i]);
}

module contorno() {
    // redondea esquinas de afuera (2 mm) y rincones de adentro (1,5 mm)
    offset(r = 2) offset(delta = -2) offset(r = -1.5) offset(delta = 1.5)
    union() {
        difference() {
            union() {
                rect_k(0, W, 0, H);
                // debajo del disipador
                rect_k(disipador_x[0] - 3, disipador_x[1] + 2, -disipador_prof - 4, 0.5);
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

// dos tacos debajo del disipador, cerca de las puntas
module soporte_disip() {
    for (x = [disipador_x[0] + 10, disipador_x[1] - 10])
        translate([x - 5, H + 4, 0]) cube([10, disipador_prof - 8, disipador_z - 0.5]);
}

module base() {
    difference() {
        union() {
            linear_extrude(espesor_base) contorno();
            for (i = [0 : len(agujeros) - 1]) translate(k(agujeros[i])) columna(r_columna[i]);
            for (a = apoyos) translate(k(a)) apoyo(a[2]);
            if (soporte_disipador) soporte_disip();
        }
        for (i = [0 : len(agujeros) - 1])
            translate(k(agujeros[i])) translate([0, 0, altura_placa - perno_prof - 1])
                cylinder(d = agujero_columna, h = perno_prof + 2);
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

// perno puesto en su agujero, para la vista de armado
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

module prueba() {
    holes = [2.8, 3.0, 3.2];
    difference() {
        cube([36, 14, perno_prof + 2]);
        for (i = [0 : 2]) {
            translate([6 + i * 12, 5, 1]) cylinder(d = holes[i], h = perno_prof + 2);
            translate([6 + i * 12, 11, perno_prof + 2 - 0.6])
                linear_extrude(1) text(str(holes[i]), size = 3, halign = "center", valign = "center");
        }
    }
    translate([0, -12, 0]) perno();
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
    // disipador nuevo (alto y cara de abajo supuestos: medir el real)
    color("silver", 0.6) translate([0, 0, disipador_z]) linear_extrude(disipador_alto)
        rect_k(disipador_x[0], disipador_x[1], -disipador_prof, 0);
    // TO-220 parados contra el disipador
    color("black") for (x = [69, 80, 91]) translate([0, 0, zt]) linear_extrude(18) rect_k(x, x + 10, 2, 6.5);
    // bornera del parlante, jack J201 sobre su huella, conector de EQ_IN
    color("royalblue") translate([0, 0, zt]) linear_extrude(10) rect_k(110.3, 120.1, 25.4, 35.5);
    color("dimgray") translate([0, 0, zt]) linear_extrude(11) rect_k(-3, 13, 10.8, 17.2);
    color("white") translate([0, 0, zt]) linear_extrude(8) rect_k(1.1, 6.9, 23.7, 31.3);
}

// ---------------- salida ----------------
if (pieza == "base") base();
if (pieza == "pernos") pernos();
if (pieza == "prueba") prueba();
if (pieza == "todo") {
    color("dimgray") base();
    color("lightgray") pernos_armados();
    if (mostrar_placa) %placa_fantasma();
    if (mostrar_cocodrilos) %color("red", 0.3) cocodrilos();
}
