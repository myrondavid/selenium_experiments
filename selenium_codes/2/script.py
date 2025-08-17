from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.youtube.com")
search_input = driver.find_element(By.NAME, "search_query")
search_input.send_keys("música relaxante")
search_button = driver.find_element(By.CSS_SELECTOR, 'button[aria-label="Search"]')
search_button.click()
time.sleep(5)
driver.quit()