from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.folha.uol.com.br/")

try:
    consent_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Sim, aceito']"))
    )
    consent_button.click()
except:
    pass

main_headline_partial_text = "Crise do tarifaço abala plano presidencial de Tarcísio"

share_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, f"//button[contains(@class, 'c-headline__action') and .//span[contains(text(), '{main_headline_partial_text}')]]"))
)

save_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, f"//button[contains(@class, 'c-headline__action') and .//span[contains(text(), '{main_headline_partial_text}')]]/following-sibling::button[2]"))
)

save_button.click()