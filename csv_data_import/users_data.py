import csv
import sqlite3
import logging 

logging.basicConfig(
    filename="users_data_app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# read csv 
def read_csv(file_path):
    users = []
    with open(file_path,newline="") as f:
        data = csv.DictReader(f)
        for row in data:
            name = row['Customer Name'].strip()
            email = row['Customer Email'].strip().lower()
            if name and email:
                users.append((name,email))
            logger.warning("Skipped row with missing name or email: %s", row)

    return users 


def create_table(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id    INTEGER PRIMARY KEY ,
            name  TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
    )
    """)

# store to database
def insert_users(conn, users):
    conn.executemany(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        users,
    )
    conn.commit()
    

def main():
    try:
        csv_file = 'customer_support_tickets.csv'
        users = read_csv(csv_file)
    except FileNotFoundError:
        logger.exception("CSV file not found: %s", csv_file)
        print(f"File not found")
        return 

    conn = sqlite3.connect('users.db')
    try:
        create_table(conn)
        insert_users(conn, users)
        logger.info("Read %d rows",len(users))

        # Check the data
        for row in conn.execute("SELECT * FROM users"):
            print(row)
    finally:
        conn.close()


if __name__ == "__main__":
    main()








