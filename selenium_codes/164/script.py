from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.letras.mus.br/alex-warren/ordinary/")
driver.find_element(By.XPATH, "//button[span[text()='Adicionar aos favoritos']]").click()