from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.reclameaqui.com.br/empresa/mercado-livre/#problem-types")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "brandpage_botao_share")))
compartilhar_button = driver.find_element(By.ID, "brandpage_botao_share")
compartilhar_button.click()
time.sleep(1)
compartilhar_button.click()
driver.quit()