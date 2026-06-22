from fastapi import FastAPI
import feedparser
import sqlite3
from datetime import datetime

app = FastAPI()

# DB初期化
def init_db():
    conn = sqlite3.connect("news.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            link TEXT,
            published TEXT,
            keyword TEXT,
            saved_at TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/")
def read_root():
    return {"message": "ニュースAPIサーバー起動中"}

@app.get("/news")
def get_news(keyword: str = "Python"):
    url = f"https://news.google.com/rss/search?q={keyword}&hl=ja&gl=JP&ceid=JP:ja"
    feed = feedparser.parse(url)
    
    conn = sqlite3.connect("news.db")
    c = conn.cursor()
    
    news_list = []
    for entry in feed.entries[:10]:
        c.execute("INSERT INTO news (title, link, published, keyword, saved_at) VALUES (?, ?, ?, ?, ?)",
                  (entry.title, entry.link, entry.published, keyword, datetime.now().isoformat()))
        news_list.append({
            "title": entry.title,
            "link": entry.link,
            "published": entry.published
        })
    
    conn.commit()
    conn.close()
    
    return {"keyword": keyword, "count": len(news_list), "news": news_list}

@app.get("/history")
def get_history():
    conn = sqlite3.connect("news.db")
    c = conn.cursor()
    c.execute("SELECT id, title, keyword, saved_at FROM news ORDER BY id DESC LIMIT 20")
    rows = c.fetchall()
    conn.close()
    
    return {"count": len(rows), "history": [
        {"id": r[0], "title": r[1], "keyword": r[2], "saved_at": r[3]} for r in rows
    ]}