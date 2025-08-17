from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.estantevirtual.com.br")
element = driver.find_element(By.XPATH, "//a/img[@alt='Lançamentos']/parent::a")
element.click()
driver.quit()