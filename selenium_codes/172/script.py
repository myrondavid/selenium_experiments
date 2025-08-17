from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome()

driver.get("https://www.estadao.com.br/economia/trump-brasil-nao-tem-sido-bom-eua-anuncio-tarifas/")

driver.find_element(By.XPATH, "//button[@aria-label='Salvar matéria']").click()

driver.quit()