from loader.document_loader import load_single_file
from search.search_engine import SearchEngine

def main():
    print("\n=== Intelligent Search System (Terminal UI) ===\n")

    path = input("Enter path to a .txt file: ").strip()

    try:
        text = load_single_file(path)
    except Exception as e:
        print("Error:", e)
        return

    engine = SearchEngine()
    engine.index_file(text)

    print("\nFile indexed successfully!")
    print("Type 'exit' to quit, or 'view' to see the BST structure.\n")

    while True:
        query = input("Enter search query: ").strip()
        if query.lower() == "exit":
            print("\nExiting. Goodbye!")
            break

        if query.lower() == "view":
            print("\nDisplaying BST Structure:")
            engine.display_tree()
            print()
            continue

        results = engine.search(query)

        if not results:
            print("No results found.\n")
            continue

        print("\nResults found:")
        for term, positions in results.items():
            print(f"  - '{term}' found at word positions: {positions[:10]}")

        print()

if __name__ == "__main__":
    main()
