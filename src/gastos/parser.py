from __future__ import annotations

import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from .models import Movement
from .utils import detect_delimiter, normalize_header, parse_decimal, pick_first

DATE_KEYS = ["fecha", "fecha_operacion", "fecha_valor", "f_operacion"]
DESC_KEYS = ["concepto", "descripcion", "detalle", "movimiento"]
AMOUNT_KEYS = ["importe", "cantidad", "monto", "importe_eur", "importe_euros"]


def _normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {normalize_header(key): value for key, value in row.items()}


def parse_date(value: str) -> datetime.date:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Fecha vacía")
    return datetime.strptime(cleaned, "%d/%m/%Y").date()


def parse_csv(path: Path) -> list[Movement]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.readline()
        if not sample:
            return []
        delimiter = detect_delimiter(sample)
        handle.seek(0)
        reader = csv.DictReader(handle, delimiter=delimiter)
        movements: list[Movement] = []
        for raw_row in reader:
            row = _normalize_row(raw_row)
            date_value = pick_first(row, DATE_KEYS)
            desc_value = pick_first(row, DESC_KEYS)
            amount_value = pick_first(row, AMOUNT_KEYS)
            if not any([date_value, desc_value, amount_value]):
                continue
            movement_date = parse_date(date_value)
            description = desc_value.strip() or "Sin concepto"
            amount = parse_decimal(amount_value)
            movements.append(
                Movement(date=movement_date, description=description, amount=amount)
            )
        return movements


def load_movements(paths: list[Path]) -> list[Movement]:
    movements: list[Movement] = []
    for path in paths:
        movements.extend(parse_csv(path))
    return movements
