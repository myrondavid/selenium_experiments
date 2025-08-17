from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.olx.com.br")

wait = WebDriverWait(driver, 10)
third_slide_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Slide 3 de 8']")))
third_slide_button.click()

driver.quit()