from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome()
driver.get("https://www.tecmundo.com.br/busca/xbox")

dropdown_button = driver.find_element(By.ID, "dropdownDefaultButton")
dropdown_button.click()