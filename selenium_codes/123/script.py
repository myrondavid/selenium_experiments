from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.lojasrenner.com.br/p/blusa-em-ribana-com-textura-e-botoezinhos/-/A-929186385-br.lr?sku=929186393")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, 'button.Miniature_imageButton__kx7_M.Miniature_active__VldqG').click()
time.sleep(1)
driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
driver.quit()