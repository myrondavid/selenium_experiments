from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.americanas.com.br/celulares-e-smartphones?chave=pfm_hm_tt_1_0_celulares")
driver.maximize_window()
time.sleep(3)

try:
    close_button = driver.find_element(By.CSS_SELECTOR, ".RegionModal_Close__YIXPX")
    close_button.click()
    time.sleep(1)
except:
    pass

smartphone_checkbox = driver.find_element(By.ID, "fs-filter-Categoria-Smartphone")
smartphone_checkbox.click()
time.sleep(3)

ram_12gb_checkbox = driver.find_element(By.ID, "fs-filter-Memória RAM-12 gb")
ram_12gb_checkbox.click()
time.sleep(5)

driver.quit()