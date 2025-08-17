from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.reclameaqui.com.br/login/consumidor/")
driver.find_element(By.ID, "username").send_keys("email@email.com")
driver.find_element(By.ID, "password").send_keys("senhasenha")
driver.find_element(By.ID, "login_novo_entrar").click()