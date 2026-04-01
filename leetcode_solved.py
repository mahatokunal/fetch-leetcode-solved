import sys
import getpass
from datetime import datetime, timezone
import requests


BASE_URL = "https://leetcode.com"

GRAPHQL_QUERY = """
query progressList($pageNo: Int, $numPerPage: Int, $filters: ProgressListFilterInput) {
  userProgressList(pageNo: $pageNo, numPerPage: $numPerPage, filters: $filters) {
    data {
      question {
        questionFrontendId
        title
        difficulty
      }
      lastSubmittedAt
    }
  }
}
"""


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
    all_problems = []
    page = 1
    per_page = 100
    csrf = session.cookies.get("csrftoken", "")

    while True:
        response = session.post(
            f"{BASE_URL}/graphql",
            json={
                "query": GRAPHQL_QUERY,
                "variables": {
                    "pageNo": page,
                    "numPerPage": per_page,
                    "filters": {"status": "SOLVED"},
                },
            },
            headers={
                "Referer": f"{BASE_URL}/",
                "X-CSRFToken": csrf,
                "Content-Type": "application/json",
            },
            timeout=30,
        )
        data = response.json()
        items = data["data"]["userProgressList"]["data"]
        all_problems.extend(items)
        if len(items) < per_page:
            break
        page += 1

    return all_problems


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
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    session = requests.Session()

    print("Logging in...")
    login(session, username, password)

    print("Fetching solved problems...")
    problems = fetch_solved_problems(session)

    if not problems:
        print("Warning: No solved problems found.", file=sys.stderr)

    n = write_output(problems)
    print(f"Saved {n} problems to solved.txt")


if __name__ == "__main__":
    main()
