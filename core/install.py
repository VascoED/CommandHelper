"""Instalação do comando `chelper` com reconhecimento imediato.

O problema que esta Resolve:
-----------------------------
Alterar a variável PATH do utilizador no Windows só afeta **novos** processos.
Um terminal já aberto continua sem ver a pasta nova. Para que o comando funcione
**logo** após a instalação, gravamos também um pequeno wrapper "ponte" numa
pasta que já está no PATH da sessão atual (por exemplo
``%APPDATA%\\Python\\Scripts`` ou ``~/.local/bin``).

Criamos dois nomes:
  - ``chelper`` (nome principal)
  - ``chelp``   (atalho curto, conveniente)

A pasta principal continua a ser ``~/.commandhelper/bin``.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path
from typing import List, Optional

from core.paths import APP_NAME, BIN_DIR, ensure_dirs, is_on_path

ALIASES = (APP_NAME, "chelp")


def _python_cmd() -> str:
    return "python" if os.name == "nt" else "python3"


def _wrapper_content(entry: Path, name: str) -> str:
    if os.name == "nt":
        return "@echo off\r\n" f'"{_python_cmd()}" "{entry}" %*\r\n'
    return "#!/bin/sh\n" f'exec "{_python_cmd()}" "{entry}" "$@"\n'


def _path_entries() -> List[Path]:
    """Pastas do PATH atual, na ordem, sem duplicados."""
    seen = set()
    result: List[Path] = []
    for raw in os.environ.get("PATH", "").split(os.pathsep):
        if not raw:
            continue
        p = Path(raw)
        try:
            resolved = p.resolve()
        except OSError:
            continue
        if resolved in seen:
            continue
        seen.add(resolved)
        result.append(p)
    return result


def _writable(entry: Path) -> bool:
    """Testa se conseguimos gravar numa pasta."""
    try:
        probe = entry / ".chelper_write_test"
        probe.write_text("", encoding="ascii")
        probe.unlink()
        return True
    except OSError:
        return False


def immediate_dirs() -> List[Path]:
    """Pastas do PATH atual onde podemos gravar um wrapper ponte.

    Exclui a pasta principal (BIN_DIR) para não a duplicar. Prioriza pastas
    de scripts do utilizador, que não exigem administração.
    """
    candidates: List[Path] = []
    home = Path.home().resolve()
    # Pastas geridas por outras aplicações onde não devemos escrever.
    excluded = (
        "windowsapps", "microsoft", "programs", "dockerdesktop",
        "cursor", "copilot-shim", "\\npm", "/npm", ".cache",
    )
    for p in _path_entries():
        try:
            resolved = p.resolve()
        except OSError:
            continue
        if resolved == BIN_DIR.resolve() or not p.is_dir():
            continue
        low = str(p).lower()
        if any(x in low for x in excluded):
            continue
        # Apenas pastas pertencentes ao utilizador (não System32, /usr, etc.).
        try:
            resolved.relative_to(home)
        except ValueError:
            continue
        # Boas candidatas: pastas de scripts do utilizador.
        score = 3 if ("python" in low and "scripts" in low) or low.endswith(os.sep + "bin") else 2
        if _writable(p):
            candidates.append((score, p))  # type: ignore[arg-type]

    candidates.sort(key=lambda item: (-item[0], str(item[1])))
    # Escreve em TODAS as pastas elegíveis para sobrescrever wrappers antigos
    # partidos que possam existir mais adiante no PATH.
    return [p for _, p in candidates]


def install(entry: Path, also_uninstall: bool = False) -> dict:
    """Instala os wrappers e devolve um resumo do que foi feito.

    O resumo contém:
      - ``main``: pasta principal (BIN_DIR);
      - ``immediate``: lista de pastas-ponto já no PATH;
      - ``aliases``: nomes criados;
      - ``already_in_path``: se BIN_DIR já estava no PATH.
    """
    ensure_dirs()
    ext = ".cmd" if os.name == "nt" else ""
    written: List[Path] = []

    # 1. Pasta principal.
    for alias in ALIASES:
        target = BIN_DIR / (alias + ext)
        target.write_text(_wrapper_content(entry, alias),
                          encoding="ascii" if os.name == "nt" else "utf-8")
        if os.name != "nt":
            target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        written.append(target)

    # 2. Pontes em pastas já no PATH da sessão atual.
    bridges: List[Path] = []
    for folder in immediate_dirs():
        for alias in ALIASES:
            target = folder / (alias + ext)
            try:
                target.write_text(_wrapper_content(entry, alias),
                                  encoding="ascii" if os.name == "nt" else "utf-8")
                if os.name != "nt":
                    target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
                written.append(target)
                bridges.append(target)
            except OSError:
                pass

    return {
        "main": BIN_DIR,
        "immediate": bridges,
        "aliases": list(ALIASES),
        "already_in_path": is_on_path(BIN_DIR),
        "written": written,
    }


def uninstall() -> List[Path]:
    """Remove todos os wrappers criados. Devolve a lista de ficheis removidos."""
    removed: List[Path] = []
    ext = ".cmd" if os.name == "nt" else ""
    folders = [BIN_DIR] + immediate_dirs()
    for folder in folders:
        for alias in ALIASES:
            target = folder / (alias + ext)
            try:
                if target.exists():
                    target.unlink()
                    removed.append(target)
            except OSError:
                pass
    return removed
