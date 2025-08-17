from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service = Service()
driver = webdriver.Chrome(service=service)
driver.get("https://www.extra.com.br")
WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

try:
    next_buttons = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.XPATH, "//button[contains(@class, 'slick-next')]"))
    )

    main_banner_next_button = next_buttons[2]

    for _ in range(5):
        main_banner_next_button.click()
        time.sleep(1)
finally:
    driver.quit()