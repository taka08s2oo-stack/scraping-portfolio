import feedparser
from datetime import date

# 検索キーワード
keyword = "AI"

# GoogleニュースのRSSフィード
url = f"https://news.google.com/rss/search?q={keyword}&hl=ja&gl=JP&ceid=JP:ja"

# フィードを取得
feed = feedparser.parse(url)

# HTMLを作成
html = f"""
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>{keyword}ニュースレポート</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; }}
        h1 {{ color: #333; border-bottom: 2px solid #333; padding-bottom: 10px; }}
        .news-item {{ margin: 20px 0; padding: 15px; border-left: 4px solid #0066cc; background: #f9f9f9; }}
        .news-item a {{ color: #0066cc; font-size: 16px; font-weight: bold; text-decoration: none; }}
        .news-item a:hover {{ text-decoration: underline; }}
        .date {{ color: #999; font-size: 12px; margin-top: 8px; }}
        .count {{ color: #666; margin-bottom: 20px; }}
    </style>
</head>
<body>
    <h1>📰 {keyword}ニュースレポート</h1>
    <p class="count">取得日: {date.today()} ／ 件数: {len(feed.entries)}件</p>
"""

for entry in feed.entries:
    html += f"""
    <div class="news-item">
        <a href="{entry.link}" target="_blank">{entry.title}</a>
        <div class="date">📅 {entry.published}</div>
    </div>
"""

html += """
</body>
</html>
"""

# HTMLファイルに保存
with open("news_report.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"完了！{len(feed.entries)}件のニュースをnews_report.htmlに保存しました！")