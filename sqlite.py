import sqlite3


def setup_db():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS genres(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NUll,
            url TEXT 
        );
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title INTEGER NOT NUll,
            url TEXT,
            price REAL,
            rate INTEGER,
            description TEXT,           
            upc TEXT,
            availability TEXT
        );
    ''')

    conn.commit()
    conn.close()
    print('Successfully created tables!')

if __name__ == "__main__":
    setup_db()