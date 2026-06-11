import feedparser
import time
import gspread
from google.oauth2.service_account import Credentials
from datetime import date
import glob

# JSONファイルを自動で探す
json_files = glob.glob("*.json")
json_file = json_files[0]

# Google Sheets の認証
scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
creds = Credentials.from_service_account_file(json_file, scopes=scopes)
client = gspread.authorize(creds)

# スプレッドシートを開く
spreadsheet = client.open_by_url("https://docs.google.com/spreadsheets/d/11Ym55kmvGf8vUwtek1E2bRAalwqHN33DZH9jh0PN5s8/edit")
sheet = spreadsheet.sheet1

# ヘッダーがなければ追加
if sheet.row_count == 0 or sheet.cell(1, 1).value != "タイトル":
    sheet.append_row(["タイトル", "リンク", "日付", "キーワード"])

# キーワード
keyword = "AI"

# GoogleニュースのRSSフィード
url = f"https://news.google.com/rss/search?q={keyword}&hl=ja&gl=JP&ceid=JP:ja"
feed = feedparser.parse(url)

# スプレッドシートに追記
for entry in feed.entries:
    sheet.append_row([
        entry.title,
        entry.link,
        entry.published,
        keyword
    ])
    time.sleep(1)

print(f"完了！{len(feed.entries)}件のニュースをGoogleスプレッドシートに保存しました！")