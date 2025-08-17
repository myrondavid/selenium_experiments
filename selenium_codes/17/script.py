from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br")
search_input = driver.find_element(By.ID, "search-input")
search_input.send_keys("geladeira frost free")
search_button = driver.find_element(By.CSS_SELECTOR, "button[data-qa='header-search-submit']")
search_button.click()
driver.quit()