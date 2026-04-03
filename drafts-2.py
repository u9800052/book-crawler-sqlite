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


# Step 4: 並發爬取所有書籍URL
# all_book_urls = []
# MAX_WORKER = 9
# print(f"Use {MAX_WORKER} to crawl genre pages")

# with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKER) as executor:
#     results = executor.map(book_scraper.get_book_url_in_genres, genre_urls)
#     for book_urls_in_one_genre in results:
#         all_book_urls.extend(book_urls_in_one_genre)

# print(f"Total book URLs collected: {len(all_book_urls)}")


# # Step 5: 爬取書籍詳細資訊並分批存入資料庫
# print("Scraping book details and inserting in batches...")
# batch_size = 100
# current_batch = []
# batch_count = 1

# for i, url in enumerate(all_book_urls, 1):
#     detail = book_scraper.scrape_book_details(url)
#     if detail:
#         current_batch.append(detail)
    
#     # 當批次滿了，就插入
#     if len(current_batch) >= batch_size:
#         book_data = [(b['title'], b['url'], b['price'], b['rate'], b['description'], b['upc'], b['availability']) for b in current_batch]
#         database.insert_book_urls(db_name, book_data)
#         print(f"Inserted batch {batch_count} with {len(current_batch)} books")
#         current_batch = []
#         batch_count += 1
    
#     if i % 50 == 0:
#         print(f"Processed {i}/{len(all_book_urls)} books...")

# # 插入最後剩餘的批次
# if current_batch:
#     book_data = [(b['title'], b['url'], b['price'], b['rate'], b['description'], b['upc'], b['availability']) for b in current_batch]
#     database.insert_book_urls(db_name, book_data)
#     print(f"Inserted final batch {batch_count} with {len(current_batch)} books")

# print("All data inserted successfully!")