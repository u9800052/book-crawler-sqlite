url = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"

# 以 '/' 分割，取最後一個 '/' 之前的所有內容，再加上 '/'
clean_url = url.rpartition('/')[0] + '/'

print(clean_url)

print('---------------')

print(url.rpartition('/')[0])

print('---------------')

print(url.rpartition('/'))