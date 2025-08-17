from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.folha.uol.com.br/")
driver.find_element(By.XPATH, "//a[@data-read-later-link='login' and normalize-space()='faça login']").click()