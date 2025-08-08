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

    # 認証後に quotes を定義
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    # 取得データを CSV に出力
    with open("data/raw/challenge05_login/protected_quotes.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["quote", "author"])
        for q in quotes:
            text = q.find_element(By.CLASS_NAME, "text").text
            author = q.find_element(By.CLASS_NAME, "author").text
            writer.writerow([text, author])

if __name__ == "__main__":
    login_and_scrape()
    driver.quit()
