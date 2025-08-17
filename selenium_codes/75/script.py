from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://www.uol.com.br")
main_headline = driver.find_element(By.CLASS_NAME, "headlineMain__link")
main_headline.click()
driver.quit()