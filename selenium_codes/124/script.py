from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.magazineluiza.com.br/kit-teclado-e-mouse-sem-fio-dell-km3322w/p/237576800/in/kitm/?ads=patrocinado&seller_id=magazineluiza")
try:
    calcular_frete_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Calcular frete e prazo')] | //a[contains(., 'Calcular frete e prazo')]"))
    )
    calcular_frete_button.click()
except:
    pass
driver.quit()