from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("http://recordtv.r7.com/cite/")

form_element = driver.find_element(By.CLASS_NAME, "wpcf7-form")

text_inputs = form_element.find_elements(By.XPATH, ".//input[@type='text' and contains(@class, 'wpcf7-text')]")
for text_input in text_inputs:
    text_input.send_keys("Texto de teste")

textarea_field = form_element.find_element(By.TAG_NAME, "textarea")
textarea_field.send_keys("Texto de teste")

select_fields = form_element.find_elements(By.TAG_NAME, "select")
for select_field in select_fields:
    select_object = Select(select_field)
    select_object.select_by_index(1)