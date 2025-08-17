from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br/c?Filtro=D77258&Ordenacao=maisVendidos")

checkbox_element = driver.find_element(By.ID, "id-label-Preco-Ate-R$-199")
checkbox_element.click()

# driver.quit()