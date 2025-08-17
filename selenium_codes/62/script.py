from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br")

wait = WebDriverWait(driver, 10)

departamentos_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Departamentos'][id='menu-0-trigger']")))
departamentos_button.click()

tvs_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[label='TVs'][data-qa='header-menu-primary-link-0-2']")))
tvs_link.click()