from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://denuncia.uol.com.br/")
driver.find_element(By.ID, "confirmation").click()
driver.find_element(By.ID, "terms").click()
driver.find_element(By.ID, "btn").click()
time.sleep(3)
driver.quit()