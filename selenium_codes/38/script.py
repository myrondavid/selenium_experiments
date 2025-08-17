from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.jusbrasil.com.br/busca?q=brasil")

wait = WebDriverWait(driver, 10)
jurisprudencia_filter = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Jurisprudência")))
jurisprudencia_filter.click()