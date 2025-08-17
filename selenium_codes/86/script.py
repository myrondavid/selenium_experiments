from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.netflix.com/br/")
driver.find_element(By.CSS_SELECTOR, '[data-uia="top-10-element-10"]').click()
driver.quit()