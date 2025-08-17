from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome()

driver.get("https://www.linkedin.com/pulse/topics/home/?trk=guest_homepage-basic_guest_nav_menu_articles")

close_button = driver.find_element(By.CSS_SELECTOR, "button.modal__dismiss.sign-in-modal__dismiss")
close_button.click()

vagas_link = driver.find_element(By.CSS_SELECTOR, 'a[data-tracking-control-name="content-hub-home-page_guest_nav_menu_jobs"]')
vagas_link.click()

time.sleep(5)
driver.quit()