from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://www.climatempo.com.br/fale-conosco")

wait = WebDriverWait(driver, 10)

try:
    cookie_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.cookie-consent-btn")))
    cookie_button.click()
except:
    pass

contact_form = wait.until(EC.presence_of_element_located((By.ID, "contactUs")))

subject_dropdown_element = contact_form.find_element(By.ID, "subject")
subject_dropdown = Select(subject_dropdown_element)
subject_dropdown.select_by_index(len(subject_dropdown.options) - 1)

name_input = contact_form.find_element(By.ID, "name")
name_input.send_keys("Nome Ficticio")

email_input = contact_form.find_element(By.ID, "email")
email_input.send_keys("email.ficticio@example.com")

phone_input = contact_form.find_element(By.ID, "phone")
phone_input.send_keys("11987654321")

title_input = contact_form.find_element(By.ID, "title")
title_input.send_keys("Titulo da Mensagem Ficticio")

message_textarea = contact_form.find_element(By.ID, "message")
message_textarea.send_keys("Esta eh uma mensagem de teste ficticia para preenchimento de formulario.")