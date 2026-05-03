#RAGのツールをMCPサーバーとして定義します：
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import chromadb
import json

app = Server("sales-rag-server")

# ChromaDB（ベクトルDB）の初期化
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("sales_data")

@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="search_sales",
            description="売上データをRAGで検索する",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "検索クエリ（例：2024年の月別売上）"
                    }
                },
                "required": ["query"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "search_sales":
        query = arguments["query"]

        # ベクトル検索
        results = collection.query(
            query_texts=[query],
            n_results=10
        )

        # 検索結果を整形
        docs = results["documents"][0]
        return [TextContent(
            type="text",
            text=json.dumps(docs, ensure_ascii=False)
        )]

async def main():
    async with stdio_server() as (read, write):
        await app.run(read, write, app.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
