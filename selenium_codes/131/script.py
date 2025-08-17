from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
# Optional: Add any specific options like headless mode if needed
# chrome_options.add_argument("--headless")
# chrome_options.add_argument("--disable-gpu")
# chrome_options.add_argument("--no-sandbox")

# Replace with the path to your ChromeDriver executable if it's not in your PATH
# service = Service(executable_path='/path/to/chromedriver')
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.netshoes.com.br/auth/login")

email_input = driver.find_element(By.ID, "user")
email_input.send_keys("email@email.com")

password_input = driver.find_element(By.ID, "password")
password_input.send_keys("123456")

# The submit button is within the same form and has data-testid="submitButton"
# However, the prompt only asks to "Preencha o formulário", not to submit it.
# If submission were required, it would be:
# submit_button = driver.find_element(By.CSS_SELECTOR, "button[data-testid='submitButton']")
# submit_button.click()

# Keep the browser open for a short time to observe, then close.
# import time
# time.sleep(5)
# driver.quit()