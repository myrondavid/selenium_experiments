from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://privacy-central.securiti.ai/#/dsr/c2729d94-118b-4567-b93b-29c57fd9b2ff")
driver.maximize_window()

WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

# try:
#     close_modal_button = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Close Modal']")))
#     close_modal_button.click()
# except:
#     pass

# try:
#     high_contrast_checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='checkbox'][aria-label='Habilite alto contraste para maior visibilidade']")))
#     if high_contrast_checkbox.get_attribute("aria-checked") == "false":
#         high_contrast_checkbox.click()
# except:
#     pass

user_type_radio = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "ev2pfue-ehpgbtn-consumidor")))
user_type_radio.click()

ticket_type_radio = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "ebb9t9c-ehpgbtn-access")))
ticket_type_radio.click()

try:
    choices_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input.choices__input--cloned[role='textbox']")))
    choices_input.click()
except:
    pass

request_details_textarea = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "requestDetails")))
request_details_textarea.send_keys("Esta e uma solicitacao de teste para preencher o formulario.")

first_name_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "first_name")))
first_name_input.send_keys("Maria")

last_name_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "last_name")))
last_name_input.send_keys("Souza")

dob_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[placeholder='yyyy-MM-dd'][readonly='readonly'][tabindex='0']")))
dob_input.click()

month_dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "select.flatpickr-monthDropdown-months")))
Select(month_dropdown).select_by_index(0)

year_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input.numInput.cur-year")))
year_input.clear()
year_input.send_keys("2000")

dob_input.click()

cpf_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "cpf_brazil")))
cpf_input.send_keys("12345678901")

email_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "email")))
email_input.send_keys("maria.souza@example.com")

phone_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "phone")))
phone_input.send_keys("11987654321")

file_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file'][aria-hidden='true']")))
dummy_file_path = "C:\\dummy_document.txt"
file_input.send_keys(dummy_file_path)

submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "submit")))
submit_button.click()

time.sleep(3)

driver.quit()