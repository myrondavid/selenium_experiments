from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com.br")
button = driver.find_element(By.NAME, "btnI")
button.click()
driver.quit()