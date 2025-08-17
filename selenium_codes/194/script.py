from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options



driver = webdriver.Chrome()
driver.get("https://www.instagram.com")

login_button = driver.find_element(By.XPATH, "//button[@type='submit']/div[text()='Entrar']")
login_button.click()

driver.quit()