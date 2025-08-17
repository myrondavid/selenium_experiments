from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://account-api.grupozap.com/vivareal/signup")
time.sleep(2)
email_registration_form = driver.find_element(By.XPATH, "//form[@class='container-form' and not(@action)]")
email_registration_form.find_element(By.ID, "text-nome-e-sobrenome").send_keys("Nome Teste")
email_registration_form.find_element(By.ID, "text-e-mail").send_keys("teste.email@example.com")
email_registration_form.find_element(By.ID, "password-senha-(mínimo-8-caracteres)").send_keys("Senha123!")
email_registration_form.find_element(By.ID, "text-telefone").send_keys("11987654321")
email_registration_form.find_element(By.CSS_SELECTOR, "button.btn-primary").click()
time.sleep(5)
driver.quit()