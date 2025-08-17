from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# chrome_options = Options()
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--no-sandbox")

# driver_path = '/usr/local/bin/chromedriver'
# service = Service(driver_path)
# driver = webdriver.Chrome(service=service, options=chrome_options)
driver = webdriver.Chrome()

driver.get("https://www.globo.com")

search_input = driver.find_element(By.ID, "header-search-input")
search_input.send_keys("BBB 2025")

search_button = driver.find_element(By.ID, "header-search-button")
search_button.click()

driver.quit()