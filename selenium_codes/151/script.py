from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

service = Service()
driver = webdriver.Chrome()

url = "https://www.amazon.com.br/Positivo-P28-FEATURE-PHONE/dp/B08P7X6XNG"
driver.get(url)

add_to_cart_button = driver.find_element(By.ID, "a-autoid-11")
add_to_cart_button.click()

driver.quit()