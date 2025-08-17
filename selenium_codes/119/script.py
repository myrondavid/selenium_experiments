from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.tecmundo.com.br")

first_short_video = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "a.styles_short_container__J3BOj"))
)
first_short_video.click()

time.sleep(2)

close_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "btn_close"))
)
close_button.click()

driver.quit()