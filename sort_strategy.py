class FilenameSort:
    def sort(self, results, keyword=""):
        return sorted(results, key=lambda item: item["filename"])

class RelevanceSort:
    def sort(self, results, keyword=""):
        if not keyword:
            return list(results)
        return sorted(
            results,
            key=lambda item: item["content"].lower().count(keyword.lower()),
            reverse=True
        )
