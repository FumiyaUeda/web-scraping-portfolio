import requests
from bs4 import BeautifulSoup
import csv
import os

# ページネーション対応：Books to Scrape サイトを対象
BASE_URL = 'http://books.toscrape.com/catalogue/page-{}.html'
HEADERS  = {'User-Agent': 'Mozilla/5.0'}

def scrape_page(page_num):
    url = BASE_URL.format(page_num)
    resp = requests.get(url, headers=HEADERS)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'html.parser')
    items = []
    for card in soup.select('.product_pod'):
        title = card.select_one('h3 a')['title']
        price = card.select_one('.price_color').get_text(strip=True)
        link = 'http://books.toscrape.com/catalogue/' + card.select_one('h3 a')['href']
        items.append({
            'title': title,
            'price': price,
            'link': link
        })
    return items

def main():
    all_items = []
    # 1ページ目から5ページ目までを取得
    for page in range(1, 6):
        print(f"Scraping page {page}...")
        all_items.extend(scrape_page(page))

    # 出力先ディレクトリ・ファイル設定
    out_dir = os.path.join(os.path.dirname(__file__), '../../data/raw/challenge02_pagination')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.abspath(os.path.join(out_dir, 'books.csv'))

    # CSV書き出し
    with open(out_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'price', 'link'])
        writer.writeheader()
        writer.writerows(all_items)

    print(f"Saved {len(all_items)} books to {out_path}")

if __name__ == '__main__':
    main()
