import os
import time
import random
import configparser
import pyautogui

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import undetected_chromedriver as uc
from seleniumwire.undetected_chromedriver import Chrome

import storage
import alerting

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)
DEMO_MODE = config.getboolean('system', 'demo_mode', fallback=True)

chrome_options = uc.ChromeOptions()
caps = DesiredCapabilities().CHROME
caps["pageLoadStrategy"] = "eager"
chrome_options.add_argument("--user-data-dir=profile")

print("[WORKER] Initializing undetected_chromedriver...")
driver = Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options,
    version_main=113,
    desired_capabilities=caps
)
driver.set_window_size(1024, 700)

try:
    print("[WORKER] Starting Data Extraction Loop...")
    while True:
        task = storage.get_next_task()
        if not task:
            print("[WORKER] No pending tasks. Sleeping...")
            time.sleep(10)
            continue

        target_url = task['url']
        task_id = task['id']
        print(f"[WORKER] Processing Task #{task_id}: {target_url}")

        driver.get(url=target_url)
        time.sleep(random.randint(2, 5) if not DEMO_MODE else 2)

        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            page_title = driver.title
            print(f"[WORKER] Extracted data from {target_url} | Title: {page_title}")
            storage.mark_task_completed(task_id)
        except Exception as parse_err:
            print(f"[WORKER] Error parsing {target_url}: {parse_err}")

except Exception as ex:
    print(f"[CRITICAL ERROR]: {ex}")
    if not DEMO_MODE:
        pyautogui.screenshot('error.png')
        alerting.send_alert_with_screenshot("Падение парсера", 'error.png')
        if os.path.exists('error.png'): os.remove('error.png')
finally:
    print("[WORKER] Shutting down browser...")
    driver.close()
    driver.quit()