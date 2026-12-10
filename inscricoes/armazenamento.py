"""Leitura e escrita segura da base tabular em CSV (com proteção contra Formula Injection)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .config import ENCODING_CSV

_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def sanitizar_para_csv(df: pd.DataFrame) -> pd.DataFrame:
    """Neutraliza células de texto que iniciam com prefixos de fórmula no Excel/Calc."""
    copia = df.copy()
    for col in copia.select_dtypes(include=["object", "string"]).columns:
        copia[col] = copia[col].map(
            lambda v: f"'{v}"
            if isinstance(v, str) and v.startswith(_FORMULA_PREFIXES)
            else v
        )
    return copia


def salvar_csv(df: pd.DataFrame, caminho: Path) -> Path:
    """Salva DataFrame em CSV (UTF-8 com BOM e proteção contra Formula Injection)."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    sanitizar_para_csv(df).to_csv(caminho, index=False, encoding=ENCODING_CSV)
    return caminho


def ler_base(caminho: Path) -> pd.DataFrame:
    """Lê a base preservando o protocolo como texto (não perde zeros à esquerda)."""
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"Base não encontrada: {caminho}")
    return pd.read_csv(caminho, dtype={"Protocolo": "string"}, encoding=ENCODING_CSV)
