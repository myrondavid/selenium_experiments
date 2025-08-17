from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.pontofrio.com.br/smartphone-jovi-v50-5g-vermelho-ancora-512gb-12gb-ram-snapdragon-7-gen3-tela-6-77-amoled-120hz-camera-dupla-50mp-android-15-e-ip69/p/55069230")
favorite_button = driver.find_element(By.CSS_SELECTOR, '[data-testid="favorite-button"]')
favorite_button.click()
driver.quit()