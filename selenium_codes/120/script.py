from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://www.climatempo.com.br")
time.sleep(3)
try:
    close_button = driver.find_element(By.ID, "closeGeolocationInstructionsModal")
    close_button.click()
    time.sleep(2)
except:
    pass
driver.quit()