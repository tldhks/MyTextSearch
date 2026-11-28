import os

class SearchEngine:
    def __init__(self, data_folder):
        self.data_folder = data_folder

    def search(self, keyword):
        results = []
        if not keyword:
            return results
        for filename in os.listdir(self.data_folder):
            if filename.endswith(".txt"):
                filepath = os.path.join(self.data_folder, filename)
                with open(filepath, "r", encoding="utf-8") as file:
                    for line_number, line in enumerate(file, start=1):
                        if keyword.lower() in line.lower():
                            results.append({
                                "filename": filename,
                                "line_number": line_number,
                                "content": line.strip()
                            })
        return results
