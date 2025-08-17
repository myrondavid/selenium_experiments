from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://lista.mercadolivre.com.br/furadeira?sb=all_mercadolibre#D[A:furadeira]")

WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, ":R1b55ie:-trigger"))
).click()

WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Menor preço')]"))
).click()

time.sleep(5)
driver.quit()