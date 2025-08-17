from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/jobs/search?trk=content-hub-home-page_guest_nav_menu_jobs&position=1&pageNum=0")

WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[./span/strong[text()='Tempo integral']]"))
).click()

driver.quit()