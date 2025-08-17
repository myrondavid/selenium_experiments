from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

# driver_path = 'path/to/chromedriver'
# service = Service(driver_path)
driver = webdriver.Chrome()

driver.get('https://www.estadao.com.br/')

manchete_principal = driver.find_element(By.XPATH, "//a[@title='Trump anuncia tarifas de 30% para produtos do México e da União Europeia' and .//h2[@class='headline']]")
manchete_principal.click()

# The browser will navigate to the headline page.
# Add further actions here if needed, e.g., driver.quit()