import sys
import getpass
from datetime import datetime, timezone
import requests


BASE_URL = "https://leetcode.com"


def get_csrf_token(session):
    session.get(f"{BASE_URL}/", timeout=10)
    return session.cookies.get("csrftoken")


def login(session, username, password):
    csrf = get_csrf_token(session)
    session.post(
        f"{BASE_URL}/accounts/login/",
        data={
            "login": username,
            "password": password,
            "csrfmiddlewaretoken": csrf,
        },
        headers={
            "Referer": f"{BASE_URL}/",
            "X-CSRFToken": csrf,
        },
        timeout=10,
    )
    if not session.cookies.get("LEETCODE_SESSION"):
        print("Login failed. Check your username and password.", file=sys.stderr)
        sys.exit(1)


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
