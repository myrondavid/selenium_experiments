from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# chrome_options = Options()
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--no-sandbox")
# chrome_options.add_argument("--disable-dev-shm-usage")
driver_service = Service()
# driver = webdriver.Chrome(service=driver_service, options=chrome_options)
driver = webdriver.Chrome(service=driver_service)

driver.get("https://www.amazon.com.br/")
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys("notebook")
search_button = driver.find_element(By.ID, "nav-search-submit-button")
search_button.click()
driver.quit()