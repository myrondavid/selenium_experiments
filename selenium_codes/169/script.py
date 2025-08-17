from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.magazineluiza.com.br/teclado-e-mouse-sem-fio-dell-km3322w-usb-abnt2-preto-580-bbbb/p/ac960e1ahf/in/kitm/?seller_id=kabum")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//button[@data-testid='bagButton']//label[text()='Adicionar à Sacola']")))
add_to_cart_button = driver.find_element(By.XPATH, "//button[@data-testid='bagButton']//label[text()='Adicionar à Sacola']")
add_to_cart_button.click()
driver.quit()