from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://br.pinterest.com/search/pins/?q=gatos&rs=typed")
time.sleep(3)
video_filter = driver.find_element(By.ID, "Vídeos")
video_filter.click()
time.sleep(5)
driver.quit()