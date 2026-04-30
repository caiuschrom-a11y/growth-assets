"""Library of evergreen calculator/generator templates.

Each template has:
  - title (what it ranks for)
  - inputs (what the user fills)
  - calculation (Python function returning result)
  - explainer text (educational content for SEO + ads above-the-fold)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class GrowthAsset:
    slug: str
    title: str
    h1: str
    description: str         # SEO meta
    keyword: str             # primary
    inputs: list[dict[str, Any]]    # [{name, label, type, default, ...}]
    calculator: Callable[[dict], dict]
    explainer_md: str        # 800-1500 word educational text


def _mortgage_refi_calc(args: dict) -> dict:
    current_balance = float(args["current_balance"])
    current_rate = float(args["current_rate"]) / 100 / 12
    months_remaining = int(args["months_remaining"])
    new_rate = float(args["new_rate"]) / 100 / 12
    closing_costs = float(args.get("closing_costs", 3000))

    def monthly(principal: float, rate: float, n: int) -> float:
        if rate == 0:
            return principal / n
        return principal * rate * (1 + rate) ** n / ((1 + rate) ** n - 1)

    current_pmt = monthly(current_balance, current_rate, months_remaining)
    new_pmt = monthly(current_balance, new_rate, months_remaining)
    monthly_savings = current_pmt - new_pmt
    breakeven_months = closing_costs / monthly_savings if monthly_savings > 0 else float("inf")

    return {
        "current_payment": round(current_pmt, 2),
        "new_payment": round(new_pmt, 2),
        "monthly_savings": round(monthly_savings, 2),
        "breakeven_months": round(breakeven_months, 1) if breakeven_months != float("inf") else None,
        "lifetime_savings": round(monthly_savings * months_remaining - closing_costs, 2),
    }


def _retirement_savings_calc(args: dict) -> dict:
    current_age = int(args["current_age"])
    target_age = int(args["target_age"])
    current_balance = float(args["current_balance"])
    monthly_contrib = float(args["monthly_contrib"])
    annual_return = float(args.get("annual_return", 7)) / 100

    months = (target_age - current_age) * 12
    monthly_return = annual_return / 12
    balance = current_balance
    for _ in range(months):
        balance = balance * (1 + monthly_return) + monthly_contrib

    return {
        "projected_balance": round(balance, 2),
        "total_contributions": round(monthly_contrib * months, 2),
        "growth": round(balance - current_balance - monthly_contrib * months, 2),
    }


REGISTRY: dict[str, GrowthAsset] = {
    "mortgage-refi": GrowthAsset(
        slug="mortgage-refi",
        title="Mortgage Refinance Calculator — Break-Even & Lifetime Savings",
        h1="Mortgage Refinance Calculator",
        description="Calculate your break-even point and lifetime savings on a mortgage refinance. Free, no signup.",
        keyword="mortgage refinance calculator",
        inputs=[
            {"name": "current_balance", "label": "Current loan balance", "type": "number", "default": 300000, "prefix": "$"},
            {"name": "current_rate", "label": "Current rate", "type": "number", "default": 6.5, "suffix": "%"},
            {"name": "months_remaining", "label": "Months remaining", "type": "number", "default": 300},
            {"name": "new_rate", "label": "New rate offered", "type": "number", "default": 5.5, "suffix": "%"},
            {"name": "closing_costs", "label": "Closing costs", "type": "number", "default": 3000, "prefix": "$"},
        ],
        calculator=_mortgage_refi_calc,
        explainer_md=(
            "## When does refinancing make sense?\n\n"
            "Refinancing replaces your current mortgage with a new one — ideally at a lower rate. "
            "The catch is closing costs. You don't actually save money until your monthly savings have "
            "covered the cost of the refi (the **break-even point**).\n\n"
            "Three rules of thumb...\n"
        ),
    ),

    "retirement-savings": GrowthAsset(
        slug="retirement-savings",
        title="Retirement Savings Calculator — Project Your Nest Egg",
        h1="Retirement Savings Projector",
        description="Project your retirement balance based on age, contributions, and expected return.",
        keyword="retirement savings calculator",
        inputs=[
            {"name": "current_age", "label": "Current age", "type": "number", "default": 35},
            {"name": "target_age", "label": "Target retirement age", "type": "number", "default": 65},
            {"name": "current_balance", "label": "Current balance", "type": "number", "default": 50000, "prefix": "$"},
            {"name": "monthly_contrib", "label": "Monthly contribution", "type": "number", "default": 1500, "prefix": "$"},
            {"name": "annual_return", "label": "Expected annual return", "type": "number", "default": 7, "suffix": "%"},
        ],
        calculator=_retirement_savings_calc,
        explainer_md=(
            "## How this projection works\n\n"
            "We compound your current balance and monthly contributions at the rate you provide. "
            "Note: real markets are volatile. The 7% default is a long-run S&P 500 average; your "
            "actual returns will vary year to year.\n\n"
            "Three things this calculator doesn't account for...\n"
        ),
    ),
}
