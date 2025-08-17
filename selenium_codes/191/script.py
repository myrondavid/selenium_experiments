from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.correios.com.br")
elemento = driver.find_element(By.XPATH, "(//a[@class='info-link'][contains(.,'Preços e Prazos')])[1]")
elemento.click()