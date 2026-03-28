import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import concurrent.futures
import time


BASE_URL = "https://books.toscrape.com/"
HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

def get_soup(url):
    try:
        response = requests.get(url, headers=HEADERS)
        if response.status_code == 200:
            return BeautifulSoup(response.text, "html.parser")
        else:
            print(f"Request failed, status code: {response.status_code}")
            return
    except Exception as e:
        print(e)
        return


def scrape_genres():
    genre_links = get_soup(BASE_URL).select(".side_categories ul li ul li a")
    
    genres_data = []
    for link in genre_links:
        genre_name = link.text.strip()
        relative_url = link.get('href')
        absolute_url = urljoin(BASE_URL, relative_url)  #使用urljoin可判讀網址，避免出現//等bug
        genres_data.append({'name': genre_name,'url': absolute_url})
        # print(f"{genre_name} => {absolute_url}")
    
    return genres_data

# scrape_genres()

def get_book_url_in_genres(genre_url):
    book_urls = []
    current_url = genre_url

    while True:
        print(f"Now crawling: {current_url}")
        soup = get_soup(current_url)
        if not soup:
            break

        books = soup.select('article.product_pod h3 a')
        for book in books:
            book_url = urljoin(current_url, book.get('href'))
            print(f"Add: {book_url}")
            book_urls.append(book_url)

        next_button = soup.select_one('li.next a')
        if next_button:
            print(next_button)
            next_page_url = next_button.get('href')
            current_url = urljoin(current_url, next_page_url)
            print(f"Next page exists, url: {current_url}")
            
        else:
            print("No next page, crawl next genre.")
            break

    return book_urls

if __name__ == "__main__": 
    print("Start synchronous crawler!")
    start_time_sync = time.time()

    for url in scrape_genres():
        get_book_url_in_genres(url['url'])

    end_time_sync = time.time()
    sync_duration = end_time_sync - start_time_sync
    print("Synchronous crawler finished!")


if __name__ == "__main__":
    print("Start threading!")
    start_time_thread = time.time()
    
    genres = scrape_genres()
    genre_urls = [genre['url'] for genre in genres] #gather all urls of genres
    
    all_book_urls = []
    
    MAX_WORKER = 5
    print(f"Use {MAX_WORKER} to crawl")

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKER) as executor:
        results = executor.map(get_book_url_in_genres, genre_urls)
        for book_urls_in_one_genre in results:
            all_book_urls.extend(book_urls_in_one_genre)

    end_time_thread = time.time()    # 停止碼錶
    thread_duration = end_time_thread - start_time_thread
    print("Threading finished!")

if __name__ == "__main__":
    print(f"Synchronous crawler took: {sync_duration} seconds.")
    print(f"Threading crawler took: {thread_duration} seconds.")