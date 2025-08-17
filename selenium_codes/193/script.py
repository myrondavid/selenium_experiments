from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.find_element(By.CSS_SELECTOR, "[data-testid='open-registration-form-button']").click()