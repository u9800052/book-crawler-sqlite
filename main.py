import sqlite3
import database
import book_scraper
#insert_book_urls(db_name, book_data)


# Step 1: 建立資料庫及資料表

db_name = 'book_info.db'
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
create_schema(db_name)


# Step 2: 爬取書籍類別並存入genres資料表

genre_data = scrape_genres()
insert_genre_urls(db_name, genre_data)




# MAX_WORKER = 5
# print(f"Use {MAX_WORKER} to crawl")

# with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKER) as executor:
#     results = executor.map(get_book_url_in_genres, genre_urls)
#     for book_urls_in_one_genre in results:
#         all_book_urls.extend(book_urls_in_one_genre)