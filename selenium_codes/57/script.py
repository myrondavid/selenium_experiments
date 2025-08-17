from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://www.youtube.com")
driver.find_element(By.LINK_TEXT, "Direitos autorais").click()
driver.quit()