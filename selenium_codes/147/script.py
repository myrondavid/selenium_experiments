from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://suamusica.com.br/sobre/contato")

wait = WebDriverWait(driver, 20)

wait.until(EC.presence_of_element_located((By.ID, "inputFullName"))).send_keys("Teste de preenchimento")
wait.until(EC.presence_of_element_located((By.ID, "inputEmail"))).send_keys("Teste de preenchimento")
wait.until(EC.presence_of_element_located((By.ID, "inputCity"))).send_keys("Teste de preenchimento")
wait.until(EC.presence_of_element_located((By.ID, "inputSubject"))).send_keys("Teste de preenchimento")
wait.until(EC.presence_of_element_located((By.ID, "inputMessage"))).send_keys("Teste de preenchimento")

recaptcha_iframe = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[title='reCAPTCHA']")))
driver.switch_to.frame(recaptcha_iframe)

wait.until(EC.element_to_be_clickable((By.ID, "recaptcha-anchor"))).click()

time.sleep(5)

driver.switch_to.default_content()