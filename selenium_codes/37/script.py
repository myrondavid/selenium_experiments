from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# chrome_options = Options()
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--no-sandbox")
# chrome_options.add_argument("--disable-dev-shm-usage")

# service = Service(executable_path='chromedriver')
# driver = webdriver.Chrome(service=service, options=chrome_options)
driver = webdriver.Chrome()

driver.get("https://www.vivareal.com.br/aluguel/")

time.sleep(3)

try:
    apartamento_label = driver.find_element(By.XPATH, "//label[@data-testid='multiselect-item-apartamento']")
    apartamento_checkbox = apartamento_label.find_element(By.TAG_NAME, "input")
    apartamento_checkbox.click()
    time.sleep(2)
finally:
    driver.quit()