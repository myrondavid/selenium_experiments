from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.netshoes.com.br")
second_carousel_ad = driver.find_element(By.XPATH, '//a[@psn="Banner_Full_2"]')
second_carousel_ad.click()
driver.quit()