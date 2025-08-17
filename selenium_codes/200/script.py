from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.uol.com.br/")
element = driver.find_element(By.LINK_TEXT, "Email")
element.click()
driver.quit()