from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.netshoes.com.br")
driver.find_element(By.LINK_TEXT, "TIRE SUAS DÚVIDAS").click()