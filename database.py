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
            title TEXT,
            url TEXT,
            price REAL,
            rate INTEGER,
            description TEXT,           
            upc TEXT,
            availability TEXT,
            content_scrapped TEXT
        );
    ''')
    conn.commit()
    conn.close()
    print('Successfully created database and its tables!')


def insert_genre_urls(db_name, genre_data):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    insert_query = "INSERT INTO genres (genre_name, url) VALUES (:genre_name, :url)"
    cursor.executemany(insert_query, genre_data)
    conn.commit()
    conn.close()
    print('Successfully inserted genre URLs!')

def insert_book_urls(db_name, book_url):
    """插入書籍URL，自動去除重複"""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # 獲取數據庫中已存在的 URL
    cursor.execute('SELECT url FROM books')
    existing_urls = {row[0] for row in cursor.fetchall()}
    
    # 過濾出新 URL
    new_urls = [url for url in book_url if url not in existing_urls]
    
    if new_urls:
        insert_query = "INSERT INTO books (url, content_scrapped) VALUES (?, ?)"
        book_url_data = [(url, 0) for url in new_urls]
        cursor.executemany(insert_query, book_url_data)
        conn.commit()
        print(f'Successfully inserted {len(new_urls)} new book URLs! (Skipped {len(book_url) - len(new_urls)} duplicates)')
    else:
        print('No new book URLs to insert.')
    
    conn.close()


def update_book_details(db_name, book_id, book_detail):
    """更新書籍詳細資訊並標記為已爬取"""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    update_query = """
        UPDATE books 
        SET title = ?, price = ?, rate = ?, description = ?, upc = ?, availability = ?, content_scrapped = 1
        WHERE id = ?
    """
    cursor.execute(update_query, (
        book_detail['title'],
        book_detail['price'],
        book_detail['rate'],
        book_detail['description'],
        book_detail['upc'],
        book_detail['availability'],
        book_id
    ))
    conn.commit()
    conn.close()


def get_unscraped_books(db_name):
    """獲取所有還未爬取的書籍（content_scrapped = 0）"""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('SELECT id, url FROM books WHERE content_scrapped = 0')
    books = cursor.fetchall()
    conn.close()
    return books
