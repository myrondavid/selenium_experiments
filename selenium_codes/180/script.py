from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.olx.com.br")
element = driver.find_element(By.CSS_SELECTOR, "a.olx-header__desapegar-button")
element.click()
driver.quit()