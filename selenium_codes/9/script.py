from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com")
search_input = driver.find_element(By.CSS_SELECTOR, "input.search-global-typeahead__input")
search_input.send_keys("vaga desenvolvedor Python")
search_input.send_keys(Keys.ENTER)