from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://www.amazon.com.br/s?k=smartphone&crid=1KFDQ57030WCJ&sprefix=smart%2Caps%2C257&ref=nb_sb_ss_ts-doa-p_2_5")
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//a[@aria-label='Aplique o filtro Amazon Prime para restringir os resultados']")))
frete_gratis_filter = driver.find_element(By.XPATH, "//a[@aria-label='Aplique o filtro Amazon Prime para restringir os resultados']")
frete_gratis_filter.click()