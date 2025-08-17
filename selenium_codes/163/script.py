from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.vivareal.com.br/imovel/apartamento-2-quartos-centro-bairros-ananindeua-com-garagem-50m2-venda-RS220000-id-2815031225/?source=showcase%2Chome")
favorite_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="favorite-button"]'))
)
favorite_button.click()
driver.quit()