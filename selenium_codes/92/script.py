from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.estantevirtual.com.br")
elements = driver.find_elements(By.CSS_SELECTOR, 'a.banner-img[data-v-a8045ae2]')
elements[2].click()
driver.quit()