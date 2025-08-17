from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://suamusica.com.br/categorias/forro")

select_element = driver.find_element(By.TAG_NAME, "select")
select = Select(select_element)
select.select_by_value("plays")

driver.quit()