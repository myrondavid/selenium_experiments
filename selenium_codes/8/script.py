from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://www.correios.com.br")
time.sleep(2)
rastreamento_input = driver.find_element(By.ID, "objetos")
rastreamento_input.send_keys("AA123456789BR")
search_button = rastreamento_input.find_element(By.XPATH, "./following-sibling::button")
search_button.click()
time.sleep(5)
driver.quit()