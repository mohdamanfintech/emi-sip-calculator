# EMI & SIP Calculator

A small Python command-line tool for two common personal-finance calculations:

- **EMI**: monthly instalment, total payment and total interest for a loan
- **SIP**: amount invested, future value and estimated gains for a monthly investment

It uses only the Python standard library, so there is nothing to install.

## Requirements

- Python 3.8 or newer

## Usage

```bash
# Loan EMI: 5,00,000 at 9.5% a year for 5 years
python fincalc.py emi --principal 500000 --rate 9.5 --years 5

# SIP: 5,000 a month at 12% expected return for 10 years
python fincalc.py sip --monthly 5000 --rate 12 --years 10
```

### Example output

```
Monthly EMI    : 10,500.93
Total payment  : 630,055.84
Total interest : 130,055.84
```

```
Amount invested : 600,000.00
Future value    : 1,161,695.38
Estimated gains : 561,695.38
```

## How it works

**EMI**

```
EMI = P * r * (1 + r)^n / ((1 + r)^n - 1)
```

where `P` is the loan amount, `r` is the monthly interest rate (annual rate / 12 / 100) and `n` is the number of months.

**SIP** (instalment paid at the start of each month)

```
FV = P * (((1 + i)^n - 1) / i) * (1 + i)
```

where `P` is the monthly amount, `i` is the monthly rate and `n` is the number of months.

The module also has `amortization_schedule()`, which returns the month-by-month interest, principal and remaining balance of a loan.

## Run the tests

```bash
python -m unittest -v
```

## Project structure

```
fincalc.py        calculators and command-line interface
test_fincalc.py   unit tests
```

## Notes

SIP results assume a constant return, which real investments do not give. This tool is for learning and rough planning, not financial advice.

## Ideas to extend

- Print the full amortization schedule from the command line
- Add a step-up SIP option
- Build a simple web or GUI front end

## License

MIT. See the [LICENSE](LICENSE) file.
