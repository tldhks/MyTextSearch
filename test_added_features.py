"""Regression checks for the added sort-selection feature and search history."""
import os
import tempfile
from sort_strategy import FilenameSort, RelevanceSort
from history import SearchHistory

def main():
    rows = [
        {"filename": "zeta.txt", "line_number": 1, "content": "파이썬"},
        {"filename": "alpha.txt", "line_number": 2, "content": "파이썬 파이썬 파이썬"},
        {"filename": "beta.txt", "line_number": 3, "content": "파이썬 파이썬"},
    ]
    filename_ok = [x["filename"] for x in FilenameSort().sort(rows, "파이썬")] == [
        "alpha.txt", "beta.txt", "zeta.txt"
    ]
    relevance_ok = [x["filename"] for x in RelevanceSort().sort(rows, "파이썬")] == [
        "alpha.txt", "beta.txt", "zeta.txt"
    ]
    print(f"파일명순 정렬: {'PASS' if filename_ok else 'FAIL'}")
    print(f"관련도순 정렬: {'PASS' if relevance_ok else 'FAIL'}")

    with tempfile.TemporaryDirectory() as folder:
        history_file = os.path.join(folder, "history.txt")
        history = SearchHistory(history_file)
        empty_ok = history.get_history() == []
        history.save("파이썬")
        history.save("검색")
        values = [v.strip() for v in history.get_history()]
        history_ok = empty_ok and values == ["파이썬", "검색"]
    print(f"검색 기록 저장/조회: {'PASS' if history_ok else 'FAIL'}")
    return filename_ok and relevance_ok and history_ok

if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
