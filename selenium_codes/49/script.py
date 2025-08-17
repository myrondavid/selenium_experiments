from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://www.estantevirtual.com.br/busca?nsCat=Natural&q=orwel&searchField=titulo-autor")
driver.find_element(By.ID, "novo").click()
select_element = driver.find_element(By.CLASS_NAME, "select")
select = Select(select_element)
select.select_by_value("lowest-first")
time.sleep(3)
driver.quit()