# RAG_MCP_LLM_Sales_data
売り上げデータ（CSV)をRAG+MCP＋LLMを使って月別一覧を表示する

# 5️⃣ 実行手順
## 1. 必要ライブラリをインストール
'''python
pip install anthropic mcp chromadb
''' 
## 2. データをベクトルDBに登録
python ingest.py
 
## 3. クライアントを実行
python client.py
