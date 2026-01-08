from __future__ import annotations

from decimal import Decimal
from pathlib import Path

from .models import ReportSummary


def _format_decimal(value: Decimal) -> str:
    return f"{value:.2f}"


def write_markdown(output_path: Path, summary: ReportSummary) -> None:
    lines: list[str] = [
        "# Resumen de gastos",
        "",
        "## Totales",
        "",
        f"- **Ingresos:** {_format_decimal(summary.total_income)}",
        f"- **Gastos:** {_format_decimal(summary.total_expenses)}",
        f"- **Balance:** {_format_decimal(summary.net_total)}",
        "",
        "## Por mes",
        "",
        "| Mes | Ingresos | Gastos | Balance |",
        "| --- | ---: | ---: | ---: |",
    ]

    for month in summary.monthly:
        lines.append(
            "| {month} | {income} | {expenses} | {net} |".format(
                month=month.month,
                income=_format_decimal(month.income),
                expenses=_format_decimal(month.expenses),
                net=_format_decimal(month.net),
            )
        )

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
