from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Iterable


def detect_delimiter(sample: str) -> str:
    semicolons = sample.count(";")
    commas = sample.count(",")
    if semicolons == commas:
        return ";"
    return ";" if semicolons > commas else ","


def parse_decimal(value: str) -> Decimal:
    normalized = value.strip().replace(" ", "")
    if not normalized:
        return Decimal("0")
    if normalized.count(",") > 0 and normalized.count(".") > 0:
        if normalized.rfind(",") > normalized.rfind("."):
            normalized = normalized.replace(".", "").replace(",", ".")
        else:
            normalized = normalized.replace(",", "")
    elif normalized.count(",") > 0:
        normalized = normalized.replace(",", ".")
    try:
        return Decimal(normalized)
    except InvalidOperation as exc:
        raise ValueError(f"Importe inválido: {value}") from exc


def normalize_header(header: str) -> str:
    return header.strip().lower().replace(" ", "_")


def pick_first(row: dict[str, str], keys: Iterable[str]) -> str:
    for key in keys:
        if key in row and row[key] is not None:
            return row[key]
    return ""
