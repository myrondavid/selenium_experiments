from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.google.com.br")
search_box = driver.find_element(By.ID, "APjFqb")
search_box.send_keys("flores")
search_box.send_keys(Keys.RETURN)

driver.quit()