"""Corre los dos esquematicos del TP5 en LTspice y exporta los datos del informe.

Uso (desde esta carpeta, en Windows):  python exportar_datos.py

Simula cas_consigna.asc y cas_diferencial.asc tal como estan (barrido
.dc VTEMP 0 50 0.5) y escribe transferencia.dat para la figura de la
transferencia. Tambien imprime la tabla de 0 a 50 C cada 10 C que figura en
el informe.

Donde escribe transferencia.dat:
  - en ../datos, si existe (el proyecto descomprimido del .zip del informe);
  - si no, en ../informe/datos, si existe;
  - si no, en esta misma carpeta.
"""
import os
import subprocess
import tempfile
import shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = AQUI
for _opcion in (os.path.join(AQUI, "..", "datos"),
                os.path.join(AQUI, "..", "informe", "datos")):
    if os.path.isdir(_opcion):
        DATOS = os.path.normpath(_opcion)
        break
LTSPICE = r"C:\Program Files\ADI\LTspice\LTspice.exe"


def decodificar(ruta):
    """LTspice escribe .raw en UTF-16 o en ASCII segun el archivo."""
    with open(ruta, "rb") as f:
        crudo = f.read()
    txt = crudo.decode("utf-16-le") if b"\x00" in crudo[:40] else \
        crudo.decode("latin-1")
    return txt.replace("\r\n", "\n")


def simular(asc):
    """Simula el .asc en una carpeta temporal y devuelve {variable: valores}."""
    with tempfile.TemporaryDirectory() as tmp:
        for n in (asc, "modelos_tp5.lib", "LM335.asy"):
            shutil.copy(os.path.join(AQUI, n), tmp)
        base = os.path.splitext(asc)[0]
        subprocess.run([LTSPICE, "-netlist", asc], cwd=tmp, check=True)
        subprocess.run([LTSPICE, "-b", "-ascii", base + ".net"], cwd=tmp,
                       check=True)
        txt = decodificar(os.path.join(tmp, base + ".raw"))
    cab, valores = txt.split("Values:\n", 1)
    nombres, en_vars = [], False
    for linea in cab.splitlines():
        if linea.startswith("Variables:"):
            en_vars = True
        elif en_vars and linea.strip():
            nombres.append(linea.split("\t")[2])
    numeros = [float(l.split("\t")[-1]) for l in valores.splitlines()
               if l.strip()]
    n = len(nombres)
    return {k: numeros[i::n] for i, k in enumerate(nombres)}


def main():
    a = simular("cas_consigna.asc")
    b = simular("cas_diferencial.asc")
    t = a["VTEMP"]
    os.makedirs(DATOS, exist_ok=True)
    with open(os.path.join(DATOS, "transferencia.dat"), "w") as f:
        f.write("t vt va voa vob ideal\n")
        for i in range(len(t)):
            f.write(f"{t[i]:.6g} {a['V(vt)'][i]:.6g} {a['V(va)'][i]:.6g} "
                    f"{a['V(vo)'][i]:.6g} {b['V(vo)'][i]:.6g} "
                    f"{0.1 * t[i]:.6g}\n")
    print(" T    Vt [V]  Vo ideal  Vo cons  err [mV]  Vo dif  err [mV]  Iz cons/dif [mA]")
    for i in range(len(t)):
        if abs(t[i] % 10) < 1e-9:
            ideal = 0.1 * t[i]
            print(f"{t[i]:3.0f}  {a['V(vt)'][i]:.4f}  {ideal:7.3f}  "
                  f"{a['V(vo)'][i]:7.4f}  {(a['V(vo)'][i] - ideal) * 1e3:7.2f}  "
                  f"{b['V(vo)'][i]:7.4f}  {(b['V(vo)'][i] - ideal) * 1e3:7.2f}  "
                  f"{a['Ix(d1:k)'][i] * 1e3:.2f}/{b['Ix(d1:k)'][i] * 1e3:.2f}")


if __name__ == "__main__":
    main()
