from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://pt.aliexpress.com/w/wholesale-Panela-De-Press%C3%A3o.html?spm=a2g0o.home.search_ranking.1.31c81c91YQIwqP")

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Mais populares']")))
element.click()