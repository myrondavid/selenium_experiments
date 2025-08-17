from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.estantevirtual.com.br/livro/amanhecer-na-colheita-GSF-7714-000-BK")
try:
    save_edition_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Salvar Edição')]"))
    )
    save_edition_button.click()
except:
    pass
driver.quit()