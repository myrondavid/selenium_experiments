from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.aliexpress.com")
driver.find_element(By.LINK_TEXT, "Alibaba Group Website").click()