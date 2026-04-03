import sqlite3
import database
import book_scraper
import concurrent.futures


# Step 1: 建立資料庫及資料表
db_name = 'book_info.db'
database.create_schema(db_name)


# Step 2: 爬取書籍類別並存入genres資料表
genre_data = book_scraper.scrape_genres()
database.insert_genre_urls(db_name, genre_data)


# Step 3: 讀取genres資料表內所有URL
query = 'SELECT url FROM genres'
with sqlite3.connect(db_name) as conn:
    cursor = conn.cursor()
    cursor.execute(query)
    genre_urls = [row[0] for row in cursor.fetchall()]


# Step 4: 併發爬取所有書籍URL並存入DB
all_book_urls = []
MAX_WORKER = 9
print(f"Use {MAX_WORKER} to crawl genre pages")

with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKER) as executor:
    results = executor.map(book_scraper.get_book_url_in_genres, genre_urls)
    for book_urls_in_one_genre in results:
        all_book_urls.extend(book_urls_in_one_genre)
    print(f"All book URLs collected: {len(all_book_urls)}")
    
    database.insert_book_urls(db_name, all_book_urls)
    print("All book URLs imported!")


# Step 5: 爬取書籍詳細資訊並更新資料庫
print("\n" + "="*50)
print("Step 5: Scraping book details...")
print("="*50 + "\n")

unscraped_books = database.get_unscraped_books(db_name)
print(f"Found {len(unscraped_books)} unscraped books")

if unscraped_books:
    MAX_WORKER = 9
    print(f"Use {MAX_WORKER} workers to scrape book details\n")
    
    def scrape_and_update(book_info):
        """爬取書籍詳情並更新資料庫"""
        book_id, url = book_info
        detail = book_scraper.scrape_book_details(url)
        if detail:
            database.update_book_details(db_name, book_id, detail)
            print(f"[✓] Updated book {book_id}: {detail['title']}")
            return True
        else:
            print(f"[✗] Failed to scrape book {book_id}: {url}")
            return False
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKER) as executor:
        results = list(executor.map(scrape_and_update, unscraped_books))
        successful = sum(results)
        print(f"\nCompleted: {successful}/{len(unscraped_books)} books scraped successfully")
else:
    print("All books have been scraped!")