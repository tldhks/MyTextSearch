"""Compare the legacy search loop with the refactored SearchEngine.

The legacy function reproduces the search loop from before.py. This compares
core search results (filename, line number, content), not Flask page rendering.
"""
import os
import tempfile
from search_engine import SearchEngine

def legacy_search(data_folder, keyword):
    results = []
    if not keyword:
        return results
    for filename in os.listdir(data_folder):
        if filename.endswith(".txt"):
            filepath = os.path.join(data_folder, filename)
            with open(filepath, "r", encoding="utf-8") as file:
                for line_number, line in enumerate(file, start=1):
                    if keyword.lower() in line.lower():
                        results.append({
                            "filename": filename,
                            "line_number": line_number,
                            "content": line.strip()
                        })
    return results

def normalize(results):
    return sorted(
        (r["filename"], r["line_number"], r["content"])
        for r in results
    )

def compare_case(label, folder, keyword):
    old = normalize(legacy_search(folder, keyword))
    new = normalize(SearchEngine(folder).search(keyword))
    passed = old == new
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
    print(f"  개선 전 결과 수={len(old)}, 개선 후 결과 수={len(new)}")
    return passed

def main():
    with tempfile.TemporaryDirectory() as folder:
        samples = {
            "study.txt": "파이썬은 프로그래밍 언어이다.\n함수는 코드를 나눈다.\n",
            "python.txt": "파이썬을 배운다.\n파이썬으로 파이썬 검색을 한다.\n",
        }
        for filename, content in samples.items():
            with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
                f.write(content)

        cases = [
            ("정상 입력(일치 검색)", folder, "파이썬"),
            ("검색 결과 없음", folder, "자바스크립트"),
            ("경계 상황(빈 문자열)", folder, ""),
            ("잘못된/누락 입력(None)", folder, None),
        ]
        outcomes = [compare_case(*case) for case in cases]

        with tempfile.TemporaryDirectory() as empty_folder:
            outcomes.append(compare_case("경계 상황(빈 폴더)", empty_folder, "파이썬"))

    all_passed = all(outcomes)
    print(f"전체 비교: {'PASS' if all_passed else 'FAIL'}")
    return all_passed

if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
