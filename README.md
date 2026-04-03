# Concurrent Book Sales Scraper


## 📋 專案描述

此專案以 [Books to Scrape](https://books.toscrape.com/) 網站為資料來源，爬取書籍簡介及銷售等數據，僅用於練習與展示靜態網頁資料爬取技能。

`該網站專為練習網頁爬蟲而設計，開放合理範圍內使用。`


## ✨ 功能特點

- **併發爬取**：使用多執行緒技術，提升約 3 倍爬取速度（使用時間比較可參見此專案分支）
- **模組化設計**：程式碼結構清晰，便於維護和擴展
- **SQLite 資料庫**：輕量級本地資料庫存儲
- **完整數據收集**：爬取書籍分類、詳細信息、價格、評分等
- **重複數據處理**：自動去除重複的書籍 URL
- **進度追蹤**：詳細的爬取統計和狀態顯示


## 🛠️ 技術棧

- **Python 3.12.12
- **Requests** - HTTP 請求庫
- **BeautifulSoup4** - HTML 解析
- **SQLite3** - 輕量級資料庫
- **Concurrent.futures** - 多執行緒處理


## ⚡ 效能特點

- **多執行緒爬取**：使用 15 個工作執行緒同時處理
- **I/O 密集型優化**：適合網路請求類任務
- **記憶體效率**：分批處理，避免記憶體溢出
- **錯誤處理**：使用with完善異常處理機制

## 📁 專案結構

```
concurrent-book-sales-scraper/
├── main.py              # 主程式入口
├── book_scraper.py      # 爬蟲模組
├── database.py          # 資料庫操作模組
├── check_db.py          # 資料庫檢查工具
├── book_info.db         # SQLite 資料庫 (未Push上GitHub)
├── README.md            
└── LICENSE              
```

## 🗄️ 資料表結構

### genres 表
| 欄位 | 類型 | 說明 |
|------|------|------|
| id | INTEGER | 主鍵，自動遞增 |
| genre_name | TEXT | 分類名稱 |
| url | TEXT | 分類頁面 URL |

### books 表
| 欄位 | 類型 | 說明 |
|------|------|------|
| id | INTEGER | 主鍵，自動遞增 |
| title | TEXT | 書籍標題 |
| url | TEXT | 書籍詳細頁面 URL |
| price | REAL | 價格 |
| rate | INTEGER | 評分（1-5星） |
| description | TEXT | 書籍描述 |
| upc | TEXT | 產品編碼 |
| availability | TEXT | 庫存狀態 |
| content_scrapped | TEXT | 爬取狀態標記 |