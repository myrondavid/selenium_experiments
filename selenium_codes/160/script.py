from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://youtu.be/fJ9rUzIMcZQ?list=RDfJ9rUzIMcZQ")
time.sleep(5)
driver.find_element(By.XPATH, "//button[@title='Marcar como \"Gostei\"']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//button[@aria-label='Assistir mais tarde']").click()
time.sleep(2)
driver.quit()