from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://faleconosco.correios.com.br/faleconosco/app/ouvidoria/intervencao/index.php")

wait = WebDriverWait(driver, 10)

protocolo_input = wait.until(EC.presence_of_element_located((By.ID, "txtProtocolo")))
protocolo_input.send_keys("123456789")

email_input = wait.until(EC.presence_of_element_located((By.ID, "txtEmail")))
email_input.send_keys("teste@example.com")

manifestacao_textarea = wait.until(EC.presence_of_element_located((By.ID, "txtManifestacao")))
manifestacao_textarea.send_keys("Esta é uma manifestação de teste com dados fictícios.")

driver.quit()