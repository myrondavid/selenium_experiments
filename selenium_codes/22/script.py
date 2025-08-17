from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.tudogostoso.com.br/")

try:
    cookie_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "cookie-banner-close"))
    )
    cookie_button.click()
except:
    pass

search_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)
search_input.send_keys("receitas fitness")

search_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "form.js-search-desktop button.search-submit"))
)
search_button.click()

time.sleep(5)
driver.quit()