from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

driver_service = Service(executable_path="path/to/chromedriver")
driver = webdriver.Chrome()
driver.get("https://www.reclameaqui.com.br/")
element = driver.find_element(By.XPATH, "//span[text()='03']/ancestor::a[@data-testid='listing-ranking']")
element.click()
driver.quit()