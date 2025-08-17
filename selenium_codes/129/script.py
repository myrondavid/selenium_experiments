from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://americanasemail-ssrxtfqs5q-rj.a.run.app/")

time.sleep(2)

name_input = driver.find_element(By.ID, "lpname")
name_input.send_keys("Nome Ficticio Teste")

email_input = driver.find_element(By.ID, "lpemail")
email_input.send_keys("teste.ficticio@example.com")

cpf_input = driver.find_element(By.ID, "lpcpf")
cpf_input.send_keys("12345678901")

phone_input = driver.find_element(By.ID, "lptelefone")
phone_input.send_keys("99999999999")

origem_contato_select = Select(driver.find_element(By.ID, "origemcontato"))
origem_contato_select.select_by_index(len(origem_contato_select.options) - 1)

assunto_select = Select(driver.find_element(By.ID, "assunto"))
assunto_select.select_by_index(len(assunto_select.options) - 1)

categoria_select = Select(driver.find_element(By.ID, "categoria"))
categoria_select.select_by_index(len(categoria_select.options) - 1)

motivos_select = Select(driver.find_element(By.ID, "motivos"))
motivos_select.select_by_index(len(motivos_select.options) - 1)

resumo_textarea = driver.find_element(By.ID, "resumo")
resumo_textarea.send_keys("Este é um teste automatizado de preenchimento de formulário para o site Americanas.")

submit_button = driver.find_element(By.CSS_SELECTOR, "button[data-cy='sign-submit']")
submit_button.click()

time.sleep(5)

driver.quit()