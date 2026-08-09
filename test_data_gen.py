#!/usr/bin/env python3
"""
test_data_gen.py — TestDataGen (SudarshanTechLabs)

Generates fake test data for filling forms during QA. Stdlib only.
Card numbers are Luhn-valid TEST numbers (Visa 4… test range) — not real cards.

Usage:
  python3 test_data_gen.py [name|email|phone|card|address|uuid|all] [--count N] [--copy]
  python3 test_data_gen.py --about
"""
import sys
import uuid
import random
import argparse
import subprocess

FIRST = ["Aria", "Noah", "Maya", "Liam", "Zoe", "Kai", "Ivy", "Leo", "Mira", "Rey",
         "Sana", "Omar", "Nina", "Theo", "Lila", "Arun", "Priya", "Dev", "Tara", "Ravi"]
LAST = ["Chen", "Patel", "Kim", "Silva", "Novak", "Haddad", "Ito", "Ali", "Reyes",
        "Okafor", "Costa", "Nair", "Weber", "Roy", "Diaz", "Sharma", "Vega", "Bose"]
STREETS = ["Maple", "Oak", "Sukhumvit", "River", "Hill", "Sunset", "Pine", "Market"]
CITIES = ["Bangkok", "Austin", "Lisbon", "Berlin", "Pune", "Osaka", "Cairo", "Quito"]
ABOUT = ("\n  TestDataGen v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def luhn_complete(prefix: str, length: int) -> str:
    num = prefix + "".join(str(random.randint(0, 9)) for _ in range(length - len(prefix) - 1))
    digits = [int(d) for d in num]
    for i in range(len(digits) - 1, -1, -2):
        digits[i] *= 2
        if digits[i] > 9:
            digits[i] -= 9
    check = (10 - sum(digits) % 10) % 10
    return num + str(check)


def name():
    return f"{random.choice(FIRST)} {random.choice(LAST)}"


def email():
    return f"{random.choice(FIRST).lower()}.{random.choice(LAST).lower()}{random.randint(1,99)}@example.com"


def phone():
    return f"+66 {random.randint(60,99)} {random.randint(100,999)} {random.randint(1000,9999)}"


def card():
    n = luhn_complete("4", 16)
    grp = " ".join(n[i:i+4] for i in range(0, 16, 4))
    return f"{grp}  exp {random.randint(1,12):02d}/{random.randint(27,32)}  cvv {random.randint(100,999)}"


def address():
    return f"{random.randint(1,999)} {random.choice(STREETS)} St, {random.choice(CITIES)}"


GEN = {"name": name, "email": email, "phone": phone, "card": card,
       "address": address, "uuid": lambda: str(uuid.uuid4())}


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="TestDataGen — fake QA test data")
    ap.add_argument("kind", nargs="?", default="all", choices=list(GEN) + ["all"])
    ap.add_argument("--count", type=int, default=5)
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
        subprocess.run(["pbcopy"], input=out, text=True, check=False)
        print("\n(copied to clipboard)", file=sys.stderr)


if __name__ == "__main__":
    main()
