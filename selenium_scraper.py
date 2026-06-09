from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import date

# Chromeを自動で起動
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# サイトを開く
driver.get("https://books.toscrape.com/")

# 本の情報を取得
books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

# CSVに保存
with open("books_selenium.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["タイトル", "価格", "取得日"])

    for book in books:
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, ".price_color").text
        writer.writerow([title, price, date.today()])

print("完了！books_selenium.csvに保存しました！")

# ブラウザを閉じる
driver.quit()