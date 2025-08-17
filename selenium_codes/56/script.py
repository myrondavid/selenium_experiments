from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# chrome_options = Options()
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--disable-gpu")
# service = Service()
driver = webdriver.Chrome()
driver.get("https://www.olx.com.br")
time.sleep(3)
driver.find_element(By.ID, "accordioncategory-accordion-2000").click()
time.sleep(3)
driver.quit()