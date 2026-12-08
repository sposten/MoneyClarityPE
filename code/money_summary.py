#!/usr/bin/env python3
"""money_summary.py: turn messy bank CSV exports into one categorized summary.

Reads CSV files exported from different banks (each with its own columns),
normalizes them into one list of transactions, sorts each into a category with
simple keyword rules, and prints:
  1. a monthly summary by category for the month you choose,
  2. every fee and interest charge it found,
  3. a subscription finder (charges that repeat month after month),
  4. anything it couldn't categorize, so you can add a rule.

Standard library only; Python 3.9+.
Usage:  python3 code/money_summary.py code/sample/*.csv --month 2026-11
        python3 code/money_summary.py code/sample/*.csv --month 2026-11 --out all.csv
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# --- 1. How each bank's CSV looks. Match on the header row. -------------------
# amount: "signed" = one column, negative is money out
#         "split"  = (out_column, in_column), both positive numbers
FORMATS = [
    {"name": "Big National checking", "header": ["Date", "Description", "Amount"],
     "date": "Date", "fmt": "%m/%d/%Y", "desc": "Description", "amount": "Amount"},
    {"name": "Summit card", "header": ["Transaction Date", "Merchant", "Debit", "Credit"],
     "date": "Transaction Date", "fmt": "%Y-%m-%d", "desc": "Merchant", "amount": ("Debit", "Credit")},
    {"name": "Hometown CU", "header": ["Posted", "Payee", "Withdrawal", "Deposit"],
     "date": "Posted", "fmt": "%m/%d/%Y", "desc": "Payee", "amount": ("Withdrawal", "Deposit")},
]

# --- 2. Category rules: first match wins. Edit these for your own life. -------
RULES = [
    (r"PAYROLL|DIRECT DEP", "Income: paycheck"),
    (r"PAYAPP TRANSFER FROM", "Income: side gig"),
    (r"CARD SERVICES PAYMENT", "Transfer: card payment"),
    (r"RENT|APARTMENTS", "Housing"),
    (r"POWER|LIGHT|WATER|GAS CO", "Utilities"),
    (r"WIRELESS|MOBILE", "Phone"),
    (r"STUDENT LOAN", "Debt: student loan"),
    (r"INSURANCE", "Insurance"),
    (r"LATE FEE|OVERDRAFT|MAINT FEE|INTEREST CHARGE", "Fees & interest"),
    (r"MARKET\b|GROCERY|VALUEMART", "Groceries"),
    (r"TACO|NOODLE|BURGER|CAFE|PIZZA", "Eating out"),
    (r"FUEL|GAS\b|QUICKGAS", "Gas"),
    (r"ATM", "Cash"),
    (r"VET|CLINIC|PHARMACY", "Health & pets"),
    (r"STREAM|MUSIC|STORAGE|GYM|DIGITAL|GAME|MEALKIT|\bAPP\b|\bPLUS\b|MEMBER|VPN|BOOKS|RENEWAL",
     "Subscriptions"),
    (r"MARKETPLACE|DEPOT|APPAREL", "Shopping"),
]
FEE_PATTERN = re.compile(r"FEE|INTEREST CHARGE", re.I)
ANNUAL_HINT = re.compile(r"ANNUAL|RENEWAL|YEARLY", re.I)


def detect_format(header):
    for f in FORMATS:
        if [h.strip() for h in header] == f["header"]:
            return f
    sys.exit(f"Unknown CSV header {header}: add it to FORMATS")


def to_amount(row, spec):
    if isinstance(spec, str):
        return float(row[spec] or 0)
    out_col, in_col = spec
    return float(row[in_col] or 0) - float(row[out_col] or 0)


def categorize(desc):
    for pattern, cat in RULES:
        if re.search(pattern, desc, re.I):
            return cat
    return "Uncategorized"


def merchant_key(desc):
    """Strip store numbers and phone numbers so 'CAFE #12' and 'CAFE #9' match."""
    key = re.sub(r"#\s*\d+|\b\d[\d\-]{2,}\b", "", desc.upper())
    return re.sub(r"\s+", " ", key).strip()


def load(paths):
    txns = []
    for p in paths:
        with open(p, newline="") as fh:
            reader = csv.DictReader(fh)
            spec = detect_format(reader.fieldnames)
            for row in reader:
                desc = row[spec["desc"]].strip()
                txns.append({
                    "date": datetime.strptime(row[spec["date"]].strip(), spec["fmt"]).date(),
                    "account": spec["name"],
                    "desc": desc,
                    "amount": round(to_amount(row, spec["amount"]), 2),
                    "category": categorize(desc),
                })
    return sorted(txns, key=lambda t: (t["date"], t["account"]))


def money(x):
    return f"{x:>10,.2f}"


def monthly_summary(txns, month):
    rows = [t for t in txns if t["date"].strftime("%Y-%m") == month]
    by_cat = defaultdict(float)
    for t in rows:
        by_cat[t["category"]] += t["amount"]
    income = sum(v for k, v in by_cat.items() if k.startswith("Income"))
    spend = sum(v for k, v in by_cat.items()
                if not k.startswith(("Income", "Transfer")))
    print(f"== Summary for {month} ({len(rows)} transactions) ==")
    for cat, total in sorted(by_cat.items(), key=lambda kv: kv[1]):
        print(f"  {cat:<24}{money(total)}")
    print(f"  {'-' * 34}")
    print(f"  {'Money in':<24}{money(income)}")
    print(f"  {'Money out (no transfers)':<24}{money(spend)}")
    print(f"  {'Left over':<24}{money(income + spend)}")
    return by_cat


def fees(txns):
    hits = [t for t in txns if FEE_PATTERN.search(t["desc"])]
    print(f"\n== Fees and interest found: {len(hits)} charges, "
          f"{sum(-t['amount'] for t in hits):,.2f} total ==")
    for t in hits:
        print(f"  {t['date']}  {t['desc']:<28}{money(t['amount'])}  ({t['account']})")


def subscriptions(txns, min_months=3):
    groups = defaultdict(list)
    for t in txns:
        if t["amount"] < 0 and not t["category"].startswith(("Transfer", "Housing")):
            groups[merchant_key(t["desc"])].append(t)
    newest = max(t["date"] for t in txns)
    found = []
    for key, ts in groups.items():
        months = {t["date"].strftime("%Y-%m") for t in ts}
        amounts = [-t["amount"] for t in ts]
        steady = max(amounts) <= min(amounts) * 1.10  # within 10%: looks like a fixed price
        if len(months) >= min_months and steady and len(ts) == len(months):
            stale = (newest - ts[-1]["date"]).days > 45
            found.append((key, amounts[-1], len(months), ts[-1]["date"],
                          "stopped?" if stale else "monthly", ts[-1]["category"]))
        elif len(ts) == 1 and ANNUAL_HINT.search(key):
            found.append((key, amounts[0], 1, ts[0]["date"], "yearly?", ts[0]["category"]))
    found.sort(key=lambda f: -f[1])
    monthly = sum(f[1] for f in found if f[4] == "monthly")
    yearly = sum(f[1] for f in found if f[4] == "yearly?")
    print(f"\n== Subscription finder: {len(found)} recurring charges ==")
    print(f"  {'Merchant':<26}{'Amount':>8}  Seen  Last seen   Cadence   Category")
    for key, amt, n, last, cadence, cat in found:
        print(f"  {key[:26]:<26}{amt:>8,.2f}  {n:>4}  {last}  {cadence:<9} {cat}")
    print(f"  Still billing monthly: {monthly:,.2f} = {monthly * 12:,.2f} a year, "
          f"plus {yearly:,.2f} in yearly renewals")
    return found


def uncategorized(txns):
    left = [t for t in txns if t["category"] == "Uncategorized"]
    print(f"\n== Uncategorized: {len(left)} ==")
    for t in left[:20]:
        print(f"  {t['date']}  {t['desc']:<32}{money(t['amount'])}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv", nargs="+", type=Path, help="bank CSV exports")
    ap.add_argument("--month", required=True, help="YYYY-MM to summarize")
    ap.add_argument("--out", type=Path, help="also write one combined, categorized CSV")
    args = ap.parse_args()
    txns = load(args.csv)
    print(f"Loaded {len(txns)} transactions from {len(args.csv)} files, "
          f"{txns[0]['date']} to {txns[-1]['date']}\n")
    monthly_summary(txns, args.month)
    fees(txns)
    subscriptions(txns)
    uncategorized(txns)
    if args.out:
        with open(args.out, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["date", "account", "desc", "amount", "category"])
            w.writeheader()
            w.writerows(txns)
        print(f"\nWrote {len(txns)} rows to {args.out}")


if __name__ == "__main__":
    main()
