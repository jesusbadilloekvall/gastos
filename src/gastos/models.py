from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Movement:
    date: date
    description: str
    amount: Decimal


@dataclass(frozen=True)
class MonthlySummary:
    month: str
    income: Decimal
    expenses: Decimal
    net: Decimal


@dataclass(frozen=True)
class ReportSummary:
    total_income: Decimal
    total_expenses: Decimal
    net_total: Decimal
    monthly: list[MonthlySummary]
