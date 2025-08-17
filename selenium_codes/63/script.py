from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.buscape.com.br/")
element = driver.find_element(By.XPATH, "//a[@href='https://www.buscape.com.br/cupom-de-desconto']")
element.click()
driver.quit()