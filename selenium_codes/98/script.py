from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.correios.com.br")
time.sleep(3)
next_button = driver.find_element(By.XPATH, "//button[@data-resposta-proximo='respotas-proximo']")
next_button.click()
time.sleep(3)
driver.quit()