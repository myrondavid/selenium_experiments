from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome()
driver.get("https://www.amazon.com.br")
driver.find_element(By.ID, "nav-search-submit-button").click()