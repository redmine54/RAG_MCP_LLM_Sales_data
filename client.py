#MCPサーバーを使ってClaudeに質問：
import anthropic
import json

client = anthropic.Anthropic()

# MCPサーバーの設定
mcp_servers = [
    {
        "type": "stdio",
        "command": "python",
        "args": ["mcp_server.py"],
        "name": "sales-rag-server"
    }
]

# Claudeに質問
response = client.beta.messages.create(
    model="claude-opus-4-5",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": "RAGで売上データを検索して、2024年の月別売上リストを表形式で作成してください。"
        }
    ],
    mcp_servers=mcp_servers,
    betas=["mcp-client-2025-04-04"]
)

print(response.content[0].text)
