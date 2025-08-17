from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://tiresuaduvida.buscape.com.br/hc/pt-br/requests/new?ticket_form_id=1900000220267")

wait = WebDriverWait(driver, 10)

email_field = wait.until(EC.presence_of_element_located((By.ID, "request_anonymous_requester_email")))
email_field.send_keys("Texto de teste")

name_field = wait.until(EC.presence_of_element_located((By.ID, "request_custom_fields_6488167176852")))
name_field.send_keys("Texto de teste")

cpf_field = wait.until(EC.presence_of_element_located((By.ID, "request_custom_fields_18132232504340")))
cpf_field.send_keys("Texto de teste")

phone_field = wait.until(EC.presence_of_element_located((By.ID, "request_custom_fields_4413296519188")))
phone_field.send_keys("Texto de teste")

order_number_field = wait.until(EC.presence_of_element_located((By.ID, "request_custom_fields_24337625")))
order_number_field.send_keys("Texto de teste")

date_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@class='datepicker' and @type='text']")))
date_field.send_keys("Texto de teste")

token_field = wait.until(EC.presence_of_element_located((By.ID, "request_custom_fields_33229721495060")))
token_field.send_keys("Texto de teste")

subject_field = wait.until(EC.presence_of_element_located((By.ID, "request_subject")))
subject_field.send_keys("Texto de teste")

description_field = wait.until(EC.presence_of_element_located((By.ID, "request_description")))
description_field.send_keys("Texto de teste")