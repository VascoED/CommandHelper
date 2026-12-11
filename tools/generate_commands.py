#!/usr/bin/env python3
"""Gerador dos JSONs padrão com milhares de comandos reais.

Usado uma vez para produzir os ficheiros em data/commands/.
Serve para manter/regenerar a base de comandos da ferramenta.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

OUT = Path(__file__).resolve().parent.parent / "data" / "commands"

BASE: Dict[str, Dict] = {}


def entry(name: str, desc: str, example: str, args: Dict[str, tuple]) -> Dict:
    """args: {arg: (how_to_use, complete_command_to_use)} ou dict já normalizado."""
    normalized = {}
    for k, v in args.items():
        if isinstance(v, dict):
            normalized[k] = v
        else:
            normalized[k] = {"how_to_use": v[0], "complete_command_to_use": v[1]}
    return {
        "name": name,
        "description": desc,
        "complete_command_to_use": example,
        "args": normalized,
    }


def dump(filename: str, data: Dict[str, Dict]) -> None:
    path = OUT / filename
    merged = {}
    if path.exists():
        merged.update(json.loads(path.read_text(encoding="utf-8-sig")))
    merged.update(data)
    path.write_text(
        json.dumps(merged, indent=4, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"{filename}: {len(merged)} comandos")


# --------------------------------------------------------------------------- #
# Construtores de comandos por categoria (definidos nos módulos abaixo)
# --------------------------------------------------------------------------- #
def build_linux() -> Dict[str, Dict]:
    from gen_linux import build

    return build(entry)


def build_windows() -> Dict[str, Dict]:
    from gen_windows import build

    return build(entry)


def build_tools() -> Dict[str, Dict]:
    from gen_tools import build

    return build(entry)


def build_extra() -> Dict[str, Dict]:
    from gen_extra import build

    return build(entry)


def build_mass() -> Dict[str, Dict]:
    from gen_mass import build

    return build(entry)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dump("linux_commands.json", build_linux())
    dump("windows_commands.json", build_windows())
    dump("ferramentas_commands.json", build_tools())
    dump("comandos_extras.json", build_extra())

    # Base massiva: milhares de comandos reais e combinações
    # "<comando> <argumento>" divididas em ficheiros por faixa alfabética.
    mass = build_mass()
    buckets: Dict[str, Dict[str, Dict]] = {
        "mass_a_f_commands.json": {},
        "mass_g_m_commands.json": {},
        "mass_n_s_commands.json": {},
        "mass_t_z_commands.json": {},
    }
    for name, data in mass.items():
        first = name[0].lower()
        if first <= "f":
            key = "mass_a_f_commands.json"
        elif first <= "m":
            key = "mass_g_m_commands.json"
        elif first <= "s":
            key = "mass_n_s_commands.json"
        else:
            key = "mass_t_z_commands.json"
        buckets[key][name] = data
    for filename, data in buckets.items():
        dump(filename, data)


if __name__ == "__main__":
    main()
