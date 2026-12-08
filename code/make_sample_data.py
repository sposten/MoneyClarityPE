#!/usr/bin/env python3
"""Generate Jordan's made-up bank CSV exports (June-November 2026).

All names, merchants and numbers are fictional. Deterministic: same output every run.
Run from the repo root:  python3 code/make_sample_data.py
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent / "sample"
OUT.mkdir(exist_ok=True)
rng = random.Random(42)
MONTHS = [(2026, m) for m in range(6, 12)]  # June..November 2026

# 14 subscriptions: (merchant text as the bank shows it, amount, day of month, account)
SUBS = [
    ("STREAMFLIX.COM 866-555-0101", 17.99, 3, "card"),
    ("TUNEBOX MUSIC", 11.99, 5, "card"),
    ("CLOUDVAULT STORAGE 2TB", 9.99, 7, "card"),
    ("FITCLUB GYM DUES", 39.00, 1, "checking"),
    ("NEWSDAILY DIGITAL", 4.00, 9, "card"),
    ("PIXELPLAY GAME PASS", 16.99, 12, "card"),
    ("SHOWBOX+ STREAMING", 9.99, 14, "card"),
    ("MEALKIT CO WEEKLY", 59.94, 16, "card"),
    ("PHOTOFIX PRO APP", 7.99, 18, "card"),
    ("LANGUAGEOWL PLUS", 12.99, 20, "card"),
    ("RIDESHARE ONE MEMBER", 9.99, 22, "card"),
    ("SECUREVPN MONTHLY", 11.95, 24, "card"),
    ("AUDIOSHELF BOOKS", 14.95, 26, "card"),
    ("HOMETOWN CU MAINT FEE", 5.00, 28, "cu"),
]

GROCERS = ["FRESHWAY MARKET #112", "VALUEMART 0457", "CORNER GROCERY"]
FOOD = ["TACO TRUCK 22", "NOODLE HOUSE", "BURGER BARN #9", "CAFE LUNA", "PIZZA PALACE"]
GAS = ["FUELSTOP 3381", "QUICKGAS 77"]
SHOP = ["ONLINE MARKETPLACE", "HOMEGOODS DEPOT", "THREADS APPAREL"]


def d(y, m, day):
    return date(y, m, min(day, 28))


def main():
    checking, card, cu = [], [], []
    for (y, m) in MONTHS:
        # Paychecks: 1st and 15th, net $1,684.20 each (fictional employer)
        for day in (1, 15):
            checking.append((d(y, m, day), "ACME WIDGETS PAYROLL DIRECT DEP", 1684.20))
        checking.append((d(y, m, 2), "PARKVIEW APARTMENTS RENT", -1325.00))
        checking.append((d(y, m, 8), "CITY POWER & LIGHT", -round(rng.uniform(62, 118), 2)))
        checking.append((d(y, m, 10), "MOBILECO WIRELESS", -55.00))
        checking.append((d(y, m, 19), "STUDENT LOAN SERVICER PMT", -212.00))
        checking.append((d(y, m, 21), "SUMMIT CARD SERVICES PAYMENT", -round(rng.uniform(1400, 1700), 2)))
        checking.append((d(y, m, 25), "AUTO INSURANCE CO", -118.40))
        for _ in range(3):
            checking.append((d(y, m, rng.randint(1, 28)), "ATM WITHDRAWAL", -60.00))
        # Side gig deposits (freelance design), irregular
        for _ in range(rng.randint(0, 2)):
            checking.append((d(y, m, rng.randint(3, 27)), "PAYAPP TRANSFER FROM CLIENT",
                             round(rng.choice([150, 225, 300, 425]), 2)))
        # Card spending
        for _ in range(6):
            card.append((d(y, m, rng.randint(1, 28)), rng.choice(GROCERS), -round(rng.uniform(28, 96), 2)))
        for _ in range(9):
            card.append((d(y, m, rng.randint(1, 28)), rng.choice(FOOD), -round(rng.uniform(9, 38), 2)))
        for _ in range(3):
            card.append((d(y, m, rng.randint(1, 28)), rng.choice(GAS), -round(rng.uniform(31, 52), 2)))
        for _ in range(2):
            card.append((d(y, m, rng.randint(1, 28)), rng.choice(SHOP), -round(rng.uniform(18, 140), 2)))
        if m == 8:
            card.append((d(y, m, 30), "LATE FEE", -32.00))
            card.append((d(y, m, 30), "INTEREST CHARGE PURCHASES", -48.71))
        if m == 9:
            card.append((d(y, m, 30), "INTEREST CHARGE PURCHASES", -51.06))
        # Subscriptions
        for name, amt, day, acct in SUBS:
            if name.startswith("MEALKIT") and m >= 10:
                continue  # Jordan paused meal kits in October
            row = (d(y, m, day), name, -amt)
            {"card": card, "checking": checking, "cu": cu}[acct].append(row)
        if m == 9:  # the surprise bill that caused an overdraft
            checking.append((d(y, m, 20), "PAWS VET CLINIC", -612.00))
            checking.append((d(y, m, 22), "OVERDRAFT FEE", -34.00))

    # Annual renewal that shows up once (the finder flags it by keyword)
    card.append((date(2026, 7, 14), "WEBHOST ANNUAL RENEWAL", -119.88))

    # Bank 1: Big National Bank checking. Columns: Date,Description,Amount (MM/DD/YYYY)
    with open(OUT / "bignational_checking.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Description", "Amount"])
        for dt, desc, amt in sorted(checking):
            w.writerow([dt.strftime("%m/%d/%Y"), desc, f"{amt:.2f}"])

    # Bank 2: Summit Card Services. Columns: Transaction Date,Merchant,Debit,Credit (ISO dates)
    with open(OUT / "summit_card.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Transaction Date", "Merchant", "Debit", "Credit"])
        for dt, desc, amt in sorted(card):
            w.writerow([dt.isoformat(), desc, f"{-amt:.2f}" if amt < 0 else "", f"{amt:.2f}" if amt > 0 else ""])

    # Bank 3: Hometown Credit Union. Semicolon-free but different header and sign convention
    with open(OUT / "hometown_cu.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Posted", "Payee", "Withdrawal", "Deposit"])
        for dt, desc, amt in sorted(cu):
            w.writerow([dt.strftime("%m/%d/%Y"), desc, f"{-amt:.2f}", ""])
    print("wrote", len(checking), "checking,", len(card), "card,", len(cu), "credit-union rows to", OUT)


if __name__ == "__main__":
    main()
