from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service(executable_path="/usr/local/bin/chromedriver")
driver = webdriver.Chrome()

driver.get("https://ge.globo.com/")

video_element = driver.find_element(By.XPATH, "//a[@data-video-id]")
video_element.click()
time.sleep(3)

driver.quit()