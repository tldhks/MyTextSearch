from flask import Flask, request, render_template_string
import os
from search_engine import SearchEngine
from sort_strategy import FilenameSort, RelevanceSort
from history import SearchHistory

app = Flask(__name__)
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")
search_engine = SearchEngine(DATA_FOLDER)
history = SearchHistory(os.path.join(os.path.dirname(__file__), "search_history.txt"))

@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    keyword = ""
    sort_type = "filename"
    if request.method == "POST":
        keyword = request.form.get("keyword", "").strip()
        sort_type = request.form.get("sort_type", "filename")
        if keyword:
            results = search_engine.search(keyword)
            history.save(keyword)
            sorter = RelevanceSort() if sort_type == "relevance" else FilenameSort()
            results = sorter.sort(results, keyword)

    search_history = history.get_history()
    return render_template_string("""
    <h1>MyTextSearch</h1>
    <p>나만의 텍스트 검색 프로그램입니다.</p>
    <form method="POST">
        <input type="text" name="keyword" placeholder="검색어를 입력하세요"
               value="{{ keyword }}">
        <select name="sort_type">
            <option value="filename" {% if sort_type == "filename" %}selected{% endif %}>파일명순</option>
            <option value="relevance" {% if sort_type == "relevance" %}selected{% endif %}>관련도순</option>
        </select>
        <button type="submit">검색</button>
    </form>
    <h3>검색 결과</h3>
    {% if results %}
        {% for result in results %}
            <p>{{ result["filename"] }} - {{ result["line_number"] }}번째 줄: {{ result["content"] }}</p>
        {% endfor %}
    {% elif keyword %}
        <p>검색 결과가 없습니다.</p>
    {% endif %}
    <hr>
    <h3>검색 기록</h3>
    {% for item in search_history %}
        <p>{{ item.strip() }}</p>
    {% endfor %}
    """, results=results, keyword=keyword, sort_type=sort_type,
       search_history=search_history)

if __name__ == "__main__":
    app.run(debug=True)
