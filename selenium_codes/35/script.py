from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# chrome_options = Options()
# chrome_options.add_argument("--no-sandbox")
# chrome_options.add_argument("--disable-dev-shm-usage")

# service = Service('path/to/chromedriver') 

# driver = webdriver.Chrome(service=service, options=chrome_options)
driver = webdriver.Chrome()

url = "https://www.youtube.com/results?search_query=copa+do+mundo+de+clubes+2025"
driver.get(url)

time.sleep(3)

filtros_button = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Filtros de enquete']")
filtros_button.click()

time.sleep(5)

driver.quit()