#!/usr/bin/env python3
"""Builder do Command Helper.

Gera binários ``chelper`` para a plataforma atual com **PyInstaller** e/ou
**Nuitka**, e cria os ficheiros de distribuição (zip/tar.gz) prontos para
publicar nas GitHub Releases — que os instaladores online posteriormente
descartam.

Uso:
    python builder.py                       # PyInstaller + Nuitka (se disponíveis)
    python builder.py --tool pyinstaller    # só PyInstaller
    python builder.py --tool nuitka         # só Nuitka
    python builder.py --skip-build          # só empacota o que já existe
    python builder.py --clean               # limpa antes de gerar
    python builder.py --check               # verifica ferramentas instaladas

Saída:
    dist/chelper-<sistema>-<arch>-<tool>.<zip|tar.gz>
    dist/chelper-<sistema>-<arch>-<tool>/  (pasta com o binário)

Requer: Python 3.7+, pip, e pelo menos um dos empacotadores:
    pip install pyinstaller
    pip install nuitka
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from core.paths import APP_NAME, REPO_URL

ROOT = Path(__file__).resolve().parent
ENTRY = ROOT / "CommandHelper.py"
DIST = ROOT / "dist"
BUILD = ROOT / "build"

PLATFORM = "windows" if os.name == "nt" else "linux"
ARCH = "x86_64" if platform.machine() in ("AMD64", "x86_64") else platform.machine().lower()
EXT = ".exe" if os.name == "nt" else ""


def _binary_name(tool: str) -> str:
    return f"{APP_NAME}-{tool}{EXT}"


def _package_name(tool: str) -> str:
    suffix = "zip" if os.name == "nt" else "tar.gz"
    return f"{APP_NAME}-{PLATFORM}-{ARCH}-{tool}.{suffix}"


def _run(cmd: List[str], **kwargs) -> bool:
    print("\n>>> " + " ".join(str(c) for c in cmd))
    try:
        subprocess.run([str(c) for c in cmd], check=True, cwd=ROOT, **kwargs)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"[!] Falha: {exc}")
        return False


def _tool_available(name: str) -> bool:
    return shutil.which(name) is not None or _module_available(name)


def _module_available(name: str) -> bool:
    try:
        __import__(name)
        return True
    except ImportError:
        return False


def check_tools() -> Dict[str, bool]:
    """Verifica empacotadores e dependências."""
    print("=" * 60)
    print("Command Helper - verificação do builder")
    print(f"Plataforma : {PLATFORM} ({ARCH})")
    print(f"Python     : {sys.version.split()[0]}")
    print(f"Entrada    : {ENTRY}")
    print(f"Repositório: {REPO_URL}")
    print("=" * 60)
    status = {
        "python": True,
        "pyinstaller": _tool_available("PyInstaller") or _tool_available("pyinstaller"),
        "nuitka": _tool_available("nuitka"),
    }
    for name, ok in status.items():
        print(f"  [{'OK' if ok else 'FALTA'}] {name}")
    print("\nInstalar: pip install pyinstaller nuitka")
    return status


def install_deps(tools: List[str]) -> bool:
    """Instala os empacotadores selecionados via pip (se faltarem)."""
    missing = []
    for t in tools:
        mod = "PyInstaller" if t == "pyinstaller" else "nuitka"
        if not _module_available(mod):
            missing.append(t)
    if not missing:
        print("[+] Todas as dependências já estão instaladas.")
        return True
    print(f"[+] A instalar dependências: {', '.join(missing)}")
    return _run([sys.executable, "-m", "pip", "install", *missing])


def clean() -> None:
    """Remove artefactos anteriores."""
    print("[*] A limpar artefactos anteriores...")
    for folder in (DIST, BUILD):
        if folder.exists():
            shutil.rmtree(folder, ignore_errors=True)
    for spec in ROOT.glob("*.spec"):
        try:
            spec.unlink()
        except OSError:
            pass


def build_pyinstaller() -> Optional[Path]:
    """Gera binário com PyInstaller (one-file, sem consola extra)."""
    print("\n=== PyInstaller ===")
    if not (_module_available("PyInstaller") or _module_available("pyinstaller")):
        print("[!] PyInstaller não instalado. Rode: pip install pyinstaller")
        return None
    out = _binary_name("pyinstaller")
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--noconfirm",
        "--clean",
        "--name", Path(out).stem,
        "--distpath", str(DIST / "pyinstaller"),
        "--workpath", str(BUILD / "pyinstaller"),
        "--specpath", str(BUILD / "pyinstaller"),
        "--add-data", f"{ROOT / 'data' / 'commands'}{os.pathsep}data/commands",
        str(ENTRY),
    ]
    if not _run(cmd):
        return None
    produced = DIST / "pyinstaller" / out
    return produced if produced.exists() else None


def build_nuitka() -> Optional[Path]:
    """Gera binário com Nuitka (onefile)."""
    print("\n=== Nuitka ===")
    if not _module_available("nuitka"):
        print("[!] Nuitka não instalado. Rode: pip install nuitka")
        return None
    out = _binary_name("nuitka")
    cmd = [
        sys.executable, "-m", "nuitka",
        "--onefile",
        "--assume-yes-for-downloads",
        "--output-filename", out,
        "--output-dir", str(DIST / "nuitka"),
        "--include-data-dir", f"{ROOT / 'data' / 'commands'}=data/commands",
        str(ENTRY),
    ]
    if not _run(cmd):
        return None
    produced = DIST / "nuitka" / out
    return produced if produced.exists() else None


def package(binary: Path, tool: str) -> Optional[Path]:
    """Cria o arquivo de distribuição para Release."""
    print(f"\n=== Empacotar {tool} ===")
    folder = DIST / f"{APP_NAME}-{PLATFORM}-{ARCH}-{tool}"
    if folder.exists():
        shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True, exist_ok=True)

    # Binário com nome canónico (o instalador procura `chelper` / `chelper.exe`).
    canonical = APP_NAME + EXT
    shutil.copy2(binary, folder / canonical)
    if os.name != "nt":
        (folder / canonical).chmod(0o755)
    # Um fallback local simples (setup.py e core) caso o binário não funcione.
    for item in ("setup.py", "CommandHelper.py", "core", "data", "README.md"):
        src = ROOT / item
        if src.is_dir():
            shutil.copytree(src, folder / item, dirs_exist_ok=True)
        elif src.exists():
            shutil.copy2(src, folder / item)

    package_path = DIST / _package_name(tool)
    if os.name == "nt":
        with zipfile.ZipFile(package_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in folder.rglob("*"):
                if f.is_file():
                    zf.write(f, f.relative_to(folder))
    else:
        with tarfile.open(package_path, "w:gz") as tf:
            for f in folder.rglob("*"):
                if f.is_file():
                    tf.add(f, arcname=str(f.relative_to(folder)))

    print(f"[+] Pacote: {package_path} ({package_path.stat().st_size} bytes)")
    return package_path


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Gera binários e pacotes de Release do Command Helper.")
    parser.add_argument("--tool", choices=("pyinstaller", "nuitka"), help="Empacotador a usar.")
    parser.add_argument("--check", action="store_true", help="Apenas verifica as dependências.")
    parser.add_argument("--install-deps", action="store_true", help="Instala empacotadores com pip.")
    parser.add_argument("--clean", action="store_true", help="Limpa artefactos antes de gerar.")
    parser.add_argument("--skip-build", action="store_true", help="Não recompila; apenas empacota.")
    args = parser.parse_args(argv)

    if args.check:
        check_tools()
        return 0

    if args.clean:
        clean()

    tools: List[str] = [args.tool] if args.tool else ["pyinstaller", "nuitka"]
    if args.install_deps:
        if not install_deps(tools):
            return 1

    DIST.mkdir(parents=True, exist_ok=True)
    built: List[Tuple[str, Path]] = []

    if not args.skip_build:
        for tool in tools:
            binary = build_pyinstaller() if tool == "pyinstaller" else build_nuitka()
            if binary:
                built.append((tool, binary))

    if args.skip_build:
        for tool in tools:
            expected = DIST / tool / _binary_name(tool)
            if expected.exists():
                built.append((tool, expected))

    if not built:
        print("\n[!] Nenhum binário gerado. Instale PyInstaller/Nuitka e tente de novo.")
        return 1

    for tool, binary in built:
        package(binary, tool)

    print("\n" + "=" * 60)
    print("Concluído. Publique os ficheiros em dist/ nas GitHub Releases:")
    print(f"  {REPO_URL}/releases/new")
    print("Os instaladores online irão descartá-los automaticamente.")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
