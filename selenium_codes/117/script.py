from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.estadao.com.br/politica/donald-trump-diz-que-brasil-esta-fazendo-coisa-terrivel-com-jair-bolsonaro-nprp/")
time.sleep(10)
element = driver.find_element(By.LINK_TEXT, "Ver todos os planos")
element.click()
time.sleep(5)
driver.quit()