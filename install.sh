#!/bin/sh
# Instalador online do Command Helper (Linux / FreeBSD / macOS).
#
# Estratégia:
#   1. Tenta descarregar um binário de uma GitHub Release (PyInstaller, depois Nuitka).
#   2. Se não houver binário, descarrega o source code (zip) e instala via Python.
#   3. Instala o comando em ~/.commandhelper/bin e avisa se não estiver no PATH.
#
# Uso:
#   curl -fsSL https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.sh | sh
#   sh install.sh --force        # substitui instalação anterior
#   sh install.sh --source      # força instalação via source
#   sh install.sh --no-path     # não altera ficheis de shell
#   sh install.sh --uninstall   # remove o comando (e pergunta sobre os dados)

set -eu

REPO="VascoED/CommandHelper"
RAW="https://raw.githubusercontent.com/${REPO}/main"
API="https://api.github.com/repos/${REPO}"
APP="chelper"
HOME_DIR="${HOME}"
APP_HOME="${HOME_DIR}/.commandhelper"
BIN_DIR="${APP_HOME}/bin"
COMMANDS_DIR="${APP_HOME}/commands"
CUSTOM_DIR="${APP_HOME}/custom"
TMP_DIR="${TMPDIR:-/tmp}/chelper-install-$$"
FORCE=0
SOURCE_ONLY=0
NO_PATH=0
UNINSTALL=0
KEEP_DATA=0

for arg in "$@"; do
    case "$arg" in
        --force) FORCE=1 ;;
        --source) SOURCE_ONLY=1 ;;
        --no-path) NO_PATH=1 ;;
        --uninstall) UNINSTALL=1 ;;
        --keep-data) KEEP_DATA=1 ;;
        *) echo "Opção desconhecida: $arg" >&2; exit 1 ;;
    esac
done

log() { printf '%s\n' "$*"; }
fail() { printf 'ERRO: %s\n' "$*" >&2; exit 1; }

cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT INT TERM

mkdir -p "$TMP_DIR" "$BIN_DIR" "$COMMANDS_DIR" "$CUSTOM_DIR"

detect_platform() {
    OS="$(uname -s | tr '[:upper:]' '[:lower:]')"
    case "$OS" in
        linux*) echo "linux" ;;
        freebsd*) echo "freebsd" ;;
        darwin*) echo "darwin" ;;
        *) echo "$OS" ;;
    esac
}

PLATFORM="$(detect_platform)"
ARCH="$(uname -m)"
case "$ARCH" in
    x86_64|amd64) ARCH="x86_64" ;;
    aarch64|arm64) ARCH="aarch64" ;;
esac
log "[*] Plataforma detetada: ${PLATFORM}-${ARCH}"

have() { command -v "$1" >/dev/null 2>&1; }

download() {
    url="$1"; out="$2"
    if have curl; then
        curl -fsSL "$url" -o "$out" && return 0
    elif have wget; then
        wget -q -O "$out" "$url" && return 0
    fi
    return 1
}

# --- 1. Tentar binário de Release -------------------------------------------
install_binary() {
    tool="$1"
    asset="${APP}-${PLATFORM}-${ARCH}-${tool}.tar.gz"
    url="https://github.com/${REPO}/releases/latest/download/${asset}"
    archive="${TMP_DIR}/${asset}"

    log "[*] A tentar binário (${tool}): ${asset}"
    if ! download "$url" "$archive"; then
        return 1
    fi

    mkdir -p "${TMP_DIR}/${tool}"
    if ! tar -xzf "$archive" -C "${TMP_DIR}/${tool}" 2>/dev/null; then
        return 1
    fi

    binary="$(find "${TMP_DIR}/${tool}" -type f -name "$APP" -perm -u+x 2>/dev/null | head -n 1)"
    [ -n "$binary" ] || binary="$(find "${TMP_DIR}/${tool}" -type f -name "$APP" 2>/dev/null | head -n 1)"
    [ -n "$binary" ] || return 1

    chmod +x "$binary"
    cp "$binary" "${BIN_DIR}/${APP}"
    chmod +x "${BIN_DIR}/${APP}"
    cp "${BIN_DIR}/${APP}" "${BIN_DIR}/chelp"
    chmod +x "${BIN_DIR}/chelp"
    log "[+] Binário instalado: ${BIN_DIR}/${APP} (alias: chelp)"
    install_bridges "${BIN_DIR}/${APP}"
    return 0
}

# Cria wrappers em pastas do PATH atual, para função imediata sem reabrir terminal.
install_bridges() {
    launcher="$1"
    for dir in $(printf '%s' "$PATH" | tr ':' '\n'); do
        [ -d "$dir" ] || continue
        case "$dir" in
            */.local/bin|*/bin|*/.cargo/bin|*/.dotnet/tools|*/.bun/bin) ;;
            *) continue ;;
        esac
        for alias in "$APP" chelp; do
            bridge="${dir}/${alias}"
            [ "$bridge" = "$launcher" ] && continue
            printf '#!/bin/sh\nexec "%s" "$@"\n' "$launcher" > "$bridge" 2>/dev/null || continue
            chmod +x "$bridge" 2>/dev/null || true
            log "[+] Reconhecido já nesta sessão: ${bridge}"
        done
    done
}

# --- 2. Fallback: source code ------------------------------------------------
install_source() {
    log "[*] A descarregar source code do GitHub..."
    archive="${TMP_DIR}/source.tar.gz"
    url="https://github.com/${REPO}/archive/refs/heads/main.tar.gz"
    download "$url" "$archive" || fail "Não foi possível descarregar o source code."
    tar -xzf "$archive" -C "$TMP_DIR" || fail "Falha ao extrair o source code."
    SRC="$(find "$TMP_DIR" -maxdepth 1 -type d -name 'CommandHelper-*' | head -n 1)"
    [ -n "$SRC" ] || fail "Estrutura de source inesperada."

    # JSONs locais servem de fallback se o download remoto falhar.
    if [ -d "${SRC}/data/commands" ]; then
        cp -R "${SRC}/data/commands/." "${COMMANDS_DIR}/" 2>/dev/null || true
    fi

    launcher="${BIN_DIR}/${APP}"
    printf '#!/bin/sh\nexec python3 "%s/CommandHelper.py" "$@"\n' "$SRC" > "$launcher"
    chmod +x "$launcher"
    # O source fica em ~/.commandhelper/source para sobreviver ao reboot.
    mkdir -p "${APP_HOME}/source"
    cp -R "${SRC}/." "${APP_HOME}/source/"
    printf '#!/bin/sh\nexec python3 "%s/source/CommandHelper.py" "$@"\n' "$APP_HOME" > "$launcher"
    chmod +x "$launcher"
    cp "$launcher" "${BIN_DIR}/chelp"
    chmod +x "${BIN_DIR}/chelp"
    install_bridges "$launcher"
    log "[+] Instalado via source: ${launcher} (alias: chelp)"
    log "[*] A configurar JSONs padrão com setup.py..."
    (cd "${APP_HOME}/source" && python3 setup.py --no-wrapper) || log "[!] setup.py falhou; JSONs locais já copiados."
}

# --- PATH --------------------------------------------------------------------
add_to_path() {
    [ "$NO_PATH" -eq 1 ] && return 0
    case ":${PATH}:" in
        *":${BIN_DIR}:"*) log "[+] ${BIN_DIR} já está no PATH."; return 0 ;;
    esac
    line="export PATH=\"\$PATH:${BIN_DIR}\""
    rc="${HOME_DIR}/.bashrc"
    [ -f "${HOME_DIR}/.zshrc" ] && rc="${HOME_DIR}/.zshrc"
    if ! grep -Fq "$BIN_DIR" "$rc" 2>/dev/null; then
        printf '\n# Command Helper\n%s\n' "$line" >> "$rc"
        log "[+] Adicionado ao PATH em ${rc}. Rode: source ${rc}"
    fi
}

# --- Desinstalação ------------------------------------------------------------
uninstall_app() {
    log "[*] A desinstalar o Command Helper..."
    removed=0
    # Pasta principal + pastas do PATH atual (pontes e aliases).
    dirs="${BIN_DIR}"
    for dir in $(printf '%s' "$PATH" | tr ':' '\n'); do
        [ -d "$dir" ] || continue
        case " ${dirs} " in *" ${dir} "*) ;; *) dirs="${dirs} ${dir}" ;; esac
    done
    for dir in $dirs; do
        for name in "$APP" chelp "$APP.cmd" "chelp.cmd"; do
            target="${dir}/${name}"
            if [ -e "$target" ]; then
                rm -f "$target"
                log "[+] Removido: $target"
                removed=1
            fi
        done
    done

    if [ "$KEEP_DATA" -eq 1 ]; then
        log "[*] Dados mantidos (--keep-data): ${APP_HOME}"
    else
        printf 'Remover tambem os dados e comandos personalizados em %s? [s/N] ' "$APP_HOME"
        read -r answer || answer=""
        case "$answer" in
            s|S|sim|SIM|Sim|y|Y|yes|YES)
                rm -rf "$COMMANDS_DIR" "$CUSTOM_DIR" "${APP_HOME}/source" "$BIN_DIR" "$APP_HOME"
                log "[+] Dados removidos: ${APP_HOME}"
                # Remove a linha do PATH dos ficheis de shell do utilizador.
                for rc in "${HOME_DIR}/.bashrc" "${HOME_DIR}/.zshrc" "${HOME_DIR}/.profile"; do
                    if [ -f "$rc" ]; then
                        sed -i.bak "/${APP_HOME//\//\\/}/d" "$rc" 2>/dev/null || true
                        rm -f "${rc}.bak"
                    fi
                done
                log "[+] Entrada removida do PATH."
                ;;
            *) log "[*] Dados mantidos: ${APP_HOME}" ;;
        esac
    fi

    [ "$removed" -eq 0 ] && log "[*] Não havia comando instalado."
    log "[+] Desinstalação concluída."
}

# --- Execução ----------------------------------------------------------------
if [ "$UNINSTALL" -eq 1 ]; then
    uninstall_app
    exit 0
fi

if [ "$FORCE" -eq 1 ]; then
    rm -f "${BIN_DIR}/${APP}"
fi

if [ "$SOURCE_ONLY" -eq 0 ]; then
    if install_binary pyinstaller || install_binary nuitka; then
        add_to_path
        log "[+] Instalação concluída (binário). Teste: ${APP} --lista"
        exit 0
    fi
    log "[*] Sem binário disponível na Release; a usar source code."
fi

install_source
add_to_path
log "[+] Instalação concluída (source). Teste: ${APP} --lista"
