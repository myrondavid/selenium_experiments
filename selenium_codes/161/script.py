from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome()

driver.get("https://www.twitch.tv/smzinho/clip/ToughMushyGrassKAPOW-XnKO5-xrnDjIkUXH")

follow_button = driver.find_element(By.XPATH, "//button[@data-a-target='follow-button']")

follow_button.click()

driver.quit()