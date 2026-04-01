import sys
import getpass
from datetime import datetime, timezone
import requests


BASE_URL = "https://leetcode.com"


def get_csrf_token(session):
    pass


def login(session, username, password):
    pass


def fetch_solved_problems(session):
    pass


def format_problem(item):
    q = item["question"]
    number = q["questionFrontendId"]
    title = q["title"]
    difficulty = q["difficulty"]
    ts = item["lastSubmittedAt"]
    date = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    return number, title, difficulty, date, ts


def write_output(problems, path="solved.txt"):
    formatted = [format_problem(p) for p in problems]
    formatted.sort(key=lambda x: x[4], reverse=True)
    with open(path, "w", encoding="utf-8") as f:
        for number, title, difficulty, date, _ in formatted:
            f.write(f"{number}. {title} [{difficulty}] - {date}\n")
    return len(formatted)


def main():
    pass


if __name__ == "__main__":
    main()
