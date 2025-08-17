from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.olx.com.br")
search_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "oraculo-23-input"))
)
search_input.send_keys("smartphone usado")
search_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-ds-component='Oraculo-Button']"))
)
search_button.click()