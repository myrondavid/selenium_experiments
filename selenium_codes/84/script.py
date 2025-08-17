from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome()

url = "https://www.tecmundo.com.br"
driver.get(url)

for _ in range(3):
    next_button = driver.find_element(By.CLASS_NAME, "styles_custom_next__bAZrv")
    driver.execute_script("arguments[0].click();", next_button)

driver.quit()