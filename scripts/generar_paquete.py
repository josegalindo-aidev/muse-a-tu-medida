#!/usr/bin/env python3
"""Genera PAQUETE.md a partir de config/ y skills/.

Uso:  python3 scripts/generar_paquete.py           escribe PAQUETE.md
      python3 scripts/generar_paquete.py --check   falla si está desactualizado
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CABECERA = (
    "# Paquete completo\n\n"
    "Copia en un solo archivo de `config/` y `skills/`, para que Muse lo lea de una vez. "
    "Lo que va entre marcas `<<<` y `>>>` es el contenido exacto de cada archivo.\n"
)


def archivos():
    yield from sorted((RAIZ / "config").glob("*.md"))
    for skill in sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir()):
        yield skill / "skill.yaml"
        yield skill / "SKILL.md"


def generar():
    partes = [CABECERA]
    for ruta in archivos():
        nombre = ruta.relative_to(RAIZ).as_posix()
        texto = ruta.read_text(encoding="utf-8").rstrip("\n")
        partes.append(f"\n<<< {nombre}\n~~~~\n{texto}\n~~~~\n>>> {nombre}\n")
    return "".join(partes)


if __name__ == "__main__":
    destino = RAIZ / "PAQUETE.md"
    nuevo = generar()
    if "--check" in sys.argv:
        if destino.read_text(encoding="utf-8") != nuevo:
            sys.exit("PAQUETE.md está desactualizado: ejecuta python3 scripts/generar_paquete.py")
        print("PAQUETE.md está al día")
    else:
        destino.write_text(nuevo, encoding="utf-8")
        print("PAQUETE.md generado")
