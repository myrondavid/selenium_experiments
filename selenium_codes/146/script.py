from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.letras.mus.br/contato.html")

try:
    wait = WebDriverWait(driver, 10)

    name_field = wait.until(EC.presence_of_element_located((By.ID, "name")))
    name_field.send_keys("Nome Fictício")

    email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
    email_field.send_keys("email.ficticio@example.com")

    message_field = wait.until(EC.presence_of_element_located((By.ID, "msg")))
    message_field.send_keys("Esta é uma mensagem de teste enviada por Selenium.")

    send_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[./span[text()='Enviar']]")))
    send_button.click()

    time.sleep(3)

finally:
    driver.quit()