from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://meu.estadao.com.br/fale-conosco")
time.sleep(2)
select_element = driver.find_element(By.ID, "input_assunto")
select = Select(select_element)
select.select_by_value("29")
pessoa_fisica_radio = driver.find_element(By.XPATH, "//input[@name='pessoa' and @value='fisica']")
pessoa_fisica_radio.click()
email_input = driver.find_element(By.ID, "input_email")
email_input.send_keys("test@example.com")
telefone_input = driver.find_element(By.ID, "input_telefone")
telefone_input.send_keys("1122334455")
celular_input = driver.find_element(By.ID, "input_celular")
celular_input.send_keys("11987654321")
mensagem_textarea = driver.find_element(By.ID, "textarea_mensagem")
mensagem_textarea.send_keys("Esta é uma mensagem de teste para preencher o formulário.")
submit_button = driver.find_element(By.CSS_SELECTOR, "button.salvar-dados")
submit_button.click()
time.sleep(5)
driver.quit()