from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.estantevirtual.com.br/auth/login")
wait = WebDriverWait(driver, 10)
email_field = wait.until(EC.presence_of_element_located((By.ID, "user")))
email_field.send_keys("mail@mail.com")
password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
password_field.send_keys("senhasenha")
submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[./span[text()='Acessar conta']]")))
submit_button.click()