from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.reclameaqui.com.br")
wait = WebDriverWait(driver, 10)

melhores_empresas_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[title='Melhores empresas']")))
melhores_empresas_button.click()

educacao_card = wait.until(EC.element_to_be_clickable((By.ID, "home_card_educa")))
educacao_card.click()