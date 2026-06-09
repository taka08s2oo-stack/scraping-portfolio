import requests
from bs4 import BeautifulSoup
import csv
from datetime import date

# スクレイピングするURL（今回は本の情報サイト）
url = "https://books.toscrape.com/"

# サイトのデータを取得
response = requests.get(url)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

# 本の情報を取得
books = soup.find_all("article", class_="product_pod")

# CSVに保存
with open("books.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["タイトル", "価格", "取得日"])  # ヘッダー

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        writer.writerow([title, price, date.today()])

print("完了！books.csvに保存しました！")