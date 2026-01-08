from __future__ import annotations

from decimal import Decimal
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, numbers

from .models import Movement, ReportSummary

CURRENCY_FORMAT = numbers.FORMAT_NUMBER_00


def _format_decimal(value: Decimal) -> float:
    return float(value)


def write_excel(
    output_path: Path, movements: list[Movement], summary: ReportSummary
) -> None:
    workbook = Workbook()
    summary_ws = workbook.active
    summary_ws.title = "Resumen"

    summary_ws.append(["Total ingresos", _format_decimal(summary.total_income)])
    summary_ws.append(["Total gastos", _format_decimal(summary.total_expenses)])
    summary_ws.append(["Balance neto", _format_decimal(summary.net_total)])

    for cell in summary_ws[1:4]:
        cell[0].font = Font(bold=True)
        cell[1].number_format = CURRENCY_FORMAT

    summary_ws.append([])
    summary_ws.append(["Mes", "Ingresos", "Gastos", "Balance"])
    header_row = summary_ws.max_row
    for cell in summary_ws[header_row]:
        cell.font = Font(bold=True)

    for month in summary.monthly:
        summary_ws.append(
            [
                month.month,
                _format_decimal(month.income),
                _format_decimal(month.expenses),
                _format_decimal(month.net),
            ]
        )
        for cell in summary_ws[summary_ws.max_row][1:]:
            cell.number_format = CURRENCY_FORMAT

    movements_ws = workbook.create_sheet(title="Movimientos")
    movements_ws.append(["Fecha", "Concepto", "Importe"])
    for cell in movements_ws[1]:
        cell.font = Font(bold=True)

    for movement in movements:
        movements_ws.append(
            [movement.date.isoformat(), movement.description, _format_decimal(movement.amount)]
        )
        movements_ws[movements_ws.max_row][2].number_format = CURRENCY_FORMAT

    workbook.save(output_path)
