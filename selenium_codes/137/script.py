from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.instagram.com")
driver.find_element(By.NAME, "username").send_keys("123456789")
driver.find_element(By.NAME, "password").send_keys("senhasenha")
driver.quit()