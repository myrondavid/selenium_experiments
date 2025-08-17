from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
import time

dummy_file_path = "dummy_resume.txt"
with open(dummy_file_path, "w") as f:
    f.write("This is dummy content.")

driver = webdriver.Chrome()
driver.get("https://www.metacareers.com/resume/?req=a1KDp00000E2ZGwMAN")
time.sleep(3)

driver.find_element(By.ID, "669782316875099").click()
# driver.find_element(By.ID, "remoteGeoCountryPreferences").send_keys("Canada")
driver.find_element(By.ID, "js_c").send_keys(os.path.abspath(dummy_file_path))
driver.find_element(By.NAME, "candidateName").send_keys("Jane Doe")
driver.find_element(By.XPATH, "//input[@placeholder='Location']").send_keys("Vancouver, BC")
driver.find_element(By.NAME, "candidateEmail").send_keys("jane.doe@example.com")
driver.find_element(By.NAME, "candidatePhone").send_keys("987-654-3210")
driver.find_element(By.NAME, "urls[0]").send_keys("https://github.com/janedoe")
driver.find_element(By.NAME, "candidatePortalPassword").send_keys("AnotherStrongPassword!")

time.sleep(5)
driver.quit()
os.remove(dummy_file_path)