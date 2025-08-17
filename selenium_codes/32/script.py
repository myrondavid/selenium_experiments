from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

url = "https://www.netshoes.com.br/chinelos?genero=menino&genero=menina&mi=hm_ger_mntop_CR-CAL-chinelos&psn=Menu_Top"
driver.get(url)

wait = WebDriverWait(driver, 10)

masculino_checkbox = wait.until(EC.element_to_be_clickable((By.ID, "genero-Masculino")))
masculino_checkbox.click()

size_16_checkbox = wait.until(EC.element_to_be_clickable((By.ID, "16")))
size_16_checkbox.click()

driver.quit()