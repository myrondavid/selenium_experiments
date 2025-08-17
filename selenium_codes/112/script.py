from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

service = Service('path/to/chromedriver') 

driver = webdriver.Chrome()

url = "https://www.estantevirtual.com.br/?gad_source=1&gad_campaignid=20955474913&gclid=EAIaIQobChMIvMPphcKrjgMVzWdIAB1-gTBREAAYASAAEgLA2vD_BwE"
driver.get(url)

driver.quit()