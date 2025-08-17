from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/signup")
email_phone_field = driver.find_element(By.ID, "email-or-phone")
email_phone_field.send_keys("usuarioficticio@example.com")
password_field = driver.find_element(By.ID, "password")
password_field.send_keys("SenhaFicticia123!")
submit_button = driver.find_element(By.ID, "join-form-submit")
submit_button.click()
driver.quit()