from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.extra.com.br/smartphone-jovi-v50-lite-5g-preto-eclipse-256gb-8gb-ram-dimensity-6300-tela-amoled-6-77-120hz-camera-traseira-50mp-android-15-e-ip65/p/55069232")

WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Ver mais opções de pagamento')]"))
).click()

# The HTML provided does not contain the 'Pix' element within any modal.
# Therefore, clicking 'Pix' cannot be performed based solely on the provided HTML.