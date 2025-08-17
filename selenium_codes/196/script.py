from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://www.tecmundo.com.br/")
element = driver.find_element(By.XPATH, "//a[@href='https://www.tecmundo.com.br/ciencia']")
element.click()
driver.quit()