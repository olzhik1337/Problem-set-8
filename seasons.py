import re
import sys
from datetime import date

import inflect

p = inflect.engine()


def main():
    try:
        user_input = input("Date of Birth: ")
    except EOFError:
        sys.exit("Invalid date")

    try:
        born = parse_date(user_input)
    except ValueError:
        sys.exit("Invalid date")

    minutes = minutes_between(born, date.today())
    print(minutes_to_words(minutes))


def parse_date(s):
    s = s.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        raise ValueError("Invalid format")
    # raises ValueError for impossible dates such as 2023-02-30
    return date.fromisoformat(s)


def minutes_between(born, today):
    days = (today - born).days
    if days < 0:
        raise ValueError("Date is in the future")
    return round(days * 24 * 60)


def minutes_to_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
