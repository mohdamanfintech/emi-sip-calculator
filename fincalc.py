"""Simple finance calculators: loan EMI and SIP returns.

Usage:
    python fincalc.py emi --principal 500000 --rate 9.5 --years 5
    python fincalc.py sip --monthly 5000 --rate 12 --years 10
"""

import argparse


def calculate_emi(principal: float, annual_rate: float, years: float) -> float:
    """Return the monthly EMI for a loan.

    EMI = P * r * (1 + r)^n / ((1 + r)^n - 1)
    where r is the monthly interest rate and n is the number of months.
    """
    if principal <= 0 or years <= 0 or annual_rate < 0:
        raise ValueError("principal and years must be positive, rate cannot be negative")
    months = round(years * 12)
    r = annual_rate / 12 / 100
    if r == 0:
        return principal / months
    factor = (1 + r) ** months
    return principal * r * factor / (factor - 1)


def amortization_schedule(principal: float, annual_rate: float, years: float):
    """Return a list of (month, emi, interest, principal_paid, balance) rows."""
    emi = calculate_emi(principal, annual_rate, years)
    months = round(years * 12)
    r = annual_rate / 12 / 100
    balance = principal
    rows = []
    for month in range(1, months + 1):
        interest = balance * r
        principal_paid = emi - interest
        balance = max(balance - principal_paid, 0.0)
        rows.append((month, emi, interest, principal_paid, balance))
    return rows


def calculate_sip(monthly_amount: float, annual_rate: float, years: float) -> dict:
    """Return invested amount, future value and gains for a monthly SIP.

    Assumes the instalment is paid at the start of each month:
    FV = P * (((1 + i)^n - 1) / i) * (1 + i)
    where i is the monthly rate and n is the number of months.
    """
    if monthly_amount <= 0 or years <= 0 or annual_rate < 0:
        raise ValueError("amount and years must be positive, rate cannot be negative")
    months = round(years * 12)
    i = annual_rate / 12 / 100
    invested = monthly_amount * months
    if i == 0:
        future_value = invested
    else:
        future_value = monthly_amount * (((1 + i) ** months - 1) / i) * (1 + i)
    return {
        "invested": invested,
        "future_value": future_value,
        "gains": future_value - invested,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="EMI and SIP calculator")
    sub = parser.add_subparsers(dest="command", required=True)

    emi = sub.add_parser("emi", help="calculate loan EMI")
    emi.add_argument("--principal", type=float, required=True, help="loan amount")
    emi.add_argument("--rate", type=float, required=True, help="annual interest rate in %%")
    emi.add_argument("--years", type=float, required=True, help="loan tenure in years")

    sip = sub.add_parser("sip", help="calculate SIP returns")
    sip.add_argument("--monthly", type=float, required=True, help="monthly investment")
    sip.add_argument("--rate", type=float, required=True, help="expected annual return in %%")
    sip.add_argument("--years", type=float, required=True, help="investment period in years")

    args = parser.parse_args()

    if args.command == "emi":
        value = calculate_emi(args.principal, args.rate, args.years)
        total = value * round(args.years * 12)
        print(f"Monthly EMI    : {value:,.2f}")
        print(f"Total payment  : {total:,.2f}")
        print(f"Total interest : {total - args.principal:,.2f}")
    else:
        result = calculate_sip(args.monthly, args.rate, args.years)
        print(f"Amount invested : {result['invested']:,.2f}")
        print(f"Future value    : {result['future_value']:,.2f}")
        print(f"Estimated gains : {result['gains']:,.2f}")


if __name__ == "__main__":
    main()
