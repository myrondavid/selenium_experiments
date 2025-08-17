from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.americanas.com.br/biscoito-recheio-morango-passatempo-nestle-130g-104994108/p")

time.sleep(3)

increase_button = driver.find_element(By.CSS_SELECTOR, '[data-testid="quantity-selector-increase"]')
increase_button.click()
time.sleep(0.5)
increase_button.click()
time.sleep(0.5)

buy_button = driver.find_element(By.CSS_SELECTOR, '[data-testid="buy-button"]')
buy_button.click()

time.sleep(5)
driver.quit()