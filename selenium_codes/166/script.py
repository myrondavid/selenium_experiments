from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
# chrome_options.add_argument("--headless")
service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get("https://www.reclameaqui.com.br/empresa/multi-ar-ar-condicionado/")
complain_button = driver.find_element(By.ID, "btn_reclamar_hero")
complain_button.click()
driver.quit()