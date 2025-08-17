from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://globoads.globo.com/")
try:
    cookie_accept_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "bannerButton"))
    )
    cookie_accept_button.click()
except:
    pass
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "newsletter-email-input")))
email_input = driver.find_element(By.ID, "newsletter-email-input")
email_input.send_keys("email@email.com")
checkbox = driver.find_element(By.CSS_SELECTOR, 'div.newsletter-text-content-term-cond input[type="checkbox"]')
if not checkbox.is_selected():
    checkbox.click()
send_button = driver.find_element(By.CSS_SELECTOR, 'button.newsletter-button-desktop.send-button[type="submit"]')
send_button.click()