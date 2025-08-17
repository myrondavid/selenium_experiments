from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome()
driver.get("https://www.correios.com.br/")
driver.find_element(By.XPATH, "//a[@href='https://www.correios.com.br/enviar' and text()='Enviar']").click()
driver.find_element(By.XPATH, "//a[@href='https://www.correios.com.br/enviar/encomendas' and normalize-space()='Encomendas']").click()
driver.quit()