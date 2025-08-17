from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.extra.com.br/garrafa/b")

wait = WebDriverWait(driver, 10)

checkbox_discount = wait.until(EC.element_to_be_clickable((By.ID, "id-label-Desconto-Ate-10%")))
checkbox_discount.click()

sort_select_element = wait.until(EC.element_to_be_clickable((By.ID, "sortby-select")))
sort_select = Select(sort_select_element)
sort_select.select_by_value("precoDecrescente")

filter_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Filtrar']")))
filter_button.click()

#driver.quit()