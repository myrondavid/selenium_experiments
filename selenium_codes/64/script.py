from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.letras.mus.br")
most_accessed_song_link = driver.find_element(By.XPATH, "//a[./b and ./span]")
most_accessed_song_link.click()
driver.quit()