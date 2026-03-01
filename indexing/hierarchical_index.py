import re
from indexing.bst import BinarySearchTree
from utils.stopwords import STOPWORDS

class HierarchicalIndex:
    def __init__(self):
        self.tree = BinarySearchTree()

    def build_index(self, text):
        words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
        for i, word in enumerate(words):
            if word not in STOPWORDS:
                self.tree.insert(word, i)

    def search(self, keyword):
        return self.tree.search(keyword.lower())

    def display_index(self):
        self.tree.display()
