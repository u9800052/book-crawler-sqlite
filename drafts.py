import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import concurrent.futures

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

results = scrape_genres()
print(results)
