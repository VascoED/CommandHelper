"""Cache de comandos.

Guarda os arquivos JSON de comandos numa pasta local, com prioridade para
a versão baixada do GitHub pelo ``setup.py``. Nunca depende de bibliotecas
de terceiros para funcionar.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

# Caminhos partilhados (ver core/paths.py).
from core.paths import APP_HOME, COMMANDS_DIR, CUSTOM_DIR  # noqa: F401

# Aliases mantidos por compatibilidade com o código existente.
DEFAULT_CACHE_DIR = COMMANDS_DIR
CUSTOM_CACHE_DIR = CUSTOM_DIR

# Pasta de fallback incluída no repositório (JSONs locais).
LOCAL_CACHE_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "commands"


class CacheSystem:
    """Lê, grava e apaga um arquivo JSON de comandos.

    Parâmetros
    ----------
    name:
        Nome do arquivo sem extensão, por exemplo ``windows_commands``
        ou ``linux_commands``.
    directory:
        Pasta onde o arquivo vive. Por omissão usa ``DEFAULT_CACHE_DIR``.
    """

    EXTENSION = ".json"

    def __init__(self, name: str, directory: Optional[Path] = None) -> None:
        self.name = name
        self.directory = Path(directory) if directory else DEFAULT_CACHE_DIR
        self.path = self.directory / (name + self.EXTENSION)

    # ------------------------------------------------------------------ #
    # API pública
    # ------------------------------------------------------------------ #
    def read(self) -> Dict[str, Any]:
        """Devolve o conteúdo do JSON. Nunca lança se o arquivo estiver ausente."""
        path = self._resolve()
        if path is None:
            return {}
        try:
            # utf-8-sig aceita tanto UTF-8 simples como UTF-8 com BOM
            # (frequentado por Set-Content do PowerShell no Windows).
            with open(path, "r", encoding="utf-8-sig") as filedata:
                data = json.load(filedata)
            return data if isinstance(data, dict) else {}
        except (OSError, json.JSONDecodeError):
            return {}

    def write(self, data: Any) -> bool:
        """Grava ``data`` como JSON indentado. Devolve True em sucesso."""
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            with open(self.path, "w", encoding="utf-8") as filedata:
                json.dump(data, filedata, indent=4, ensure_ascii=False)
                filedata.write("\n")
            return True
        except OSError:
            return False

    def delete(self) -> bool:
        """Apaga o arquivo do cache. Devolve True se existia e foi apagado."""
        try:
            if self.path.exists():
                self.path.unlink()
                return True
        except OSError:
            return False
        return False

    def exists(self) -> bool:
        return self._resolve() is not None

    # ------------------------------------------------------------------ #
    # Métodos de classe / utilitários
    # ------------------------------------------------------------------ #
    @classmethod
    def list_cached(cls, directory: Optional[Path] = None) -> List[str]:
        """Lista os nomes (sem extensão) dos JSONs disponíveis."""
        folder = Path(directory) if directory else DEFAULT_CACHE_DIR
        if not folder.is_dir():
            return []
        return sorted(p.stem for p in folder.glob("*" + cls.EXTENSION))

    @staticmethod
    def merge(*sources: Dict[str, Any]) -> Dict[str, Any]:
        """Junta vários dicionários de comandos (o último sobrescreve o anterior)."""
        merged: Dict[str, Any] = {}
        for source in sources:
            if isinstance(source, dict):
                merged.update(source)
        return merged

    # ------------------------------------------------------------------ #
    # Internos
    # ------------------------------------------------------------------ #
    def _resolve(self) -> Optional[Path]:
        """Prioriza: personalizado > cache descarregado > JSON incluído no repo."""
        custom = CUSTOM_CACHE_DIR / (self.name + self.EXTENSION)
        if custom.is_file():
            return custom
        if self.path.is_file():
            return self.path
        fallback = LOCAL_CACHE_DIR / (self.name + self.EXTENSION)
        if fallback.is_file():
            return fallback
        return None

    def __repr__(self) -> str:  # pragma: no cover - só diagnóstico
        return f"CacheSystem(name={self.name!r}, path={str(self.path)!r})"
