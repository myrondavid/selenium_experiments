from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

service = Service()
driver = webdriver.Chrome()

driver.get("https://www.buscape.com.br")

fale_conosco_button = driver.find_element(By.LINK_TEXT, "Fale conosco")
fale_conosco_button.click()

time.sleep(3)

driver.quit()