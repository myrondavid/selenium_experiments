from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.tecmundo.com.br")
search_input = driver.find_element(By.ID, "searchMenuInput")
search_input.send_keys("review Galaxy S25")
search_input.send_keys(Keys.ENTER)