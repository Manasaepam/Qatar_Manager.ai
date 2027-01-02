# Tool Name

`tools/compound_interest.py`

# Purpose

Calculates compound interest and returns the final amount and interest earned rounded to two decimal places.

# When to Use

Use when the principal, annual rate, compounding frequency, and total duration are known and a one-time compound-interest calculation is needed.

# Input Requirements

- `--principal`: required, finite, non-negative amount.
- `--annual-rate`: required annual percentage; for example, `7.34` means 7.34%.
- `--compounds-per-year`: required positive integer, such as `12` for monthly compounding.
- `--years`: required finite duration greater than zero; fractional years are supported.
- No currency is selected by the script; preserve the user's currency context when presenting results.

# How to Execute

Run `python tools/compound_interest.py --principal <amount> --annual-rate <percent> --compounds-per-year <frequency> --years <years>` and replace every placeholder with the supplied value.

# Expected Output

The script prints `Final amount: <value>` and `Interest earned: <value>`, each rounded to two decimal places. Present both results and label currency only when the user specified one.

# Error Handling

The CLI reports invalid or missing arguments and exits without calculating. Explain the rejected value and request a correction; do not substitute a guessed value.

# Constraints

The calculation is `principal * (1 + annual_rate / (100 * compounds_per_year)) ** (compounds_per_year * years)`. Do not add contributions, fees, taxes, or assumptions about payment schedules. Do not assume monthly compounding unless the user supplies `12`.
