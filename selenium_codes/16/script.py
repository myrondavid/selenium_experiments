from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get("https://www.americanas.com.br")
search_input = driver.find_element(By.CSS_SELECTOR, 'input[data-testid="fs-input"][data-fs-search-input-field-input="true"]')
search_input.send_keys("livro de ficção científica")
search_button = driver.find_element(By.CSS_SELECTOR, 'button[data-testid="fs-search-button"][type="submit"]')
search_button.click()