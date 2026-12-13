#!/usr/bin/env python3
"""Comprueba que SKILL.md es un skill de Claude válido. Sin dependencias.

Reglas: frontmatter entre '---', con `name` (minúsculas y guiones, igual que la
carpeta del skill) y `description` (10-1024 caracteres), y cuerpo no vacío.

Uso: python3 check_skill.py [ruta/SKILL.md]
"""
import re
import sys
from pathlib import Path

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def check(text, expected_name=None):
    errors = []
    meta, body = parse(text)
    if meta is None:
        return ["Falta el frontmatter entre '---'"]
    name = meta.get("name", "")
    if not NAME.match(name):
        errors.append("`name` ausente o inválido (minúsculas, números y guiones)")
    elif expected_name and name != expected_name:
        errors.append(f"`name` ({name}) no coincide con la carpeta ({expected_name})")
    desc = meta.get("description", "")
    if not 10 <= len(desc) <= 1024:
        errors.append("`description` debe tener entre 10 y 1024 caracteres")
    if not body.strip():
        errors.append("El cuerpo del skill está vacío")
    return errors


def main(argv):
    path = Path(argv[0]) if argv else Path(__file__).resolve().parent / "SKILL.md"
    errors = check(path.read_text(encoding="utf-8"), path.resolve().parent.name)
    for e in errors:
        print("ERROR ", e)
    print("SKILL.md válido" if not errors else f"{len(errors)} errores")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
