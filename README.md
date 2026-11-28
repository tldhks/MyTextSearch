# MyTextSearch 제출용 소스코드

## 1. 프로그램 개요
텍스트 파일(.txt) 안에서 검색어가 포함된 문장을 찾아 파일명, 줄 번호, 문장 내용을 출력하는 프로그램입니다.
웹 화면은 선택 확장 기능이며, 기본 검색 로직과 검사 코드는 터미널에서도 실행할 수 있습니다.

## 2. Python 버전
- 권장: Python 3.10 이상
- ZIP을 구성하고 검사 스크립트를 실행한 환경의 Python: 3.13.5
- 웹 프로그램 실행에는 Flask가 필요합니다.

## 3. 설치 방법
프로젝트 폴더에서 아래 명령을 실행합니다.

```bash
python -m pip install -r requirements.txt
```

## 4. 실행 방법
웹 프로그램 실행:

```bash
python app.py
```

브라우저에서 `http://127.0.0.1:5000`에 접속한 뒤 검색어를 입력합니다.
정렬 방식에서 `파일명순` 또는 `관련도순`을 선택할 수 있습니다.
검색어가 비어 있으면 검색을 수행하지 않습니다.

## 5. 검사 방법
개선 전후 핵심 검색 결과 비교:

```bash
python compare_search.py
```

정렬 및 검색 기록 추가 기능 검사:

```bash
python test_added_features.py
```

두 검사 모두 성공하면 종료 코드 0을 반환합니다.
실행 결과는 `comparison_execution.txt`, `additional_feature_test_result.txt`,
`test_result.txt`에 기록되어 있습니다.

## 6. 파일 구성과 역할
- `before.py`: 개선 전 기본 프로그램. 입력 처리, 검색, HTML 결과 생성을 한 파일에서 수행합니다.
- `app.py`: 개선 후 Flask 화면과 각 기능 객체를 연결합니다.
- `search_engine.py`: 텍스트 파일 검색을 담당하는 `SearchEngine` 클래스입니다.
- `sort_strategy.py`: `FilenameSort`, `RelevanceSort` 전략을 제공합니다.
- `history.py`: 검색어를 파일에 저장하고 다시 읽는 `SearchHistory` 클래스입니다.
- `compare_search.py`: 개선 전 검색 반복문을 재현한 함수와 개선 후 검색 엔진의 핵심 결과를 비교합니다.
- `test_added_features.py`: 정렬 전략과 검색 기록 저장·조회를 검사합니다.
- `data/study.txt`, `data/python.txt`: 실행 및 검사에 사용하는 예시 데이터입니다.
- `requirements.txt`: 외부 패키지 의존성(Flask)을 기록합니다.
- `AI_USAGE.md`: AI 사용 내용, 요청 요약, 채택·수정 및 검토 내역입니다.

## 7. 비교 범위와 한계
`compare_search.py`는 `before.py`의 검색 반복문을 재현한 함수와 `SearchEngine.search()`의 결과를
파일명·줄 번호·문장 내용 기준으로 비교합니다. Flask 브라우저 화면 전체의 HTML/시각적 동등성이나
실제 사용자 기기에서의 실행을 검증하는 테스트는 아닙니다.

검색 결과가 없는 경우와 빈 입력은 빈 목록으로 처리합니다.
파일 시스템의 누락·권한·인코딩 오류를 모두 사용자 친화적으로 처리하는 기능은 구현 범위에 포함하지 않았습니다.
