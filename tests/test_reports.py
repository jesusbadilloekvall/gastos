from datetime import date
from decimal import Decimal

from gastos.models import Movement
from gastos.processor import summarize
from gastos.report_excel import write_excel
from gastos.report_markdown import write_markdown


def test_write_reports(tmp_path):
    movements = [
        Movement(date=date(2024, 2, 1), description="Nomina", amount=Decimal("500")),
        Movement(date=date(2024, 2, 2), description="Compra", amount=Decimal("-20")),
    ]
    summary = summarize(movements)

    excel_path = tmp_path / "resumen_gastos.xlsx"
    md_path = tmp_path / "resumen.md"

    write_excel(excel_path, movements, summary)
    write_markdown(md_path, summary)

    assert excel_path.exists()
    assert md_path.exists()
    assert "Resumen de gastos" in md_path.read_text(encoding="utf-8")
