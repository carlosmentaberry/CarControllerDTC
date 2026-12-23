"""Revisa fallas.csv y fichas.csv y genera version.txt, CODIGOS.md y FICHAS.md.
Correrlo antes de cada commit.

    python actualizar_version.py

version.txt tiene un renglon por tabla (primero fallas, despues fichas) con su
numero, entradas, bytes y MD5. El tablero lo baja primero y trae cada tabla solo
si el MD5 es otro.
"""
import hashlib
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
VERSION = os.path.join(AQUI, "version.txt")


def ruta(nombre):
    return os.path.join(AQUI, nombre)


def escribir(nombre, datos):
    with open(ruta(nombre), "wb") as f:
        f.write(datos)


def leer(nombre, campos_por_fila, revisar):
    """Devuelve (bytes normalizados, filas, errores)."""
    with open(ruta(nombre), "rb") as f:
        datos = f.read().replace(b"\r\n", b"\n")
    if not datos.endswith(b"\n"):
        datos += b"\n"
    errores, filas, vistos = [], [], set()
    for n, linea in enumerate(datos.split(b"\n"), 1):
        if not linea or linea.startswith(b"#"):
            continue
        donde = f"{nombre}, renglon {n}"
        try:
            campos = linea.decode("ascii").split(";")
        except UnicodeDecodeError:
            errores.append(f"{donde}: tiene tildes o simbolos raros")
            continue
        if len(campos) != campos_por_fila:
            errores.append(f"{donde}: tiene {len(campos)} campos y van {campos_por_fila}")
            continue
        if len(linea) > 600:
            errores.append(f"{donde}: {len(linea)} letras en total (maximo 600)")
        clave, mas = revisar(campos)
        errores += [f"{donde}: {e}" for e in mas]
        if clave in vistos:
            errores.append(f"{donde}: {campos[0]} repetido")
        vistos.add(clave)
        filas.append(campos)
    return datos, filas, errores


def revisar_falla(c):
    e = []
    if not re.fullmatch(r"[PCBU][0-3][0-9A-F]{3}", c[0]):
        e.append(f"codigo invalido {c[0]}")
    if len(c[3]) > 47:
        e.append(f"descripcion de {len(c[3])} letras (maximo 47)")
    return (c[0], c[1]), e


def revisar_ficha(c):
    return c[0], [] if c[0] and c[1] else ["falta el titulo o la explicacion"]


def markdown(titulo, encabezado, filas, origen):
    md = [f"# {titulo}", "", f"Generado por `actualizar_version.py`: no editar a mano, cambiar `{origen}`.", "",
          "| " + " | ".join(encabezado) + " |", "|" + "---|" * len(encabezado)]
    md += ["| " + " | ".join(x.replace("|", "\\|") for x in f) + " |" for f in filas]
    return ("\n".join(md) + "\n").encode()


def main():
    fallas = leer("fallas.csv", 7, revisar_falla)
    fichas = leer("fichas.csv", 3, revisar_ficha)
    errores = fallas[2] + fichas[2]
    if errores:
        print("\n".join(errores))
        print("\nNo se genero nada: corregi la tabla y proba de nuevo.")
        return 1

    viejas = []
    if os.path.exists(VERSION):
        with open(VERSION, encoding="ascii") as f:
            viejas = [r.split() for r in f if r.strip()]
    renglones, numeros = [], []
    for i, (nombre, (datos, filas, _)) in enumerate((("fallas.csv", fallas), ("fichas.csv", fichas))):
        escribir(nombre, datos)
        md5 = hashlib.md5(datos).hexdigest()
        numero, anterior = (int(viejas[i][0]), viejas[i][3]) if i < len(viejas) else (0, "")
        cambio = md5 != anterior
        numero += cambio
        numeros.append(numero)
        renglones.append(f"{numero} {len(filas)} {len(datos)} {md5}\n")
        print(f"{nombre}: version {numero}{'' if cambio else ' (sin cambios)'}, {len(filas)} entradas, {len(datos)} bytes")
    escribir("version.txt", "".join(renglones).encode())

    escribir("CODIGOS.md", markdown(
        f"Codigos de falla (version {numeros[0]}, {len(fallas[1])} entradas)",
        ["Codigo", "Marca", "Sistema", "Descripcion", "Que significa", "Causas comunes", "Que revisar"],
        [[c[0], c[1] or "Todas", *c[2:]] for c in sorted(fallas[1], key=lambda c: (c[0], c[1]))], "fallas.csv"))
    escribir("FICHAS.md", markdown(
        f"Indicadores (version {numeros[1]}, {len(fichas[1])} entradas)",
        ["Indicador", "Que es", "Con el tester"], fichas[1], "fichas.csv"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
