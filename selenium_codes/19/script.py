from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.netshoes.com.br")
search_input = driver.find_element(By.ID, "search")
search_input.send_keys("tênis de corrida")
search_button = driver.find_element(By.CSS_SELECTOR, "button.search__button")
search_button.click()