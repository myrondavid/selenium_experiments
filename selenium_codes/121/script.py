from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.letras.mus.br/alex-warren/ordinary/")

add_to_playlist_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[span[text()='Adicionar à playlist']]"))
)
add_to_playlist_button.click()

close_modal_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "js-contextualPlanModal-close"))
)
close_modal_button.click()

driver.quit()