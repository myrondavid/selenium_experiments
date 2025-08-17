from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.americanas.com.br/")
time.sleep(2)
fourth_tab_button = driver.find_element(By.XPATH, "//button[@aria-label='Go to page 4 from fs-carousel']")
fourth_tab_button.click()
time.sleep(3)
driver.quit()