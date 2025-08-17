from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service = Service(executable_path='chromedriver.exe')
driver = webdriver.Chrome()
driver.get("https://www.americanas.com.br")
driver.find_element(By.CSS_SELECTOR, 'a[title="Lista de lojas"]').click()