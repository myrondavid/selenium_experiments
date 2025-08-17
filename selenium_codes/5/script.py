from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.mercadolivre.com.br")

search_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "cb1-edit"))
)
search_input.send_keys("fones de ouvido sem fio")

search_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.nav-search-btn[type='submit']"))
)
search_button.click()

driver.quit()