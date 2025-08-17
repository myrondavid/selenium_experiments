from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.olx.com.br/autos-e-pecas/carros-vans-e-utilitarios/estado-al?lis=home_body_search_bar_2020")
driver.maximize_window()
time.sleep(3)
try:
    cambio_automatico = driver.find_element(By.XPATH, "//p[text()='Automático']/ancestor::label/input[@type='checkbox']")
    driver.execute_script("arguments[0].scrollIntoView(true);", cambio_automatico)
    time.sleep(1)
    cambio_automatico.click()
    time.sleep(3)

    combustivel_gasolina = driver.find_element(By.XPATH, "//p[text()='Gasolina']/ancestor::label/input[@type='checkbox']")
    driver.execute_script("arguments[0].scrollIntoView(true);", combustivel_gasolina)
    time.sleep(1)
    combustivel_gasolina.click()
    time.sleep(5)
finally:
    driver.quit()