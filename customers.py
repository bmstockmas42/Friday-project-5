import sqlite3

def setup_database():
    """Connects to a database and creates the customers table if it doesn't exist."""
    conn = sqlite3.connect('customer_info.db')
    cursor = conn.cursor()

    # Create the table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            birthday TEXT,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            address TEXT,
            preferred_contact TEXT
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    setup_database()
    print("Database and table created successfully!")