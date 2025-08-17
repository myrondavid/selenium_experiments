from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.folha.uol.com.br/")
search_input = driver.find_element(By.ID, "query")
search_input.send_keys("crise hídrica 2025")
search_button = driver.find_element(By.XPATH, "//form[@action='https://search.folha.uol.com.br/']//button[@type='submit']")
search_button.click()