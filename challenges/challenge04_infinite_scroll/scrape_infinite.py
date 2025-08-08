from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import csv, os, time

# Chromedriver 実行ファイルへのパス（Windowsは .exe を付ける）
DRIVER_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), '../../drivers/chromedriver.exe')
)

# ヘッドレスモード設定
options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

service = Service(executable_path=DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

def scrape_infinite(url, pause=2):
    driver.get(url)
    time.sleep(pause)

    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(pause)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    items = []
    # <article> タグを記事とみなす
    for art in driver.find_elements(By.TAG_NAME, 'article'):
        title_el = art.find_element(By.TAG_NAME, 'h2')
        title = title_el.text
        items.append({'title': title})

    return items

def save_csv(items, out_path):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['title'])
        writer.writeheader()
        writer.writerows(items)

def main():
    url = 'https://infinite-scroll.com/demo/full-page/'
    items = scrape_infinite(url)
    out_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../../data/raw/challenge04_infinite_scroll')
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'articles.csv')
    save_csv(items, out_path)
    print(f"Saved {len(items)} articles to {out_path}")
    driver.quit()

if __name__ == '__main__':
    main()
