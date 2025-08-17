from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.casasbahia.com.br/smartphone-jovi-v50-5g-preto-acetinado-512gb-12gb-ram-snapdragon-7-gen3-tela-6-77-amoled-120hz-camera-dupla-50mp-android-15-e-ip69/p/55069231?utm_source=gp_branding&utm_medium=cpc&utm_campaign=cb_all_gg_brand_exata")
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "buy-button"))).click()
driver.quit()