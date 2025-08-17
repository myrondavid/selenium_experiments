from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.mercadolivre.com.br")
driver.maximize_window()
time.sleep(2)
element = driver.find_element(By.XPATH, '//button[@aria-label="Anterior" and contains(@class, "andes-carousel-snapped__control--previous")]')
element.click()
time.sleep(2)
driver.quit()