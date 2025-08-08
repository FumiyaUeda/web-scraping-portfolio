import os, csv, asyncio, aiohttp, json
from jsonschema import validate
from dotenv import load_dotenv

# （必要なら .env 読み込み）
# load_dotenv()
# API_KEY = os.getenv("API_KEY")

BASE_URL = "https://jsonplaceholder.typicode.com"
ENDPOINTS = {
    "posts":    f"{BASE_URL}/posts",
    "comments": f"{BASE_URL}/comments",
    "users":    f"{BASE_URL}/users"
}

# 各エンドポイント共通の簡易スキーマ（配列＋オブジェクト）
COMMON_SCHEMA = {
    "type": "array",
    "items": {"type": "object"}
}

async def fetch(name, session, url):
    headers = {"User-Agent": "Mozilla/5.0"}
    async with session.get(url, headers=headers) as resp:
        data = await resp.json()
        # 必要に応じてスキーマを分けたい場合は ENDPOINTS[name] 毎に用意
        validate(data, COMMON_SCHEMA)
        return name, data

async def main():
    os.makedirs("data/raw/challenge07_api", exist_ok=True)

    async with aiohttp.ClientSession() as session:
        # fetch タスクを並列生成
        tasks = [fetch(name, session, url) for name, url in ENDPOINTS.items()]
        # 実行＆結果受け取り
        for name, data in await asyncio.gather(*tasks):
            path = f"data/raw/challenge07_api/{name}.csv"
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                # データが空の場合をガード
                if not data:
                    continue
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            print(f"Finished scraping {name}.csv")

if __name__ == "__main__":
    asyncio.run(main())
