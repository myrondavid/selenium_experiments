from selenium import webdriver
from selenium.webdriver.common.by import By
from datetime import datetime
import time

driver = webdriver.Chrome()
driver.get("https://www1.folha.uol.com.br/enviesuanoticia/")

driver.find_element(By.ID, "sender_name").send_keys("Nome Ficticio")
driver.find_element(By.ID, "sender_email").send_keys("teste@example.com")
driver.find_element(By.ID, "sender_phone").send_keys("11999999999")
driver.find_element(By.ID, "sender_place").send_keys("Sao Paulo")
driver.find_element(By.ID, "message").send_keys("Isso é uma mensagem de teste para preencher o formulário automaticamente.")

current_date = datetime.now().strftime("%d/%m/%Y")
current_time = datetime.now().strftime("%H:%M")

driver.find_element(By.ID, "sender_date").send_keys(current_date)
driver.find_element(By.ID, "sender_time").send_keys(current_time)

auth_checkbox = driver.find_element(By.ID, "auth")
if not auth_checkbox.is_selected():
    auth_checkbox.click()

driver.find_element(By.XPATH, "//button[@type='submit' and text()='Enviar']").click()

time.sleep(5)
driver.quit()