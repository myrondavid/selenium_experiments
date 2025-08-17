from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.twitch.tv")

wait = WebDriverWait(driver, 20)

next_video_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-a-target='featured-item-right-button']")))
next_video_button.click()
next_video_button.click()

pause_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-a-target='player-play-pause-button'][data-a-player-state='playing']")))
pause_button.click()

driver.quit()