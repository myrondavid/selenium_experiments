from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.twitch.tv")

time.sleep(5)

first_video = driver.find_element(By.CSS_SELECTOR, 'a[data-a-target="preview-card-image-link"]')
first_video.click()

time.sleep(10)
driver.quit()