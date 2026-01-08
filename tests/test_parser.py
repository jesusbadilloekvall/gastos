from pathlib import Path
from decimal import Decimal

from gastos.parser import parse_csv


def test_parse_csv_semicolon(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text(
        "fecha;concepto;importe\n01/01/2024;Cafe;-2,50\n",
        encoding="utf-8",
    )
    movements = parse_csv(path)
    assert len(movements) == 1
    assert movements[0].amount == Decimal("-2.50")
    assert movements[0].description == "Cafe"


def test_parse_csv_comma(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text(
        "fecha,descripcion,importe\n02/01/2024,Nomina,1500.00\n",
        encoding="utf-8",
    )
    movements = parse_csv(path)
    assert movements[0].amount == Decimal("1500.00")
