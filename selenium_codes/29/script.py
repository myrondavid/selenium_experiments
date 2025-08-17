from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://www.buscape.com.br/celular/smartphone-samsung-galaxy-s24-plus-5g-256gb-camera-tripla?_lc=211")
time.sleep(3)
try:
    agree_button = driver.find_element(By.CSS_SELECTOR, "button.PrivacyPolicy_Button__1RxwB")
    if agree_button.is_displayed():
        agree_button.click()
        time.sleep(2)
except:
    pass
sorter_element = driver.find_element(By.ID, "qa_buscape_prod_sorter")
select = Select(sorter_element)
select.select_by_value("prod_product_offers_by_total_parceled_value_asc")
time.sleep(5)
driver.quit()