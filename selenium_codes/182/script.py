from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br")
driver.find_element(By.CSS_SELECTOR, "a[data-qa='header-cart-link']").click()
driver.quit()