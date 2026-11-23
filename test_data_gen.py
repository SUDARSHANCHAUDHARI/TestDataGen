#!/usr/bin/env python3
"""
test_data_gen.py — TestDataGen (SudarshanTechLabs)

Generates fake test data for filling forms during QA. Stdlib only.
Card numbers are published gateway TEST numbers (Stripe/Braintree/Adyen Visa) —
never random Luhn numbers, which can match a real issued card.

Usage:
  python3 test_data_gen.py [name|email|phone|card|address|uuid|all] [--count N] [--copy]
  python3 test_data_gen.py --about
"""
import sys
import uuid
import random
import argparse
import subprocess
from datetime import date

FIRST = ["Aria", "Noah", "Maya", "Liam", "Zoe", "Kai", "Ivy", "Leo", "Mira", "Rey",
         "Sana", "Omar", "Nina", "Theo", "Lila", "Arun", "Priya", "Dev", "Tara", "Ravi"]
LAST = ["Chen", "Patel", "Kim", "Silva", "Novak", "Haddad", "Ito", "Ali", "Reyes",
        "Okafor", "Costa", "Nair", "Weber", "Roy", "Diaz", "Sharma", "Vega", "Bose"]
STREETS = ["Maple", "Oak", "Sukhumvit", "River", "Hill", "Sunset", "Pine", "Market"]
CITIES = ["Bangkok", "Austin", "Lisbon", "Berlin", "Pune", "Osaka", "Cairo", "Quito"]
ABOUT = ("\n  TestDataGen v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


# Published Visa test numbers (Luhn-valid, never issued to a real cardholder).
TEST_CARDS = ["4242424242424242", "4000056655665556", "4111111111111111", "4012888888881881"]


def name():
    return f"{random.choice(FIRST)} {random.choice(LAST)}"


def email():
    return f"{random.choice(FIRST).lower()}.{random.choice(LAST).lower()}{random.randint(1,99)}@example.com"


def phone():
    return f"+66 {random.randint(60,99)} {random.randint(100,999)} {random.randint(1000,9999)}"


def card():
    n = random.choice(TEST_CARDS)
    grp = " ".join(n[i:i+4] for i in range(0, 16, 4))
    yy = date.today().year % 100
    return f"{grp}  exp {random.randint(1,12):02d}/{random.randint(yy + 1, yy + 6)}  cvv {random.randint(100,999)}"


def address():
    return f"{random.randint(1,999)} {random.choice(STREETS)} St, {random.choice(CITIES)}"


GEN = {"name": name, "email": email, "phone": phone, "card": card,
       "address": address, "uuid": lambda: str(uuid.uuid4())}


def positive_int(s):
    n = int(s)
    if n < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return n


def main():
    if sys.argv[1:2] == ["--about"]:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="TestDataGen — fake QA test data")
    ap.add_argument("kind", nargs="?", default="all", choices=list(GEN) + ["all"])
    ap.add_argument("--count", type=positive_int, default=5)
    ap.add_argument("--copy", action="store_true", help="copy output to clipboard")
    a = ap.parse_args()

    lines = []
    if a.kind == "all":
        for _ in range(a.count):
            lines.append(f"{name()} | {email()} | {phone()} | {address()}")
        lines.append("card: " + card())
    else:
        lines = [GEN[a.kind]() for _ in range(a.count)]

    out = "\n".join(lines)
    print(out)
    if a.copy:
        try:
            ok = subprocess.run(["pbcopy"], input=out, text=True, check=False).returncode == 0
        except OSError:
            ok = False
        print("\n(copied to clipboard)" if ok else "\n(copy failed: pbcopy not available)", file=sys.stderr)


if __name__ == "__main__":
    main()
