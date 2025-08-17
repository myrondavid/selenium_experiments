from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://www.extra.com.br")

search_input = driver.find_element(By.ID, "search-input")
search_input.send_keys("smart TV")

search_button = driver.find_element(By.CSS_SELECTOR, "button.search__button[data-qa='header-search-submit']")
search_button.click()

# driver.quit()