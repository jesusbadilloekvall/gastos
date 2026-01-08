from __future__ import annotations

from collections import defaultdict
from decimal import Decimal

from .models import MonthlySummary, Movement, ReportSummary


def summarize(movements: list[Movement]) -> ReportSummary:
    total_income = Decimal("0")
    total_expenses = Decimal("0")
    buckets: dict[str, dict[str, Decimal]] = defaultdict(
        lambda: {"income": Decimal("0"), "expenses": Decimal("0")}
    )

    for movement in movements:
        month_key = movement.date.strftime("%Y-%m")
        if movement.amount >= 0:
            total_income += movement.amount
            buckets[month_key]["income"] += movement.amount
        else:
            total_expenses += movement.amount
            buckets[month_key]["expenses"] += movement.amount

    monthly: list[MonthlySummary] = []
    for month in sorted(buckets.keys()):
        income = buckets[month]["income"]
        expenses = buckets[month]["expenses"]
        net = income + expenses
        monthly.append(
            MonthlySummary(
                month=month,
                income=income,
                expenses=expenses,
                net=net,
            )
        )

    net_total = total_income + total_expenses
    return ReportSummary(
        total_income=total_income,
        total_expenses=total_expenses,
        net_total=net_total,
        monthly=monthly,
    )
