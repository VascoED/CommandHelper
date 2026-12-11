#!/usr/bin/env python3
"""Conta os comandos disponíveis na base de dados JSON."""

from __future__ import annotations

import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = sorted((ROOT / "data" / "commands").glob("*.json"))


def main() -> None:
    total = 0
    for path in FILES:
        with open(path, "r", encoding="utf-8-sig") as handle:
            data = json.load(handle)
        count = len(data) if isinstance(data, dict) else 0
        total += count
        print(f"{path.name}: {count}")
    print(f"TOTAL: {total} comandos em {len(FILES)} ficheiros")


if __name__ == "__main__":
    main()
