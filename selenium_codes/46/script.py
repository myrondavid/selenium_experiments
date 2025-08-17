from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.reclameaqui.com.br/busca/?q=MERCADO%20LIVRE")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "categories-checkbox-4")))
logistica_checkbox = driver.find_element(By.ID, "categories-checkbox-4")
logistica_checkbox.click()
aplicar_button = driver.find_element(By.XPATH, "//button[text()='Aplicar']")
aplicar_button.click()
driver.quit()