from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com")

element = driver.find_element(By.LINK_TEXT, "Marketing")
element.click()