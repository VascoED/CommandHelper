"""Funções auxiliares do Command Helper.

Tudo aqui é puro (sem efeitos colaterais de rede ou disco) para poder ser
testado isoladamente: detecção de sistema, normalização de nomes e
formatação da saída exibida ao usuário.
"""

from __future__ import annotations

import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

# Aliases de plataforma -> nomes de arquivos JSON padrão.
OS_ALIASES = {
    "win32": ("windows", "windows_commands"),
    "linux": ("linux", "linux_commands", "debian_commands", "fedora_commands"),
    "darwin": ("macos", "macos_commands"),
    "freebsd": ("freebsd", "freebsd_commands"),
    "openbsd": ("openbsd", "openbsd_commands"),
}

# Ferramentas comuns que também têm JSON próprio (git, ssh, etc.).
TOOL_FILES = (
    "git_commands",
    "ssh_commands",
    "python_commands",
    "ferramentas_commands",
    "comandos_extras",
    "mass_a_f_commands",
    "mass_g_m_commands",
    "mass_n_s_commands",
    "mass_t_z_commands",
)


def _detectOS() -> str:
    """Devolve o identificador bruto da plataforma (sys.platform)."""
    return sys.platform


def detect_os() -> str:
    """Nome amigável do sistema operativo atual."""
    return _detectOS()


def command_files_for_platform(platform: Optional[str] = None) -> List[str]:
    """Ficheiros JSON a carregar para a plataforma indicada (ou a atual)."""
    platform = platform or _detectOS()
    filenames = list(OS_ALIASES.get(platform, (platform, f"{platform}_commands")))
    # Ferramentas são comuns a todos os sistemas.
    for tool in TOOL_FILES:
        if tool not in filenames:
            filenames.append(tool)
    return filenames


def normalize_key(text: str) -> str:
    """Normaliza chaves de comandos/argumentos para comparação tolerante.

    ``-path``, ``--path`` e ``path`` passam a ser o mesmo identificador.
    """
    return text.strip().lstrip("-").replace("_", "-").lower()


def find_command(
    name: str, sources: Sequence[Dict[str, Any]]
) -> Optional[Tuple[str, Dict[str, Any]]]:
    """Procura um comando em vários dicionários, devolvendo (nome_real, dados).

    A procura ignora maiúsculas e o prefixo ``-``/``--`` do comando.
    """
    target = normalize_key(name)
    for source in sources:
        if not isinstance(source, dict):
            continue
        for key, value in source.items():
            if normalize_key(str(key)) == target and isinstance(value, dict):
                return str(key), value
    return None


def find_argument(
    command_data: Dict[str, Any], argument: str
) -> Optional[Tuple[str, Dict[str, Any]]]:
    """Procura um argumento dentro dos ``args`` de um comando."""
    args = command_data.get("args", {})
    if not isinstance(args, dict):
        return None
    target = normalize_key(argument)
    for key, value in args.items():
        if normalize_key(str(key)) == target and isinstance(value, dict):
            return str(key), value
    return None


def command_summary(name: str, data: Dict[str, Any]) -> str:
    """Resume um comando numa linha: nome + descrição."""
    description = str(data.get("description") or data.get("how_to_use") or "").strip()
    return f"  {name:<18} {description}" if description else f"  {name}"


def format_argument(name: str, data: Dict[str, Any]) -> str:
    """Formata um argumento individual com descrição e exemplo."""
    lines: List[str] = []
    how = str(data.get("how_to_use") or "").strip()
    example = str(data.get("complete_command_to_use") or "").strip()
    lines.append(f"    {name}")
    if how:
        lines.append(f"        O que faz : {how}")
    if example:
        lines.append(f"        Exemplo   : {example}")
    return "\n".join(lines)


def format_help(
    name: str, data: Dict[str, Any], arguments: Optional[Sequence[str]] = None
) -> str:
    """Monta a ajuda completa de um comando (ou só dos argumentos pedidos)."""
    out: List[str] = []
    description = str(data.get("description") or data.get("how_to_use") or "").strip()
    out.append(f"Comando: {name}")
    if description:
        out.append(f"Descrição: {description}")

    example = str(data.get("complete_command_to_use") or "").strip()
    if example:
        out.append(f"Exemplo: {example}")

    args = data.get("args", {})
    # Ignora metadados internos injetados pela CLI.
    internal = {"_source_file", "source"}
    args = {k: v for k, v in args.items() if k not in internal} if isinstance(args, dict) else args
    if isinstance(args, dict) and args:
        args_to_show: List[Tuple[str, Dict[str, Any]]] = []
        if arguments:
            for wanted in arguments:
                found = find_argument(data, wanted)
                if found and found[0] not in internal:
                    args_to_show.append(found)
                else:
                    out.append(f"(Sem informação para o argumento '{wanted}')")
        else:
            args_to_show = list(args.items())

        if args_to_show:
            out.append("")
            out.append("Argumentos:")
            for arg_name, arg_data in args_to_show:
                out.append(format_argument(arg_name, arg_data))
    return "\n".join(out)


def format_index(commands: Dict[str, Dict[str, Any]]) -> str:
    """Lista todos os comandos disponíveis quando não há argumentos."""
    if not commands:
        return "Nenhum comando carregado. Rode 'python setup.py' primeiro."
    lines = ["Comandos disponíveis:", ""]
    for name in sorted(commands, key=str.lower):
        lines.append(command_summary(name, commands[name]))
    lines.append("")
    lines.append("Use: chelper <comando> [argumentos...]")
    return "\n".join(lines)


def collect_commands(sources: Sequence[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Junta todos os comandos de todas as fontes num único dicionário."""
    collected: Dict[str, Dict[str, Any]] = {}
    for source in sources:
        if isinstance(source, dict):
            for name, data in source.items():
                # A primeira fonte a definir o comando tem precedência:
                # sistema detetado > ferramentas > outros sistemas.
                if isinstance(data, dict) and str(name) not in collected:
                    collected[str(name)] = data
    return collected


def all_command_files(platform: Optional[str] = None) -> List[str]:
    """Todos os ficheiros JSON conhecidos, na ordem de precedência.

    1. Sistema detetado (win32/linux/darwin/freebsd);
    2. Ferramentas comuns (git, ssh, python...);
    3. Restantes sistemas (para permitir consultar qualquer comando);
    4. JSONs personalizados do utilizador (descobertos em tempo de execução).
    """
    platform = platform or _detectOS()
    files: List[str] = []

    # Sistema atual primeiro.
    files.extend(OS_ALIASES.get(platform, (platform, f"{platform}_commands")))

    # Ferramentas comuns a todos os sistemas.
    for tool in TOOL_FILES:
        if tool not in files:
            files.append(tool)

    # Restantes sistemas, para que 'chelper ls' funcione até no Windows.
    for aliases in OS_ALIASES.values():
        for name in aliases:
            if name not in files:
                files.append(name)

    # Personalizados por último (precedência máxima).
    try:
        from core.cache import CUSTOM_CACHE_DIR, CacheSystem

        for custom in CacheSystem.list_cached(CUSTOM_CACHE_DIR):
            if custom not in files:
                files.append(custom)
    except Exception:  # pragma: no cover -personalizados são opcionais
        pass

    return files


def classificar_comando(
    name: str, sources: Sequence[Dict[str, Any]]
) -> str:
    """Diz se o comando veio de um sistema, de uma ferramenta ou do utilizador.

    A classificação é feita pelo nome do ficheiro de origem.
    """
    try:
        from core.cache import CUSTOM_CACHE_DIR, CacheSystem

        custom_names = set(CacheSystem.list_cached(CUSTOM_CACHE_DIR))
    except Exception:  # pragma: no cover
        custom_names = set()

    target = normalize_key(name)
    for source in sources:
        if not isinstance(source, dict):
            continue
        for key, value in source.items():
            if normalize_key(str(key)) == target and isinstance(value, dict):
                meta = value.get("_source_file") or value.get("source")
                if meta:
                    s = str(meta)
                    if s.startswith("mass_") or s in (
                        "ferramentas_commands",
                        "comandos_extras",
                        "git_commands",
                        "ssh_commands",
                        "python_commands",
                    ):
                        return "ferramenta"
                    if s in ("windows_commands", "linux_commands", "debian_commands",
                             "fedora_commands", "freebsd_commands"):
                        return "sistema"
                    return s
                # Tenta inferir pela chave do comando + ferramentas conhecidas.
                base = target.split()[0]
                if base in ("git", "ssh", "scp", "ssh-keygen", "python", "pip"):
                    return "ferramenta"
                if base in ("ls", "cd", "dir", "copy", "where", "grep", "chmod", "pkg", "which"):
                    return "sistema"
                return "personalizado" if target in custom_names else "comando"
    return "desconhecido"
