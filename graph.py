import csv
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = 'MS Gothic'

# CSVからデータを読み込む
titles = []
prices = []

with open("books.csv", "r", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    next(reader)  # ヘッダーをスキップ

    for row in reader:
        titles.append(row[0][:20])  # タイトル（長いので20文字に切る）
        prices.append(float(row[1].replace("£", "")))  # 価格を数字に変換

# グラフを作成
plt.figure(figsize=(12, 6))
plt.barh(titles, prices, color="steelblue")
plt.xlabel("価格（£）")
plt.title("本の価格一覧")
plt.tight_layout()
plt.savefig("books_graph.png")
plt.show()

print("完了！books_graph.pngに保存しました！")
