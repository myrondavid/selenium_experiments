from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.estadao.com.br/")
search_input = driver.find_element(By.XPATH, "//input[@placeholder='Buscar...']")
search_input.send_keys("eleições 2026")
search_button = driver.find_element(By.ID, "search-button-navbar")
search_button.click()