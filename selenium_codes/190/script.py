from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.jusbrasil.com.br")
pesquisa_juridica_button = driver.find_element(By.XPATH, "//button/span[text()='Pesquisa Jurídica']")
pesquisa_juridica_button.click()
driver.quit()