import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import concurrent.futures
import re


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
        genres_data.append({'genre_name': genre_name,'url': absolute_url})
        # print(f"{genre_name} => {absolute_url}")
    
    return genres_data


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


def scrape_book_details(book_url):
    soup = get_soup(book_url)
    if not soup:
        return None
    
    title = soup.select_one('h1').text.strip() if soup.select_one('h1') else ''
    
    # 提取價格 - 使用正則表達式清理字符串
    price_text = soup.select_one('.price_color').text.strip() if soup.select_one('.price_color') else ''
    price = 0.0
    if price_text:
        # 提取所有數字和小數點
        price_match = re.search(r'[\d.]+', price_text)
        if price_match:
            try:
                price = float(price_match.group())
            except ValueError:
                price = 0.0
    
    # 提取評分 - 根據星級數
    star_mapping = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    rating_elem = soup.select_one('.star-rating')
    rate = 0
    if rating_elem:
        rating_class = rating_elem.get('class', [])
        for key, value in star_mapping.items():
            if key in rating_class:
                rate = value
                break
    
    description = soup.select_one('#product_description + p').text.strip() if soup.select_one('#product_description + p') else ''
    
    # 提取UPC和庫存 - 使用 find 方法而不是 CSS 選擇器
    upc = ''
    availability = ''
    table = soup.find('table', {'class': 'table table-striped'})
    if table:
        rows = table.find_all('tr')
        for row in rows:
            th = row.find('th')
            td = row.find('td')
            if th and td:
                if 'UPC' in th.text:
                    upc = td.text.strip()
                elif 'Availability' in th.text:
                    availability = td.text.strip()
    
    return {
        'title': title,
        'url': book_url,
        'price': price,
        'rate': rate,
        'description': description,
        'upc': upc,
        'availability': availability
    }
