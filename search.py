import storage
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python search.py <query>")
        return

    query = " ".join(sys.argv[1:])
    print(f"Searching for: '{query}'...\n")
    
    results = storage.search(query)
    
    if not results:
        print("No results found.")
        
        # Check for suggestions
        suggestions = storage.get_suggestions(query)
        if suggestions:
            print(f"\nDid you mean: {', '.join(suggestions)}?")
            
        return

    for i, (url, title, snippet) in enumerate(results, 1):
        print(f"{i}. {title}")
        print(f"   URL: {url}")
        print(f"   Snippet: {snippet}")
        print("-" * 60)

if __name__ == "__main__":
    main()
