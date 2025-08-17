from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.twitch.tv/")
driver.find_element(By.XPATH, "//button[contains(., 'Entrar')]").click()
driver.quit()