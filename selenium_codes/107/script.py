from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

driver = webdriver.Chrome()
driver.get("https://www.netshoes.com.br")

try:
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "floater-banner__close"))
    )
    close_button = driver.find_element(By.CLASS_NAME, "floater-banner__close")
    if close_button.is_displayed() and close_button.is_enabled():
        close_button.click()
except (NoSuchElementException, TimeoutException):
    pass

try:
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CLASS_NAME, "modal__close-btn"))
    )
    close_button = driver.find_element(By.CLASS_NAME, "modal__close-btn")
    if close_button.is_displayed() and close_button.is_enabled():
        close_button.click()
except (NoSuchElementException, TimeoutException):
    pass

driver.quit()