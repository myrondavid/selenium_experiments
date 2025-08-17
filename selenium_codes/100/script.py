from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

service = Service()
driver = webdriver.Chrome()

driver.get("https://www.paguemenos.com.br/")

for _ in range(6):
    next_button = driver.find_element(By.XPATH, "//button[@aria-label='Next Slide' and contains(@class, 'vtex-slider-layout-0-x-sliderRightArrow--banner-principal')]")
    next_button.click()
    time.sleep(1)

driver.quit()