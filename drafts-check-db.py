import sqlite3
import pandas as pd

# 建立連接 (Establish connection)
conn = sqlite3.connect('book_info.db')

# 使用 Pandas 讀取資料表 (Read table using Pandas)
df = pd.read_sql_query("SELECT * FROM table_name", conn)
print(df.head())

conn.close()