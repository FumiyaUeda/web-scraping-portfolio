import os
import time
import base64
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("ANTICAPTCHA_API_KEY")
if not API_KEY:
    raise ValueError("ANTICAPTCHA_API_KEY not set in .env")

# Anti-Captcha endpoints
CREATE_TASK_URL = "https://api.anti-captcha.com/createTask"
GET_RESULT_URL  = "https://api.anti-captcha.com/getTaskResult"

# Target URL: Google reCAPTCHA demo page
URL = "https://www.google.com/recaptcha/api2/demo"

# Initialize WebDriver
service = Service(executable_path="drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service)

def fetch_and_capture():
    driver.get(URL)
    time.sleep(2)  # wait for demo to load
    screenshot = "full_page.png"
    driver.save_screenshot(screenshot)
    print(f"Saved screenshot: {screenshot}")
    return screenshot

def create_task(image_path):
    payload = {
        "clientKey": API_KEY,
        "task": {
            "type": "NoCaptchaTaskProxyless",
            "websiteURL": URL,
            "websiteKey": "6LeIxAcTAAAAAJcZVRqyHh71UMIEGNQ_MXjiZKhI",
            "softId": 0
        }
    }
    res = requests.post(CREATE_TASK_URL, json=payload).json()
    if res.get("errorId", 1) != 0:
        raise RuntimeError("createTask error: " + res.get("errorDescription", ""))
    return res["taskId"]

def get_solution(task_id, timeout=120, interval=5):
    payload = {"clientKey": API_KEY, "taskId": task_id}
    for _ in range(timeout // interval):
        time.sleep(interval)
        res = requests.post(GET_RESULT_URL, json=payload).json()
        if res.get("status") == "ready":
            return res["solution"]["gRecaptchaResponse"]
        print("Waiting for solution...")
    raise TimeoutError("Anti-Captcha solution timeout")

def submit_solution(token):
    # Inject the token into the recaptcha response textarea
    driver.execute_script(
        "document.getElementById('g-recaptcha-response').style.display = 'block';"
    )
    driver.execute_script(f"document.getElementById('g-recaptcha-response').innerHTML = '{token}';")
    # Submit form
    driver.find_element(By.ID, "recaptcha-demo-submit").click()
    time.sleep(2)
    print("After solving reCAPTCHA, page title:", driver.title)

if __name__ == "__main__":
    img = fetch_and_capture()
    task_id = create_task(img)
    print("Task created:", task_id)
    token = get_solution(task_id)
    print("Received token:", token)
    submit_solution(token)
    driver.quit()
