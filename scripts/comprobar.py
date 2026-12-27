#!/usr/bin/env python3
"""Comprueba que el proyecto es coherente.

Uso:  python3 scripts/comprobar.py

Revisa, sin cambiar nada:
  - que PAQUETE.md está al día con config/ y skills/;
  - que cada skill tiene su carpeta, su skill.yaml y la cabecera común en SKILL.md;
  - que la frase «Se pide así» de cada skill aparece en el README;
  - que los enlaces entre documentos (y sus apartados) existen;
  - que los documentos de docs/ enlazan de vuelta al inicio.
Sale con código 1 si encuentra algo.
"""
import re
import sys
from pathlib import Path

import generar_paquete

RAIZ = Path(__file__).resolve().parent.parent
CAMPOS_YAML = ("name", "title", "description", "category", "include_in_prompt")
CABECERA = ("Se pide así", "Necesita", "Requiere el sí del usuario")
PROHIBIDO_EN_SKILLS = ("tu permiso",)


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


def comprobar_paquete(fallos):
    if leer(RAIZ / "PAQUETE.md") != generar_paquete.generar():
        fallos.append("PAQUETE.md está desactualizado: ejecuta python3 scripts/generar_paquete.py")


def comprobar_skills(fallos):
    readme = leer(RAIZ / "README.md")
    for carpeta in sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir()):
        nombre = carpeta.name
        extras = sorted(f.name for f in carpeta.iterdir() if f.name not in ("SKILL.md", "skill.yaml"))
        if extras:
            fallos.append(f"skills/{nombre}: ficheros que no son de la skill: {', '.join(extras)}")
        yaml = leer(carpeta / "skill.yaml")
        for campo in CAMPOS_YAML:
            if not re.search(rf"^{campo}: ", yaml, re.M):
                fallos.append(f"skills/{nombre}/skill.yaml: falta «{campo}»")
        if f'name: "{nombre}"' not in yaml:
            fallos.append(f"skills/{nombre}/skill.yaml: «name» no coincide con la carpeta")
        if not re.search(r'^description: "Usar cuando ', yaml, re.M):
            fallos.append(f"skills/{nombre}/skill.yaml: la descripción debe empezar por «Usar cuando»")
        texto = leer(carpeta / "SKILL.md")
        for linea in CABECERA:
            if f"**{linea}:**" not in texto:
                fallos.append(f"skills/{nombre}/SKILL.md: falta la línea «{linea}»")
        for frase in PROHIBIDO_EN_SKILLS:
            if frase in texto:
                fallos.append(f"skills/{nombre}/SKILL.md: usa «{frase}»")
        pedido = re.search(r"Se pide así:\*\* «(.*?)»", texto)
        if pedido and pedido.group(1) not in readme:
            fallos.append(f"README.md: no recoge la frase de {nombre}: «{pedido.group(1)}»")


def apartado(titulo):
    """Apartado de GitHub para un título: minúsculas, sin signos y con guiones."""
    titulo = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", titulo).replace(" ", "-")


def comprobar_enlaces(fallos):
    for doc in sorted(RAIZ.glob("*.md")) + sorted((RAIZ / "docs").glob("*.md")):
        texto = leer(doc)
        for destino, ancla in re.findall(r"\]\(((?!https?:|#)[^)#\s]+)?(#[^)\s]*)?\)", texto):
            ruta = (doc.parent / destino).resolve() if destino else doc
            if not ruta.exists():
                fallos.append(f"{doc.relative_to(RAIZ).as_posix()}: enlace roto a {destino}")
                continue
            if ancla and ruta.suffix == ".md":
                titulos = {apartado(t) for t in re.findall(r"^#+ (.+)$", leer(ruta), re.M)}
                if ancla[1:] not in titulos:
                    fallos.append(f"{doc.relative_to(RAIZ).as_posix()}: no existe el apartado {destino}{ancla}")
    for doc in sorted((RAIZ / "docs").glob("*.md")):
        if "[← Volver al inicio](../README.md)" not in leer(doc):
            fallos.append(f"docs/{doc.name}: falta el enlace de vuelta al inicio")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    fallos = []
    comprobar_paquete(fallos)
    comprobar_skills(fallos)
    comprobar_enlaces(fallos)
    if fallos:
        print("\n".join(f"- {f}" for f in fallos))
        sys.exit(1)
    print("Todo coherente")
