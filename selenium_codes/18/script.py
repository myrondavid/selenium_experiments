from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.buscape.com.br")

try:
    search_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[data-test='input-search']"))
    )
    search_input.send_keys("televisão 4K")

    search_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Buscar']"))
    )
    search_button.click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("busca/televisao+4k")
    )

finally:
    driver.quit()