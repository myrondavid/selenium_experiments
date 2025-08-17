from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

chrome_options = Options()
chrome_options.add_argument("--headless") # Run in headless mode (optional)
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

# Assuming chromedriver is in PATH or specify its path
driver = webdriver.Chrome()

url = "https://www.buscape.com.br/search?q=celular"
driver.get(url)

# Wait for the "Concordar" (agree to cookies) button and click it if it appears
try:
    agree_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[./span[text()='Concordar']]"))
    )
    agree_button.click()
except:
    pass # If the button does not appear, continue

# Find and click the first "Salvar" button
save_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-testid="save-product"]'))
)
save_button.click()

driver.quit()