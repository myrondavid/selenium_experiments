from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

driver = webdriver.Chrome()
driver.get("https://suamusica.com.br/milsinhotoquedez/milsinho-toquedez-na-maxima-in-vaquejada-junho-2025")

try:
    close_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "styles_closeButton__TFN4Z"))
    )
    close_button.click()
except (TimeoutException, NoSuchElementException):
    pass

driver.quit()