from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
search_input = driver.find_element(By.ID, "searchInput")
search_input.send_keys("História do Brasil")
search_input.send_keys(Keys.RETURN)
driver.quit()