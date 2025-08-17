from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://mercadolibre.eightfold.ai/careers/apply?pid=25126053")
driver.find_element(By.ID, "Informa__es_de_contato_email").send_keys("teste@mail.com")
driver.find_element(By.ID, "Informa__es_de_contato_firstname").send_keys("Nome de Teste")
driver.find_element(By.ID, "Informa__es_de_contato_lastname").send_keys("Sobrenome de Teste")
driver.quit()