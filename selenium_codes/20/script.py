from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.aliexpress.com")
search_input = driver.find_element(By.ID, "search-words")
search_input.send_keys("smartwatch")
search_button = driver.find_element(By.CSS_SELECTOR, "input[title='submit']")
search_button.click()