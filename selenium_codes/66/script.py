from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)

driver.get("https://www.r7.com")

playplus_link = driver.find_element(By.XPATH, "//a[@title='PlayPlus']/img[@alt='Logo do PlayPlus']/parent::a")
playplus_link.click()

driver.quit()