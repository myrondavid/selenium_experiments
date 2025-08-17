from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.jusbrasil.com.br")
search_input = driver.find_element(By.ID, "term-input")
search_input.send_keys("imposto de renda 2025")
search_button = driver.find_element(By.CSS_SELECTOR, "button[aria-label='pesquisar']")
search_button.click()