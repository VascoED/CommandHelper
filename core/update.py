"""Atualização automática dos JSONs padrão.

Regras:
- Só verifica de tempos em tempos (TTL, por omissão 7 dias).
- Usa o mesmo URL base do ``setup.py``.
- Nunca interrompe o utilizador: falhas de rede são silenciosas.
- Grava um selo de última verificação em ``~/.commandhelper/.last_update``.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import List, Tuple

from core.paths import APP_HOME, REPO_RAW

from core.cache import DEFAULT_CACHE_DIR, LOCAL_CACHE_DIR, CacheSystem

DEFAULT_TTL_SECONDS = 7 * 24 * 60 * 60  # 7 dias
STAMP_FILE = APP_HOME / ".last_update"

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


def _last_check() -> float:
    try:
        return float(STAMP_FILE.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return 0.0


def _write_stamp() -> None:
    try:
        STAMP_FILE.parent.mkdir(parents=True, exist_ok=True)
        STAMP_FILE.write_text(str(time.time()), encoding="utf-8")
    except OSError:
        pass


def _valid(payload: bytes) -> bool:
    try:
        return isinstance(json.loads(payload.decode("utf-8")), dict)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return False


def _fetch(filename: str, timeout: int = 5) -> bytes | None:
    url = f"{REPO_RAW.rstrip('/')}/{filename}"
    request = urllib.request.Request(url, headers={"User-Agent": "CommandHelper-auto/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = response.read()
        return payload if _valid(payload) else None
    except (urllib.error.URLError, OSError, TimeoutError):
        return None


def auto_update_if_needed(force: bool = False, ttl: int = DEFAULT_TTL_SECONDS,
                          timeout: int = 5) -> int:
    """Atualiza o cache se ele estiver desatualizado.

    Devolve o número de ficheiros atualizados. Silencioso em caso de falha.
    """
    now = time.time()
    if not force and (now - _last_check()) < ttl:
        return 0

    DEFAULT_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    updated = 0
    for filename in JSON_FILES:
        payload = _fetch(filename, timeout=timeout)
        if payload is None:
            continue
        target = DEFAULT_CACHE_DIR / filename
        try:
            existing = target.read_bytes() if target.exists() else b""
        except OSError:
            existing = b""
        if existing != payload:
            try:
                target.write_bytes(payload)
                updated += 1
            except OSError:
                pass

    _write_stamp()
    return updated
