from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.pinterest.com")
driver.find_element(By.XPATH, "//button[.//div[text()='Criar conta']]").click()
driver.quit()