from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/b/?ie=UTF8&node=2102313011&ref_=ods_gw_eng_fallback_d_h1_xpl_xpl_050122&pd_rd_w=Gl6ro&content-id=amzn1.sym.e4604e79-d832-4db0-935e-170c8850449e&pf_rd_p=e4604e79-d832-4db0-935e-170c8850449e&pf_rd_r=Y8GWZ9DFBWW0TDN0Q47Z&pd_rd_wg=tNFoF&pd_rd_r=2ce06757-82cc-4b62-ad3a-91c933e2a268")
driver.find_element(By.XPATH, "//*[contains(text(),'Continuar')]").click()
driver.quit()