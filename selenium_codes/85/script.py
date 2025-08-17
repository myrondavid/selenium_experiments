from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://br.pinterest.com/ideas/animais/919400683386/")
time.sleep(3)
driver.find_element(By.XPATH, '//button[@aria-label="Rolar"]').click()
time.sleep(2)
driver.quit()