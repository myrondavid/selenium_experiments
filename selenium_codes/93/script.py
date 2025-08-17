from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.vivareal.com.br")
elements = driver.find_elements(By.CLASS_NAME, "categories__item")
if elements:
    elements[0].click()
time.sleep(3)
driver.quit()