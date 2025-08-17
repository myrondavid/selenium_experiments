from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
url = "https://www.netshoes.com.br/p/tenis-asics-gelnagoya-st-feminino-bege+rosa-2FW-2647-230"
driver.get(url)

wait = WebDriverWait(driver, 10)
wishlist_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "action-buttons-main__wishlist")))
wishlist_button.click()

driver.quit()