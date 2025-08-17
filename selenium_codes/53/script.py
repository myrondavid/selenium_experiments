from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.tecmundo.com.br/")
driver.implicitly_wait(10)
science_tab = driver.find_element(By.LINK_TEXT, "Ciência")
science_tab.click()
time.sleep(3)
driver.quit()