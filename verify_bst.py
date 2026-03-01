from search.search_engine import SearchEngine
import sys

def test_bst_display():
    print("Testing BST Visualization...")
    engine = SearchEngine()
    text = "hello world hello python world code"
    print(f"Indexing text: '{text}'")
    engine.index_file(text)
    
    print("\nExpected Output: Tree structure with indented keys.")
    print("Actual Output:")
    try:
        engine.display_tree()
        print("\nBST Display Test Passed!")
    except Exception as e:
        print(f"\nBST Display Test Failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_bst_display()
