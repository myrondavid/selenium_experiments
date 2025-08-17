from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.zoom.com.br/search?q=celular")
element = driver.find_element(By.ID, "save-product-12547937")
element.click()
driver.quit()