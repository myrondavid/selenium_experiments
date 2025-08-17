from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://al.olx.com.br/alagoas/autos-e-pecas/carros-vans-e-utilitarios/uno-96-4-porta-1-0-1417815224?rec=u&lis=homefeed%7CNA%7Ctrending_searches_region_82_p0%3AST%3Auno%7C0")
wait = WebDriverWait(driver, 10)
share_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Compartilhar anúncio']")))
share_button.click()
copy_link_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Copiar link')]")))
copy_link_button.click()