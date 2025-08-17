from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
import time


driver = webdriver.Chrome()

driver.get("https://search.folha.uol.com.br/?q=usa&site=todos")

time.sleep(2)

periodo_radio = driver.find_element(By.ID, "24")
periodo_radio.click()

filtrar_button = driver.find_element(By.XPATH, "//button[@type='submit' and text()='Filtrar']")
filtrar_button.click()

time.sleep(5)

driver.quit()