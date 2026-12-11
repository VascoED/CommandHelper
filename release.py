#!/usr/bin/env python3
"""Publica uma GitHub Release apenas com os assets que realmente existem.

Evita o erro do ``gh release create dist/*.tar.gz`` quando só foi gerado
um .zip (ou vice-versa). Usa ``gh`` se disponível; caso contrário mostra
o comando exato para copiar e colar.

Uso:
    python release.py                      # usa a tag v1.0.0 (ou a mais recente)
    python release.py --tag v1.0.1
    python release.py --title "v1.0.1" --notes "..."
    python release.py --dry-run            # só mostra o comando
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

from core.paths import REPO_URL

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def find_assets(dist: Path = DIST) -> List[Path]:
    """Devolve todos os .zip e .tar.gz existentes em dist/, ordenados."""
    if not dist.is_dir():
        return []
    return sorted(
        p for p in dist.iterdir() if p.is_file() and p.suffix in (".zip", ".gz")
    )


def gh_available() -> bool:
    return shutil.which("gh") is not None


def release(tag: str, title: str, notes: Optional[str], dry_run: bool) -> int:
    assets = find_assets()
    if not assets:
        print("[!] Nenhum asset encontrado em dist/. Rode 'python builder.py' primeiro.")
        return 1

    print("=" * 60)
    print("Assets encontrados:")
    for asset in assets:
        print(f"  [+] {asset.name} ({asset.stat().st_size} bytes)")
    print("=" * 60)

    cmd = [
        "gh", "release", "create", tag,
        *[str(p) for p in assets],
        "--title", title,
    ]
    if notes:
        cmd += ["--notes", notes]
    else:
        cmd += ["--generate-notes"]

    printable = " ".join(str(c) for c in cmd)
    if dry_run or not gh_available():
        print("\nComando para copiar e colar:\n")
        print(f"  cd {ROOT}")
        print(f"  {printable}")
        if not gh_available():
            print("\n[!] 'gh' não está instalado ou não está no PATH.")
            print("    Instale em https://cli.github.com/ e autentique com 'gh auth login'.")
        return 0

    print("\n>>> " + printable)
    try:
        subprocess.run(cmd, cwd=ROOT, check=True)
    except subprocess.CalledProcessError as exc:
        print(f"[!] Falha ao publicar: {exc}")
        return 1

    print(f"\n[+] Release publicada: {REPO_URL}/releases/tag/{tag}")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Publica Release com apenas os assets existentes.")
    parser.add_argument("--tag", default="v1.0.0", help="Tag da Release (omissão: v1.0.0).")
    parser.add_argument("--title", default=None, help="Título da Release.")
    parser.add_argument("--notes", default=None, help="Notas da Release.")
    parser.add_argument("--dry-run", action="store_true", help="Só mostra o comando.")
    args = parser.parse_args(argv)
    title = args.title or f"Command Helper {args.tag}"
    return release(args.tag, title, args.notes, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
