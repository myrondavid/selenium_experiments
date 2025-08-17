from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://suamusica.com.br/kleytonsouza/kleyton-souza-tomando-uma-em-casa-2")
driver.find_element(By.CSS_SELECTOR, '[aria-label="Adicionar à fila"]').click()
driver.quit()