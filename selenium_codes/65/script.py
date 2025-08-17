from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.folha.uol.com.br/")
main_headline = driver.find_element(By.CSS_SELECTOR, "a.c-main-headline__url")
main_headline.click()
driver.quit()