"""Calculate compound interest from command-line inputs or Python code."""

from __future__ import annotations

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

CENT = Decimal("0.01")


def calculate_compound_interest(
    principal: Decimal | str | int | float,
    annual_rate_percent: Decimal | str | int | float,
    compounds_per_year: int,
    total_years: Decimal | str | int | float,
) -> tuple[Decimal, Decimal]:
    """Return the final amount and interest earned, rounded to cents.

    ``annual_rate_percent`` is a percentage (for example, ``7.34`` means 7.34%).
    """
    try:
        principal_value = Decimal(str(principal))
        annual_rate = Decimal(str(annual_rate_percent))
        years = Decimal(str(total_years))
    except InvalidOperation as error:
        raise ValueError("Principal, annual rate, and total years must be valid numbers.") from error

    if not principal_value.is_finite() or principal_value < 0:
        raise ValueError("Principal must be a finite, non-negative number.")
    if not annual_rate.is_finite():
        raise ValueError("Annual rate must be a finite number.")
    if not years.is_finite() or years <= 0:
        raise ValueError("Total years must be a finite number greater than zero.")
    if compounds_per_year <= 0:
        raise ValueError("Compounds per year must be greater than zero.")

    periodic_rate = annual_rate / Decimal(100 * compounds_per_year)
    if periodic_rate <= -1:
        raise ValueError("The annual rate is too low for the selected compounding frequency.")

    periods = years * Decimal(compounds_per_year)
    final_amount = principal_value * ((Decimal(1) + periodic_rate) ** periods)
    rounded_amount = final_amount.quantize(CENT, rounding=ROUND_HALF_UP)
    interest_earned = (final_amount - principal_value).quantize(CENT, rounding=ROUND_HALF_UP)
    return rounded_amount, interest_earned


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate compound interest.")
    parser.add_argument("--principal", required=True, help="Starting principal amount")
    parser.add_argument("--annual-rate", required=True, help="Annual interest rate as a percentage")
    parser.add_argument("--compounds-per-year", required=True, type=int, help="Compounding periods per year")
    parser.add_argument("--years", required=True, type=Decimal, help="Total investment duration in years")
    args = parser.parse_args()

    try:
        amount, interest = calculate_compound_interest(
            args.principal, args.annual_rate, args.compounds_per_year, args.years
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"Final amount: {amount:,.2f}")
    print(f"Interest earned: {interest:,.2f}")


if __name__ == "__main__":
    main()
