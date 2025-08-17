from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://economia.uol.com.br/colunas/graciliano-rocha/2025/07/07/copa-o-plano-da-nike-e-centauro-para-vender-1-milhao-de-camisas-oficiais.htm")
share_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Compartilhar']:not([disabled])"))
)
share_button.click()
driver.quit()