import requests
from bs4 import BeautifulSoup
import csv
import os

# User-Agent ヘッダーでアクセス
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def main():
    url = 'https://ja.wikipedia.org/wiki/国の人口順リスト_(2019年)'
    resp = requests.get(url, headers=HEADERS)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'html.parser')

    # 最初の wikitable テーブルを取得（UN Statisticsのデータ一覧）
    table = soup.find('table', {'class': 'wikitable'})
    if table is None:
        raise RuntimeError("テーブルが見つかりません")

    rows = table.find_all('tr')[1:]  # ヘッダー除く

    data = []
    for tr in rows:
        cols = tr.find_all('td')
        if len(cols) < 3:
            continue
        # 列: 0=順位, 1=国・地域, 2=推計人口
        country = cols[1].get_text(strip=True)
        population = cols[2].get_text(strip=True).split('[')[0].replace(',', '')
        data.append({'country': country, 'population': population})

    out_dir = os.path.join(os.path.dirname(__file__), '../../data/raw/challenge01_static')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'countries.csv')

    with open(out_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['country','population'])
        writer.writeheader()
        writer.writerows(data)

    print(f"Saved {len(data)} countries with population to {out_path}")

if __name__ == '__main__':
    main()
