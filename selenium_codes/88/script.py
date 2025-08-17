from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.buscape.com.br")
prev_button = driver.find_element(By.CSS_SELECTOR, "button.ArrowButton_Prev__ump09.NavigationArrow_NavigationAction__LMFpT")
for _ in range(3):
    prev_button.click()
driver.quit()