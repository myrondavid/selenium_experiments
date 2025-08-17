from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.globo.com/")
time.sleep(2)

menu_button = driver.find_element(By.ID, "menu-toggle")
menu_button.click()
time.sleep(2)

previsao_tempo_link = driver.find_element(By.CSS_SELECTOR, 'a[aria-label="Previsão do tempo"]')
previsao_tempo_link.click()
time.sleep(5)

driver.quit()