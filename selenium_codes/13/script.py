from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service

service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.tecmundo.com.br/")
search_input = driver.find_element(By.ID, "searchMenuInput")
search_input.send_keys("lançamentos iPhone")
search_input.send_keys(Keys.RETURN)