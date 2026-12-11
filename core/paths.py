"""Caminhos partilhados por todo o Command Helper.

Uma única fonte de verdade para as pastas da aplicação, usada pelo setup,
pelo instalador online, pelo builder e pela própria CLI.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import List

# Pasta raiz de todos os dados do utilizador.
APP_HOME = Path.home() / ".commandhelper"

# JSONs padrão descarregados do GitHub (cache).
COMMANDS_DIR = APP_HOME / "commands"

# JSONs personalizados do utilizador (precedência máxima).
CUSTOM_DIR = APP_HOME / "custom"

# Pasta onde o comando `chelper` é instalado.
BIN_DIR = APP_HOME / "bin"

# Nome do executável (sem extensão).
APP_NAME = "chelper"

# Repositório de origem.
REPO_OWNER = "VascoED"
REPO_NAME = "CommandHelper"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"
REPO_API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
REPO_RAW = f"{REPO_URL}/main/data/commands"


def ensure_dirs() -> None:
    """Cria todas as pastas necessárias."""
    for folder in (APP_HOME, COMMANDS_DIR, CUSTOM_DIR, BIN_DIR):
        folder.mkdir(parents=True, exist_ok=True)


def is_on_path(folder: Path | None = None) -> bool:
    """Verifica se a pasta de binários já está no PATH do utilizador."""
    folder = folder or BIN_DIR
    entries = [Path(p).resolve() for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    return folder.resolve() in entries


def path_instructions() -> str:
    """Instruções para adicionar BIN_DIR ao PATH, por sistema."""
    if os.name == "nt":
        return (
            f"Windows: Definicoes do sistema -> Variaveis de ambiente -> Path -> Novo -> {BIN_DIR}\n"
            f"Ou, em PowerShell (sessão atual): $env:PATH += ';{BIN_DIR}'\n"
            f"Ou, permanente: [Environment]::SetEnvironmentVariable('Path', "
            f"$env:Path + ';{BIN_DIR}', 'User')"
        )
    shell_rc = Path.home() / ".bashrc"
    return (
        f"Linux/FreeBSD: echo 'export PATH=\"$PATH:{BIN_DIR}\"' >> {shell_rc}\n"
        f"Depois rode: source {shell_rc}"
    )


def binary_name() -> str:
    """Nome do binário para a plataforma atual."""
    if os.name == "nt":
        return f"{APP_NAME}.exe"
    return APP_NAME


def release_asset_name(tool: str) -> str:
    """Nome do asset de Release para a plataforma e empacotador atuais."""
    import sys

    platform = "windows" if os.name == "nt" else "linux"
    arch = "x86_64"
    return f"{APP_NAME}-{platform}-{arch}-{tool}.{'zip' if os.name == 'nt' else 'tar.gz'}"
