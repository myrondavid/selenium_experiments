from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.jusbrasil.com.br")
time.sleep(2)
sobre_nos_link = driver.find_element(By.LINK_TEXT, "Sobre nós")
sobre_nos_link.click()
time.sleep(5)
driver.quit()