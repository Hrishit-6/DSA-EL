import re
from indexing.hierarchical_index import HierarchicalIndex
from llm.query_expansion import expand_query

class SearchEngine:
    def __init__(self):
        self.index = HierarchicalIndex()
        self.text = ""
        self.vocabulary = []

    def index_file(self, text):
        self.text = text
        self.index.build_index(text)

        words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
        self.vocabulary = list(set(words))

    def search(self, query):
        expanded_terms = expand_query(query, self.vocabulary)
        results = {}

        for term in expanded_terms:
            positions = self.index.search(term)
            if positions:
                results[term] = positions

        return results

    def display_tree(self):
        self.index.display_index()
