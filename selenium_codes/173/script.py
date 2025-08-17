from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.drogasil.com.br/?gad_source=1&gad_campaignid=20858690296&gclid=EAIaIQobChMI18repbOwjgMVOyZECB10GRwbEAAYASAAEgLW6vD_BwE")

try:
    accept_cookies_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "accept-recommended-btn-handler"))
    )
    accept_cookies_button.click()
    time.sleep(2)
except:
    pass

add_to_cart_buttons = WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "section[data-testid='card-link'] div[aria-label='Adicionar ao carrinho'] button[aria-label='Adicionar']"))
)

for i in range(3):
    if i < len(add_to_cart_buttons):
        driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart_buttons[i])
        time.sleep(0.5)
        add_to_cart_buttons[i].click()
        time.sleep(1)
    else:
        break

time.sleep(5)
driver.quit()