from datetime import date
from decimal import Decimal

from gastos.models import Movement
from gastos.processor import summarize


def test_summarize() -> None:
    movements = [
        Movement(date=date(2024, 1, 1), description="Nomina", amount=Decimal("1000")),
        Movement(date=date(2024, 1, 2), description="Cafe", amount=Decimal("-3.50")),
    ]
    summary = summarize(movements)
    assert summary.total_income == Decimal("1000")
    assert summary.total_expenses == Decimal("-3.50")
    assert summary.net_total == Decimal("996.50")
    assert summary.monthly[0].month == "2024-01"
