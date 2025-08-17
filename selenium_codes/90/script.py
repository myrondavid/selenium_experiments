from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.aliexpress.com/")

try:
    first_tab_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='1']"))
    )
    first_tab_button.click()

    carousel_next_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'f1_t') and text()='Combos de ofertas']/following-sibling::div[contains(@class, 'f1_e0')]/div[contains(@class, 'f1_f3')]"))
    )
    carousel_next_button.click()

finally:
    driver.quit()