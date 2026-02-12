import sqlite3
import pandas as pd

DB_NAME = "c:\\Startup\\SearchEngine\\search.db"

def inspect():
    conn = sqlite3.connect(DB_NAME)
    
    # Get total count
    count = conn.execute("SELECT count(*) FROM pages").fetchone()[0]
    print(f"Total Pages Indexed: {count}\n")
    
    if count == 0:
        return

    # Fetch all rows
    print("--- All Entries ---")
    df = pd.read_sql_query("SELECT rowid, url, title FROM pages", conn)
    
    # Adjust display options to show everything
    pd.set_option('display.max_rows', None)     # Show all rows
    pd.set_option('display.max_colwidth', 50)   # Truncate long URLs/titles slightly to fit basic terminals
    pd.set_option('display.width', 1000)        # Prevent wrapping
    
    print(df)
    
    conn.close()

if __name__ == "__main__":
    inspect()
