# fetch-leetcode-solved

Export all your solved LeetCode problems to a text file — with problem number, title, difficulty, and date — in seconds.

```
42. Trapping Rain Water [Hard] - 2024-03-15
1. Two Sum [Easy] - 2024-02-10
146. LRU Cache [Medium] - 2024-01-28
```

---

## Why

LeetCode doesn't give you an easy way to export or review your full solved problem list. This CLI fetches everything through their GraphQL API using your session cookie and writes it to a clean, sorted `solved.txt` file.

---

## Requirements

- Python 3.7+
- `requests` library

```bash
pip install requests
```

---

## Usage

### 1. Get your session cookie

1. Go to [leetcode.com](https://leetcode.com) and log in
2. Open DevTools (`F12` or `Cmd+Option+I`)
3. Navigate to **Application → Cookies → https://leetcode.com**
4. Find `LEETCODE_SESSION` and copy its value

### 2. Run the script

```bash
python3 leetcode_solved.py
```

Paste your cookie when prompted. That's it.

### 3. Check the output

A file called `solved.txt` is created in the same directory, sorted by most recently solved:

```
42. Trapping Rain Water [Hard] - 2024-03-15
56. Merge Intervals [Medium] - 2024-03-10
1. Two Sum [Easy] - 2024-02-10
...
```

---

## Output format

Each line follows this pattern:

```
{problem number}. {title} [{difficulty}] - {YYYY-MM-DD}
```

Problems are sorted by last submission date, newest first.

---

## How it works

The script authenticates using your `LEETCODE_SESSION` cookie and queries LeetCode's GraphQL API (`userProgressQuestionList`) to fetch all problems with status `SOLVED`. It handles pagination automatically, so it works regardless of how many problems you've solved.

---

## Notes

- Your session cookie is only used locally — it's never sent anywhere except LeetCode's own API.
- Session cookies expire after ~14 days of inactivity. If you get an error, grab a fresh cookie from your browser.
- The script does not store your cookie anywhere on disk.
