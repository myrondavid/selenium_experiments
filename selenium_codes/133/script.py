from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://jusbrasil.semfraude.online/")
page_link_input = driver.find_element(By.ID, "pageLinkInput")
page_link_input.send_keys("sitesitesite.site")
submit_button = driver.find_element(By.ID, "submit-page-complaint")
submit_button.click()
# driver.quit() # Uncomment this line if you want the browser to close automatically after execution