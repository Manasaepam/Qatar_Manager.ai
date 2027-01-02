---
name: Calculate Compound Interest
description: "Calculate compound interest with the project CLI and present the final amount and interest earned."
tools: []
---
- Use this instruction when asked to calculate compound interest using a principal, annual interest rate, compounding frequency, and duration.
- Obtain all four inputs before calculating: principal, annual rate as a percentage (for example, `7.34` means 7.34%), compounds per year, and total years; ask for any missing input instead of assuming it.
- Invoke `python tools/compound_interest.py --principal <amount> --annual-rate <percent> --compounds-per-year <frequency> --years <total-years>` with the user's values.
- Enter fractional durations as decimal years and use the exact frequency supplied; do not assume monthly compounding unless the user specifies it.
- Do not add contributions, fees, taxes, or other assumptions that are not requested.
- Present the results with the labels `Final amount` and `Interest earned`, rounded to two decimal places; use the currency supplied by the user or leave the values currency-neutral.
- If the CLI rejects an input, explain which value is invalid and request a correction; do not estimate a result manually.
