class SearchHistory:
    def __init__(self, filename="search_history.txt"):
        self.filename = filename

    def save(self, keyword):
        with open(self.filename, "a", encoding="utf-8") as file:
            file.write(keyword + "\n")

    def get_history(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                return file.readlines()
        except FileNotFoundError:
            return []
