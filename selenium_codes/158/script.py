from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://pt.aliexpress.com/item/1005009125138386.html")
time.sleep(3)
add_to_cart_button = driver.find_element(By.CLASS_NAME, "add-to-cart--addtocart--Qhoji3M")
add_to_cart_button.click()
time.sleep(5)
driver.quit()