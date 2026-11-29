import sqlite3
from fetch_data import fetch_books
import logging 

logging.basicConfig(
    filename="book_api_app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def create_db(conn):
    cur = conn.cursor()
    # Creates a table named 'books'
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        book_title TEXT,
        author TEXT,
        publication_year INTEGER

    )
    """)

    conn.commit()
    logger.info("Database and books table created successfully")
    
    


def store_data_in_db(conn,books):
    
    cur = conn.cursor()

    # store books data into the table 
    cur.executemany(
        "INSERT OR IGNORE INTO books (book_title,author,publication_year) " \
        "VALUES (?,?,?)",books,
        )
    
    conn.commit()
    


def display_data(conn):
    
    cur = conn.cursor()
    # displays data
    cur.execute("SELECT * FROM books")

    items = cur.fetchall()

    if not items:
        print("No books found in the database.")
        return

    # output data formatting
    print(f"{'ID':<5}{'TITLE':<40}{'AUTHOR':<40}{'YEAR'}")
    print("-" * 95)

    for id_, title, author, year in items:
        print(f"{id_:<5}{title[:38]:<40}{author[:38]:<40}{year or 'N/A'}")
    print(f"\nTotal books in database: {len(items)}")
    

def get_user_input():
    query = input("Enter search word (default: fiction): ").strip() or "fiction"
    try:
        limit = int(input("How many books? (default: 10): ") or 10)
    except ValueError:
        print("Not a number. Using 10.")
        limit = 10
    return query, max(1, min(limit, 100))


def main():
    print("Fetching books from the API...")
    query, limit = get_user_input()    #  Note: There is no mechansm to handle unclear query . The API returns any books that match the word.
    books = fetch_books(query=query, limit=limit, timeout = 10)

    if not books:
        print("No data fetched. Showing whatever is already in the database.")
    conn = sqlite3.connect('books.db')
    try :
        create_db(conn)

        store_data_in_db(conn,books)

        display_data(conn)

    except sqlite3.Error as e:

        logger.exception("Database error: %s", e)

    finally:
        conn.close()



   
if __name__ == "__main__":
    main()



