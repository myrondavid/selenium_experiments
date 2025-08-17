from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://br.pinterest.com/pin/637400153534330208/")
save_button_xpath = "//a[@href='https://br.pinterest.com/pin/637400153534330208/repin/']//button[./div/div[text()='Salvar']]"
save_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, save_button_xpath))
)
save_button.click()
driver.quit()