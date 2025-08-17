from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.estadao.com.br/busca/?token=%257B%2522query%2522%253A%2522brasil%2522%257D")
politica_link = driver.find_element(By.XPATH, "//a[@title='Política' and text()='Política']")
politica_link.click()