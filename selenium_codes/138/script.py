from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://help.pinterest.com/pt-br/contact#no-back")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR("#edit-pinterest-api-and-developer-tools-options > summary")).click()
time.sleep(1)
driver.find_element(By.ID("edit-pinterest-api-and-developer-tools-api-technical-support")).click()
time.sleep(3)
driver.quit()