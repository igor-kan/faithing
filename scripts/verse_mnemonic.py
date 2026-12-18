import re
from datetime import date, timedelta


def first_letters(text: str) -> str:
    words = re.findall(r"[A-Za-z']+", text)
    return " ".join(w[0].upper() for w in words)


def review_dates(start: date, intervals=(1, 3, 7, 16, 32)):
    return [start + timedelta(days=d) for d in intervals]


if __name__ == "__main__":
    verse = "In the beginning God created the heavens and the earth"
    print("First-letter prompt:", first_letters(verse))
    print("Review schedule:")
    for d in review_dates(date(2026, 1, 31)):
        print(" ", d.isoformat())
