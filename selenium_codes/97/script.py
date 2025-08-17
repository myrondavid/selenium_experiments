from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.folha.uol.com.br/")
try:
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.CLASS_NAME, "c-notification-link-app__close"))).click()
except:
    pass
try:
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Não, obrigado']"))).click()
except:
    pass
target_element = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[data-metricsuolpdclick*="_5_titulo"]'))
)
target_element.click()