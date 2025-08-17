from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.aliexpress.com/")
driver.find_element(By.CSS_SELECTOR, "a[href='https://www.aliexpress.com/p/shoppingcart/index.html']").click()