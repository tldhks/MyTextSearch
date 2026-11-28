from flask import Flask, request
import os

app = Flask(__name__)
DATA_FOLDER = "data"

@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    if request.method == "POST":
        keyword = request.form.get("keyword", "").strip()
        if keyword:
            for filename in os.listdir(DATA_FOLDER):
                if filename.endswith(".txt"):
                    filepath = os.path.join(DATA_FOLDER, filename)
                    with open(filepath, "r", encoding="utf-8") as file:
                        for line_number, line in enumerate(file, start=1):
                            if keyword.lower() in line.lower():
                                results.append(
                                    f"{filename} - {line_number}번째 줄: {line.strip()}"
                                )
    result_html = ""
    if results:
        result_html = "<h3>검색 결과</h3><ul>"
        for result in results:
            result_html += f"<li>{result}</li>"
        result_html += "</ul>"
    elif request.method == "POST":
        result_html = "<p>검색 결과가 없습니다.</p>"
    return f"""
    <h1>MyTextSearch</h1>
    <p>나만의 텍스트 검색 프로그램입니다.</p>
    <form method="POST">
        <input type="text" name="keyword" placeholder="검색어를 입력하세요">
        <button type="submit">검색</button>
    </form>
    {result_html}
    """

if __name__ == "__main__":
    app.run(debug=True)
