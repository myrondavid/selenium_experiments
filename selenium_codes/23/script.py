from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.twitch.tv")

search_input = driver.find_element(By.CSS_SELECTOR, 'input[aria-label="Barra de busca"]')
search_input.send_keys("gameplay FIFA 2025")

search_button = driver.find_element(By.CSS_SELECTOR, 'button[aria-label="Buscar"]')
search_button.click()

time.sleep(5)
driver.quit()