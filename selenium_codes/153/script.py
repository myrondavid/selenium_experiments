from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.olx.com.br")
favorite_button = driver.find_element(By.XPATH, '(//button[@data-testid="adcard-favorite"])[1]')
favorite_button.click()
driver.quit()