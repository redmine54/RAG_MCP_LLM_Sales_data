# CSVをベクトルDBに登録：
import chromadb
import csv

client = chromadb.Client()
collection = client.get_or_create_collection("sales_data")

# CSVを読み込んでベクトルDBに登録
documents = []
ids = []

with open("sales_data.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        text = f"{row['年月']} {row['商品']} 売上:{row['売上金額']}円 数量:{row['数量']}個"
        documents.append(text)
        ids.append(f"doc_{i}")

collection.add(documents=documents, ids=ids)
print("データ登録完了！")
