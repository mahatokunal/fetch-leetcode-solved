import pytest
import tempfile
import os
from leetcode_solved import format_problem, write_output


def make_item(frontend_id, title, difficulty, timestamp):
    return {
        "question": {
            "questionFrontendId": frontend_id,
            "title": title,
            "difficulty": difficulty,
        },
        "lastSubmittedAt": timestamp,
    }


class TestFormatProblem:
    def test_formats_easy_problem(self):
        item = make_item("1", "Two Sum", "Easy", 1704067200)  # 2024-01-01
        num, title, diff, date, ts = format_problem(item)
        assert num == "1"
        assert title == "Two Sum"
        assert diff == "Easy"
        assert date == "2024-01-01"
        assert ts == 1704067200

    def test_formats_hard_problem(self):
        item = make_item("42", "Trapping Rain Water", "Hard", 1710720000)  # 2024-03-18
        num, title, diff, date, ts = format_problem(item)
        assert num == "42"
        assert title == "Trapping Rain Water"
        assert diff == "Hard"
        assert date == "2024-03-18"

    def test_difficulty_preserved_as_is(self):
        item = make_item("3", "Longest Substring", "Medium", 1704067200)
        _, _, diff, _, _ = format_problem(item)
        assert diff == "Medium"


class TestWriteOutput:
    def test_writes_sorted_by_date_descending(self):
        problems = [
            make_item("1", "Two Sum", "Easy", 1704067200),       # 2024-01-01
            make_item("42", "Trapping Rain Water", "Hard", 1710720000),  # 2024-03-18
            make_item("3", "Longest Substring", "Medium", 1707177600),   # 2024-02-06
        ]
        with tempfile.NamedTemporaryFile(mode="r", suffix=".txt", delete=False) as f:
            path = f.name
        try:
            count = write_output(problems, path=path)
            with open(path) as f:
                lines = f.readlines()
            assert count == 3
            assert lines[0].strip() == "42. Trapping Rain Water [Hard] - 2024-03-18"
            assert lines[1].strip() == "3. Longest Substring [Medium] - 2024-02-06"
            assert lines[2].strip() == "1. Two Sum [Easy] - 2024-01-01"
        finally:
            os.unlink(path)

    def test_empty_problems_writes_empty_file(self):
        with tempfile.NamedTemporaryFile(mode="r", suffix=".txt", delete=False) as f:
            path = f.name
        try:
            count = write_output([], path=path)
            with open(path) as f:
                content = f.read()
            assert count == 0
            assert content == ""
        finally:
            os.unlink(path)

    def test_returns_problem_count(self):
        problems = [make_item("1", "Two Sum", "Easy", 1704067200)]
        with tempfile.NamedTemporaryFile(mode="r", suffix=".txt", delete=False) as f:
            path = f.name
        try:
            count = write_output(problems, path=path)
            assert count == 1
        finally:
            os.unlink(path)
