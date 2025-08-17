from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com.br")

try:
    amazon_music_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'hmenu-item') and contains(., 'Amazon Music')]"))
    )
    amazon_music_link.click()
    time.sleep(5)

finally:
    driver.quit()