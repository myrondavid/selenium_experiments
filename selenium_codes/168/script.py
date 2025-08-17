from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.extra.com.br/pneu-westlake-aro-15-185-60r15-84h-z108-cr65764/p/1570911704")
favorite_button = driver.find_element(By.XPATH, "//button[@aria-label='Adicionar aos favoritos']")
favorite_button.click()
driver.quit()