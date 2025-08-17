from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.r7.com")
button = driver.find_element(By.XPATH, "//button[@data-testid='button' and text()='FECHAR']")
button.click()
driver.quit()