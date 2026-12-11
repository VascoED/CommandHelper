#!/usr/bin/env python3
"""Setup local do Command Helper (``chelper``).

Diferença entre setup e instalador online
-----------------------------------------
- ``setup.py``: usa o source code que já está no disco; descarrega apenas os
  JSONs padrão e cria o comando ``chelper`` em ``~/.commandhelper/bin``.
- ``install.sh`` / ``install.ps1``: instaladores online que obtêm o programa
  do GitHub (binário de uma Release ou o source code) e depois chamam este
  setup.

Uso:
    python setup.py                  # JSONs + comando em ~/.commandhelper/bin
    python setup.py --no-wrapper     # apenas JSONs
    python setup.py --force          # substitui JSONs existentes
    python setup.py --url URL        # outra URL base de JSONs
    python setup.py --install-dir D  # destino alternativo do comando
    python setup.py --uninstall      # remove o comando instalado

Requer Python 3.7+ (biblioteca padrão; sem pip obrigatório).
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from core.paths import (
    APP_NAME,
    BIN_DIR,
    COMMANDS_DIR,
    CUSTOM_DIR,
    REPO_RAW,
    ensure_dirs,
    is_on_path,
    path_instructions,
)

# Ficheiros JSON padrão.
JSON_FILES: Tuple[str, ...] = (
    "windows_commands.json",
    "linux_commands.json",
    "freebsd_commands.json",
    "debian_commands.json",
    "fedora_commands.json",
    "git_commands.json",
    "ssh_commands.json",
    "python_commands.json",
    "ferramentas_commands.json",
    "comandos_extras.json",
    "mass_a_f_commands.json",
    "mass_g_m_commands.json",
    "mass_n_s_commands.json",
    "mass_t_z_commands.json",
)
LOCAL_DATA = Path(__file__).resolve().parent / "data" / "commands"


# --------------------------------------------------------------------------- #
# Descarga de JSONs
# --------------------------------------------------------------------------- #
def _is_valid_json(payload: bytes) -> bool:
    try:
        data = json.loads(payload.decode("utf-8-sig"))
        return isinstance(data, dict)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return False


def download_json(base_url: str, filename: str, timeout: int = 15) -> Optional[bytes]:
    """Descarrega um ficheiro JSON. Devolve None em caso de falha."""
    url = f"{base_url.rstrip('/')}/{filename}"
    request = urllib.request.Request(url, headers={"User-Agent": "CommandHelper-setup/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read()
        if not _is_valid_json(payload):
            print(f"  [!] Conteúdo inválido em {url} (não é um JSON de comandos)")
            return None
        return payload
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        print(f"  [!] Falha ao descarregar {url}: {exc}")
        return None


def fetch_commands(
    base_url: str, force: bool = False, timeout: int = 15
) -> Tuple[int, int]:
    """Descarrega todos os JSONs padrão para a pasta de cache.

    Devolve (descarregados, falharam). Se a rede falhar, tenta copiar dos
    JSONs locais incluídos no repositório.
    """
    ensure_dirs()
    downloaded = 0
    failed = 0

    print(f"Pasta de cache: {COMMANDS_DIR}")
    print(f"Pasta de personalizados: {CUSTOM_DIR}")
    print(f"Pasta de binários: {BIN_DIR}")
    print("A descarregar JSONs padrão...")

    for filename in JSON_FILES:
        target = COMMANDS_DIR / filename
        if target.exists() and not force:
            print(f"  [=] {filename}: já existe (use --force para substituir)")
            continue

        payload = download_json(base_url, filename, timeout=timeout)
        if payload is None:
            local = LOCAL_DATA / filename
            if local.is_file():
                payload = local.read_bytes()
                print(f"  [~] {filename}: usando cópia local incluída")
            else:
                print(f"  [x] {filename}: indisponível")
                failed += 1
                continue

        try:
            target.write_bytes(payload)
            downloaded += 1
            print(f"  [+] {filename}: guardado ({len(payload)} bytes)")
        except OSError as exc:
            print(f"  [x] {filename}: erro ao gravar: {exc}")
            failed += 1

    return downloaded, failed


# --------------------------------------------------------------------------- #
# Comando `chelper`
# --------------------------------------------------------------------------- #
def _entrypoint() -> Path:
    return Path(__file__).resolve().parent / "CommandHelper.py"


def _python_cmd() -> str:
    return "python" if os.name == "nt" else "python3"


def _windows_wrapper(entry: Path) -> str:
    return "@echo off\r\n" f'"{_python_cmd()}" "{entry}" %*\r\n'


def _unix_wrapper(entry: Path) -> str:
    return "#!/bin/sh\n" f'exec "{_python_cmd()}" "{entry}" "$@"\n'


def install_wrapper(directory: Optional[Path] = None) -> Optional[Path]:
    """Cria o wrapper ``chelper`` na pasta de binários do utilizador."""
    folder = Path(directory) if directory else BIN_DIR
    entry = _entrypoint()
    wrapper = folder / (APP_NAME + (".cmd" if os.name == "nt" else ""))

    try:
        folder.mkdir(parents=True, exist_ok=True)
        content = _windows_wrapper(entry) if os.name == "nt" else _unix_wrapper(entry)
        wrapper.write_text(content, encoding="ascii" if os.name == "nt" else "utf-8")
        if os.name != "nt":
            wrapper.chmod(wrapper.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

        print(f"Comando instalado: {wrapper}")
        if not is_on_path(folder):
            print(f"[!] Adicione esta pasta ao PATH do sistema:\n{path_instructions()}")
        else:
            print(f"[+] '{folder}' já está no PATH.")
        return wrapper
    except OSError as exc:
        print(f"[!] Não foi possível instalar o comando: {exc}")
        return None


def uninstall_wrapper(directory: Optional[Path] = None) -> bool:
    """Remove o comando previamente instalado."""
    folder = Path(directory) if directory else BIN_DIR
    wrapper = folder / (APP_NAME + (".cmd" if os.name == "nt" else ""))
    try:
        if wrapper.exists():
            wrapper.unlink()
            print(f"Comando removido: {wrapper}")
            return True
        print("Não havia comando instalado.")
    except OSError as exc:
        print(f"[!] Erro ao remover comando: {exc}")
    return False


# --------------------------------------------------------------------------- #
# CLI do setup
# --------------------------------------------------------------------------- #
def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Configura o Command Helper: descarrega JSONs e instala o comando 'chelper'."
    )
    parser.add_argument("--url", default=REPO_RAW, help="URL base dos JSONs padrão.")
    parser.add_argument("--force", action="store_true", help="Substitui JSONs existentes.")
    parser.add_argument(
        "--no-wrapper", action="store_true", help="Não instala o comando 'chelper'."
    )
    parser.add_argument(
        "--install-dir", help="Pasta alternativa para o comando (omissão: ~/.commandhelper/bin)."
    )
    parser.add_argument(
        "--uninstall", action="store_true", help="Remove o comando 'chelper' instalado."
    )
    parser.add_argument("--timeout", type=int, default=15, help="Timeout de rede em segundos.")
    args = parser.parse_args(argv)

    if args.uninstall:
        return 0 if uninstall_wrapper(args.install_dir) else 1

    print("=" * 60)
    print("Command Helper - setup local")
    print(f"Sistema: {sys.platform} | Python: {sys.version.split()[0]}")
    print("=" * 60)

    downloaded, failed = fetch_commands(args.url, args.force, args.timeout)

    if not args.no_wrapper:
        install_wrapper(Path(args.install_dir) if args.install_dir else None)

    print("-" * 60)
    print(f"Concluído: {downloaded} descarregados, {failed} com falha.")
    print("Experimente: chelper --lista  (depois de adicionar a pasta ao PATH)")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
