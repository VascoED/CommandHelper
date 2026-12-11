#!/usr/bin/env python3
"""Command Helper (``chelper``).

Uso:
    chelper                            -> lista todos os comandos disponíveis
    chelper <comando>                  -> mostra como usar o comando e exemplos
    chelper <comando> <argumentos...>  -> mostra só os argumentos pedidos

Exemplos:
    chelper ls -l -a
    chelper git clone
    chelper ssh -p
    chelper dir /b

Detecção automática
-------------------
O comando é procurado primeiro nos JSONs do sistema detetado, depois nas
ferramentas (git, ssh, python...), depois nos JSONs personalizados do
utilizador e, por fim, em todos os restantes. Não é preciso dizer se é
"sistema" ou "ferramenta": a ferramenta descobre sozinha.

Atualização automática
----------------------
Os JSONs são descarregados do GitHub pelo setup.py. Ao rodar, se o cache
estiver desatualizado (mais de N dias), a ferramenta atualiza-o
automaticamente em segundo plano (silencioso, sem falhar se não houver rede).
Use ``--check`` para forçar a verificação ou ``--offline`` para a ignorar.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, List, Optional

# No Windows o console pode usar cp1252; força UTF-8 para não falhar ao
# imprimir comandos com caracteres não-ASCII.
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # pragma: no cover - consoles muito antigos
        pass

from core.cache import (
    CUSTOM_CACHE_DIR,
    DEFAULT_CACHE_DIR,
    CacheSystem,
)
from core.helper import (
    all_command_files,
    classificar_comando,
    collect_commands,
    detect_os,
    find_command,
    format_help,
    format_index,
)
from core.update import auto_update_if_needed


# --------------------------------------------------------------------------- #
# Carga de fontes
# --------------------------------------------------------------------------- #
def _load_file(filename: str) -> Dict:
    return CacheSystem(filename).read()


def load_sources(platform: Optional[str] = None) -> List[Dict]:
    """Carrega JSONs do sistema, ferramentas e personalizados, sem duplicados.

    A ordem importa: sistema primeiro, depois ferramentas, depois
    personalizados (que podem sobrescrever os padrão) e finalmente os
    restantes sistemas, para permitir consultar qualquer comando.
    """
    sources: List[Dict] = []
    seen = set()
    for filename in all_command_files(platform):
        if filename in seen:
            continue
        seen.add(filename)
        data = _load_file(filename)
        if data:
            sources.append((filename, data))

    # Personalizados entram PRIMEIRO: em collect_commands a primeira fonte
    # a definir um comando ganha, por isso têm precedência máxima.
    custom_names = set(CacheSystem.list_cached(CUSTOM_CACHE_DIR))
    custom = [(f, d) for f, d in sources if f in custom_names]
    standard = [(f, d) for f, d in sources if f not in custom_names]
    ordered = custom + standard

    # Injeta a origem em cada comando para classificação exata.
    result: List[Dict] = []
    for filename, data in ordered:
        tagged = {
            name: ({**value, "_source_file": filename} if isinstance(value, dict) else value)
            for name, value in data.items()
        }
        result.append(tagged)
    return result


# --------------------------------------------------------------------------- #
# Parsing manual (aceita argumentos começando por '-')
# --------------------------------------------------------------------------- #
def parse_args(argv: List[str]) -> Dict:
    """Parser simples que não interpreta '-x' como opção, a menos que seja
    uma das opções globais reconhecidas antes do comando.
    """
    options = {
        "comando": None,
        "argumentos": [],
        "lista": False,
        "plataforma": None,
        "offline": False,
        "check": False,
        "info": False,
    }
    i = 0
    while i < len(argv):
        token = argv[i]
        if options["comando"] is None:
            if token in ("-h", "--help"):
                options["info"] = "help"
            elif token == "--lista":
                options["lista"] = True
            elif token == "--offline":
                options["offline"] = True
            elif token == "--check":
                options["check"] = True
            elif token == "--plataforma" and i + 1 < len(argv):
                options["plataforma"] = argv[i + 1]
                i += 1
            elif token.startswith("--plataforma="):
                options["plataforma"] = token.split("=", 1)[1]
            else:
                options["comando"] = token
        else:
            options["argumentos"].append(token)
        i += 1
    return options


HELP_TEXT = """chelper - ajudante de comandos

Uso:
  chelper                            Lista todos os comandos disponíveis
  chelper <comando>                  Explica o comando com exemplos
  chelper <comando> <argumentos...>  Explica só esses argumentos

Opções globais (antes do comando):
  --lista            Lista todos os comandos
  --plataforma NAME  Força uma plataforma (win32, linux, darwin, freebsd)
  --offline          Não verifica atualizações automáticas
  --check            Força verificação de atualizações agora

Exemplos:
  chelper ls -l -a
  chelper git clone
  chelper ssh -p
  chelper dir /b
"""


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main(argv: Optional[List[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    opts = parse_args(argv)

    if opts["info"] == "help":
        print(HELP_TEXT)
        return 0

    # Atualização automática (silenciosa, falha nunca interrompe).
    # --offline tem precedência sobre --check.
    if not opts["offline"]:
        auto_update_if_needed(force=opts["check"])

    sources = load_sources(opts["plataforma"])
    commands = collect_commands(sources)

    if opts["lista"] or not opts["comando"]:
        print(format_index(commands))
        print(f"\n[ plataforma detetada: {detect_os()} | cache: {DEFAULT_CACHE_DIR} ]")
        print(f"[ personalizados: {CUSTOM_CACHE_DIR} ]")
        return 0

    found = find_command(opts["comando"], sources)
    if not found:
        print(f"Comando '{opts['comando']}' não encontrado.")
        print("Rode 'chelper --lista' para ver os comandos disponíveis.")
        return 1

    real_name, data = found
    origem = classificar_comando(real_name, sources)
    print(f"[ origem: {origem} ]")
    print(format_help(real_name, data, opts["argumentos"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
