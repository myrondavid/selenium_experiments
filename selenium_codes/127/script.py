from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://conta.olx.com.br/cadastro")

wait = WebDriverWait(driver, 10)

cpf_input = wait.until(EC.presence_of_element_located((By.ID, "documentType")))
cpf_input.clear()
cpf_input.send_keys("12345678901")

full_name_input = wait.until(EC.presence_of_element_located((By.ID, "input-fullName")))
full_name_input.clear()
full_name_input.send_keys("Nome Ficticio Sobrenome")

nickname_input = wait.until(EC.presence_of_element_located((By.ID, "nickname")))
nickname_input.clear()
nickname_input.send_keys("NicknameTest")

birth_date_input = wait.until(EC.presence_of_element_located((By.ID, "input-birthDate")))
birth_date_input.send_keys("1990-01-01")

email_input = wait.until(EC.presence_of_element_located((By.ID, "input-1")))
email_input.clear()
email_input.send_keys("ficticio.email@example.com")

password_input = wait.until(EC.presence_of_element_located((By.ID, "password-input")))
password_input.clear()
password_input.send_keys("Senha@123Teste!")

register_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[span[text()='Cadastre-se']]")))
register_button.click()