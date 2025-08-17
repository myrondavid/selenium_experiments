from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# chrome_options = Options()
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome()
driver.get("https://www.climatempo.com.br/previsao-do-tempo/15-dias/cidade/8/maceio-al")
time.sleep(3)

graficos_button = driver.find_element(By.ID, "bt_visualizar_comparativo_15_dias")
graficos_button.click()
time.sleep(2)

driver.quit()