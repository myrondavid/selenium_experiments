from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome(service=Service())
driver.get("https://www.linkedin.com")
driver.find_element(By.XPATH, "//a[@data-tracking-control-name='homepage-basic_talent-finder-cta']").click()