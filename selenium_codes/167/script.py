from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.linkedin.com/jobs/search?trk=guest_homepage-basic_guest_nav_menu_jobs&position=1&pageNum=0")
save_button = driver.find_element(By.XPATH, "//button[.//span[contains(@class, 'a11y-text') and contains(text(), 'Salvar Desenvolvedor de back end na Colégio Integral')]]")
save_button.click()
driver.quit()