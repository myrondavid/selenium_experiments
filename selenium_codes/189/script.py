from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.vivareal.com.br")
element = driver.find_element(By.LINK_TEXT, "Festival da mudança")
element.click()