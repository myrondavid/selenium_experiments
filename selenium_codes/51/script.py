from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:P%C3%A1gina_principal")
geografia_link = driver.find_element(By.LINK_TEXT, "Geografia")
geografia_link.click()
driver.quit()