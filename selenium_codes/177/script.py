from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.youtube.com")
button = driver.find_element(By.XPATH, "//button[./div[text()='Música']]")
button.click()
driver.quit()