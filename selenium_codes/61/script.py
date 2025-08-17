from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
# from webdriver_manager.chrome import ChromeDriverManager
import time

driver = None
try:
    # driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver = webdriver.Chrome()
    driver.get("https://www.americanas.com.br/")
    time.sleep(3)

    moveis_link = driver.find_element(By.LINK_TEXT, "móveis")
    moveis_link.click()
    time.sleep(3)

    sofa_link = driver.find_element(By.LINK_TEXT, "sofá")
    sofa_link.click()
    time.sleep(3)

except Exception:
    pass
finally:
    if driver:
        driver.quit()