from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import csv
import os
import time

# Chromedriver 実行ファイルへのパス
DRIVER_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../drivers/chromedriver.exe'))

# ヘッドレスモード設定
options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

# ChromeDriver を起動
service = Service(executable_path=DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

def scrape(url):
    driver.get(url)
    time.sleep(3)  # JavaScript 実行待ち
    items = []
    # 動的に生成される引用句を抽出
    for card in driver.find_elements(By.CSS_SELECTOR, '.quote'):
        text   = card.find_element(By.CSS_SELECTOR, '.text').text
        author = card.find_element(By.CSS_SELECTOR, '.author').text
        items.append({'quote': text, 'author': author})
    return items

def save_csv(items, out_path):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['quote', 'author'])
        writer.writeheader()
        writer.writerows(items)

def main():
    # 動的レンダリング対応サイト
    url = 'http://quotes.toscrape.com/js/'
    items = scrape(url)

    out_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../../data/raw/challenge03_dynamic')
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'quotes.csv')

    save_csv(items, out_path)
    print(f"Saved {len(items)} quotes to {out_path}")

    driver.quit()

if __name__ == '__main__':
    main()
