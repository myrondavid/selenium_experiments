from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920x1080")
service = Service()
driver = webdriver.Chrome()
driver.get("https://www.amazon.com.br")
next_button = driver.find_element(By.XPATH, "//a[@aria-label='Carousel next slide']")
for _ in range(2):
    next_button.click()
driver.quit()