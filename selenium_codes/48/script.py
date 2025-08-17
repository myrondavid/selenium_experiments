from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.correios.com.br/@@search?SearchableText=selo")
driver.find_element(By.LINK_TEXT, "alfabeticamente").click()
driver.quit()