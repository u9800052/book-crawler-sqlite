import sqlite3


def create_schema(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS genres(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            genre_name TEXT NOT NUll,
            url TEXT 
        );
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NUll,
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
    print('Successfully created database and its tables!')


def insert_genre_urls(db_name, genre_data):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    insert_query = "INSERT INTO genres (genre_name, url) VALUES (?, ?)"
    cursor.executemany(insert_query, genre_data)
    conn.commit()
    conn.close()
    print('Successfully inserted genre URLs!')

def insert_book_urls(db_name, book_data):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    insert_query = "INSERT INTO books (title, url, price, rate, description, upc, availability) VALUES (?, ?, ?, ?, ?, ?, ?)"
    cursor.executemany(insert_query, book_data)
    conn.commit()
    conn.close()
    print('Successfully inserted book URLs!')
