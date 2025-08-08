from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import csv
import time

# 認証情報
USERNAME = "admin"
PASSWORD = "admin"

# ChromeDriver サービス設定
service = Service(executable_path="drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service)

def login_and_scrape():
    # ログインページへアクセス
    driver.get("http://quotes.toscrape.com/login")
    time.sleep(1)

    # フォームに入力して送信
    driver.find_element(By.ID, "username").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
    time.sleep(1)

    # 全ページの名言要素を格納するリスト
    all_quotes = []
    # 初回ページの取得
    quotes = driver.find_elements(By.CLASS_NAME, "quote")
    all_quotes.extend(quotes)

    # ページネーション対応: Nextリンクをクリックしてループ
    while True:
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, ".next a")
            next_btn.click()
            time.sleep(1)
            quotes = driver.find_elements(By.CLASS_NAME, "quote")
            all_quotes.extend(quotes)
        except Exception:
            break  # 次リンクがなければ終了

    # CSV に一括出力
    with open("data/raw/challenge05_login/protected_quotes.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["quote", "author"])
        for q in all_quotes:
            text = q.find_element(By.CLASS_NAME, "text").text
            author = q.find_element(By.CLASS_NAME, "author").text
            writer.writerow([text, author])

if __name__ == "__main__":
    login_and_scrape()
    driver.quit()
