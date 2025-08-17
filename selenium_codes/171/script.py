from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service(executable_path="chromedriver")

driver = webdriver.Chrome()

url = "https://www.paguemenos.com.br/fraldas-em-promoco?utm_term=PM_Dig_Site_Banner-site_HERO-FRALDAS-PROMOCAO-07-07_Misto_Misto_AON_fundo_DIGPM&utmi_cp=PM_Dig_Site_Banner-site_HERO-FRALDAS-PROMOCAO-07-07_Misto_Misto_AON_fundo_DIGPM&utmi_p=Dig_HERO-FRALDAS-PROMOCAO-07-07"
driver.get(url)

WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "paguemenos-product-card-0-x-addToCart"))
)

add_to_cart_buttons = driver.find_elements(By.CLASS_NAME, "paguemenos-product-card-0-x-addToCart")

if len(add_to_cart_buttons) >= 1:
    add_to_cart_buttons[0].click()
    time.sleep(2)

if len(add_to_cart_buttons) >= 2:
    add_to_cart_buttons[1].click()
    time.sleep(2)

driver.quit()