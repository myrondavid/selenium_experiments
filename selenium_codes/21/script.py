from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://vivo.com.br/para-voce")

WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "main-menu-busca"))).click()
WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "siteSearch"))).send_keys("planos de celular")
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".site-search__icon--search"))).click()

driver.quit()