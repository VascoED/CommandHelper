#!/bin/bash
# Build do Command Helper em Fedora / Linux (feito para rodar no servidor SSH).
#
# Fluxo:
#   1. Instala dependências do sistema (dnf no Fedora; apt/yum/dnf nos outros).
#   2. Cria/atualiza .venv e instala pyinstaller + nuitka.
#   3. Compila os binários com builder.py.
#   4. Mostra como descarregar os assets via scp e como publicar na Release.
#
# Uso no servidor Fedora:
#   chmod +x build.sh
#   ./build.sh                 # PyInstaller + Nuitka
#   ./build.sh --tool pyinstaller
#   ./build.sh --deps-only     # só instala dependências

set -euo pipefail

cd "$(dirname "$0")"

TOOL=""
DEPS_ONLY=0
for arg in "$@"; do
    case "$arg" in
        --tool) TOOL="$2"; shift 2 ;;
        --deps-only) DEPS_ONLY=1 ;;
        *) echo "Opção desconhecida: $arg" >&2; exit 1 ;;
    esac
done

log() { printf '\n[*] %s\n' "$*"; }
ok()  { printf '    [+] %s\n' "$*"; }

# --- 1. Dependências do sistema ---------------------------------------------
log "A verificar sistema e dependências..."
if command -v dnf >/dev/null 2>&1; then
    PM="dnf"
elif command -v microdnf >/dev/null 2>&1; then
    PM="microdnf"
elif command -v yum >/dev/null 2>&1; then
    PM="yum"
elif command -v apt-get >/dev/null 2>&1; then
    PM="apt"
else
    PM="unknown"
fi
ok "Gestor de pacotes: $PM"

if [ "$PM" = "dnf" ] || [ "$PM" = "microdnf" ] || [ "$PM" = "yum" ]; then
    if command -v sudo >/dev/null 2>&1; then SUDO=sudo; else SUDO=""; fi
    $SUDO $PM install -y python3 python3-devel python3-pip gcc zlib-devel 2>/dev/null || \
        ok "Alguns pacotes já estavam instalados ou não foram encontrados."
elif [ "$PM" = "apt" ]; then
    if command -v sudo >/dev/null 2>&1; then SUDO=sudo; else SUDO=""; fi
    $SUDO apt-get update -qq && \
    $SUDO apt-get install -y python3 python3-dev python3-pip python3-venv build-essential zlib1g-dev
fi

# --- 2. venv e dependências Python ------------------------------------------
log "A preparar ambiente virtual..."
if [ ! -x .venv/bin/python ]; then
    python3 -m venv .venv
fi
PY=".venv/bin/python"
$PY -m pip install --upgrade pip -q
$PY -m pip install pyinstaller nuitka -q
ok "pyinstaller + nuitka instalados no .venv"

if [ "$DEPS_ONLY" -eq 1 ]; then
    ok "Apenas dependências instaladas. Rode ./build.sh para compilar."
    exit 0
fi

# --- 3. Compilar ------------------------------------------------------------
log "A compilar binários..."
if [ -n "$TOOL" ]; then
    $PY builder.py --tool "$TOOL"
else
    $PY builder.py
fi

# --- 4. Resultado e instruções ----------------------------------------------
log "Assets gerados em dist/:"
ls -lh dist/*.tar.gz dist/*.zip 2>/dev/null || true

echo
echo "======================================================================"
echo "Para descarregar para o seu Windows, rode NO SEU WINDOWS (PowerShell):"
echo
echo "  scp user@SEU-SERVIDOR:/caminho/CommandHelper/dist/*.tar.gz C:\\temp\\"
echo
echo "Para publicar na Release do GitHub, rode aqui no servidor:"
echo
echo "  $PY release.py --tag v1.0.0"
echo
echo "Ou, se o gh cli não estiver autenticado:"
echo "  $PY release.py --tag v1.0.0 --dry-run"
echo "======================================================================"
