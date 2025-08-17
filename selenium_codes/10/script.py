from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://br.pinterest.com/ideas/")
search_box = driver.find_element(By.CSS_SELECTOR, '[data-test-id="search-box-input"]')
search_box.send_keys("ideias de decoração")
search_box.send_keys(Keys.ENTER)