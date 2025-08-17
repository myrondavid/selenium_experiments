from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
# from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome()
url = "https://www.aliexpress.com/p/account-center/new-find-password.html?_addShare=no&_rightAction=https://,h&loginId=&returnUrl=https%3A%2F%2Fwww.aliexpress.com%2F&loginId=&returnUrl=https%3A%2F%2Fpt.aliexpress.com%2F%3FgatewayAdapt%3Dglo2bra"
driver.get(url)
email_input = driver.find_element(By.CLASS_NAME("comet-input"))
email_input.send_keys("teste@email.com.br")
continue_button = driver.find_element(By.XPATH("//button[./span[text()='Continuar']]"))
continue_button.click()