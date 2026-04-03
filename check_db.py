import sqlite3

db_name = 'book_info.db'

with sqlite3.connect(db_name) as conn:
    cursor = conn.cursor()
    
    # 檢查總書籍數
    cursor.execute('SELECT COUNT(*) FROM books')
    total_books = cursor.fetchone()[0]
    print(f"Total books in database: {total_books}")
    
    # 檢查已爬取和未爬取的書籍
    cursor.execute('SELECT COUNT(*) FROM books WHERE content_scrapped = 0')
    unscraped = cursor.fetchone()[0]
    print(f"Unscraped books (content_scrapped = 0): {unscraped}")
    
    cursor.execute('SELECT COUNT(*) FROM books WHERE content_scrapped = 1')
    scraped = cursor.fetchone()[0]
    print(f"Scraped books (content_scrapped = 1): {scraped}")
    
    # 檢查總分類數
    cursor.execute('SELECT COUNT(*) FROM genres')
    total_genres = cursor.fetchone()[0]
    print(f"\nTotal genres: {total_genres}")
    
    # 檢查有重複 URL 的書籍
    cursor.execute('''
        SELECT url, COUNT(*) as count FROM books 
        GROUP BY url 
        HAVING count > 1
        LIMIT 10
    ''')
    duplicate_urls = cursor.fetchall()
    if duplicate_urls:
        print(f"\nFound duplicate URLs:")
        for url, count in duplicate_urls:
            print(f"  {url}: {count} duplicates")
    else:
        print("\nNo duplicate URLs found")
    
    # 列出各分類的書籍數
    print(f"\nBooks per genre:")
    cursor.execute('''
        SELECT g.genre_name, COUNT(b.id) as book_count 
        FROM genres g 
        LEFT JOIN books b ON g.url LIKE '%' || SUBSTR(b.url, INSTR(b.url, '/'), LENGTH(b.url))
        GROUP BY g.id
        ORDER BY book_count DESC
    ''')
    for genre, count in cursor.fetchall():
        print(f"  {genre}: {count} books")
