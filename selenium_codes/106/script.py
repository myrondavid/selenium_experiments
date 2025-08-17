from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br")
time.sleep(3)
driver.find_element(By.XPATH, "//img[contains(@alt, 'Cupom de Desconto')]/ancestor::a").click()
time.sleep(5)
driver.quit()