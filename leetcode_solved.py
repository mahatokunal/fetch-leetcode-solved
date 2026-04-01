import sys
from datetime import datetime, timezone
import requests


BASE_URL = "https://leetcode.com"

GRAPHQL_QUERY = """
query progressList($filters: UserProgressQuestionListInput) {
  userProgressQuestionList(filters: $filters) {
    questions {
      frontendId
      title
      difficulty
      lastSubmittedAt
    }
    totalNum
  }
}
"""


def get_csrf_token(session):
    session.get(f"{BASE_URL}/", timeout=10)
    return session.cookies.get("csrftoken")


def fetch_solved_problems(session):
    all_problems = []
    skip = 0
    per_page = 100
    csrf = session.cookies.get("csrftoken", "")

    while True:
        response = session.post(
            f"{BASE_URL}/graphql",
            json={
                "query": GRAPHQL_QUERY,
                "variables": {
                    "filters": {
                        "questionStatus": "SOLVED",
                        "skip": skip,
                        "limit": per_page,
                    },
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
        if "data" not in data:
            print("Unexpected response:", data, file=sys.stderr)
            sys.exit(1)
        items = data["data"]["userProgressQuestionList"]["questions"]
        all_problems.extend(items)
        if len(items) < per_page:
            break
        skip += per_page

    return all_problems


def format_problem(item):
    number = item["frontendId"]
    title = item["title"]
    difficulty = item["difficulty"]
    raw = item["lastSubmittedAt"]
    # lastSubmittedAt is an ISO datetime string
    dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    date = dt.strftime("%Y-%m-%d")
    return number, title, difficulty, date, dt


def write_output(problems, path="solved.txt"):
    formatted = [format_problem(p) for p in problems]
    formatted.sort(key=lambda x: x[4], reverse=True)
    with open(path, "w", encoding="utf-8") as f:
        for number, title, difficulty, date, _ in formatted:
            f.write(f"{number}. {title} [{difficulty}] - {date}\n")
    return len(formatted)


def main():
    print("Paste your LEETCODE_SESSION cookie value (from browser DevTools).")
    print("Steps: leetcode.com → F12 → Application → Cookies → LEETCODE_SESSION\n")
    leetcode_session = input("LEETCODE_SESSION: ").strip()

    session = requests.Session()
    session.cookies.set("LEETCODE_SESSION", leetcode_session, domain="leetcode.com")
    get_csrf_token(session)  # populates csrftoken cookie

    print("Fetching solved problems...")
    problems = fetch_solved_problems(session)

    if not problems:
        print("Warning: No solved problems found.", file=sys.stderr)

    n = write_output(problems)
    print(f"Saved {n} problems to solved.txt")


if __name__ == "__main__":
    main()
