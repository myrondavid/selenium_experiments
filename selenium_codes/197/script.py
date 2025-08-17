from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.estadao.com.br")
driver.find_element(By.CSS_SELECTOR, 'a[title="Jornal Digital"]').click()
driver.quit()