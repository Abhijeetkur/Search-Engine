import sqlite3

DB_NAME = "c:\\Startup\\SearchEngine\\search.db"

def init_db():
    """Initialize the database with Full-Text Search (FTS5)."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Create a virtual table using FTS5 for efficient text searching
    c.execute('''
        CREATE VIRTUAL TABLE IF NOT EXISTS pages USING fts5(
            url,
            title,
            content
        )
    ''')
    
    # Create a virtual table for vocabulary access (requires fts5vocab)
    try:
        c.execute('''
            CREATE VIRTUAL TABLE IF NOT EXISTS vocab USING fts5vocab(pages, row)
        ''')
    except sqlite3.OperationalError:
        # fts5vocab might not be available in all sqlite versions
        pass
    
    conn.commit()
    conn.close()

def add_page(url, title, content):
    """Add a crawled page to the database."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        c.execute("DELETE FROM pages WHERE url = ?", (url,))
        c.execute("INSERT INTO pages (url, title, content) VALUES (?, ?, ?)", 
                  (url, title, content))
        conn.commit()
    except Exception as e:
        print(f"Error saving {url}: {e}")
    finally:
        conn.close()

def get_suggestions(query):
    """Find close matches for a misspelled query."""
    import difflib
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    try:
        # Get all words from the vocabulary
        c.execute("SELECT term FROM vocab")
        all_terms = [row[0] for row in c.fetchall()]
        
        # Find close matches
        matches = difflib.get_close_matches(query.lower(), all_terms, n=3, cutoff=0.7)
        return matches
    except Exception as e:
        # Fallback or if vocab table invalid
        return []
    finally:
        conn.close()

def search(query):
    """Search for pages matching the query."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # rank is a built-in FTS function to sort by relevance
    try:
        c.execute('''
            SELECT url, title, snippet(pages, 2, '<b>', '</b>', '...', 64) 
            FROM pages 
            WHERE pages MATCH ? 
            ORDER BY rank 
            LIMIT 10
        ''', (query,))
        results = c.fetchall()
    except Exception:
        # Handle syntax errors in query (e.g. special chars)
        results = []
        
    conn.close()
    return results

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
