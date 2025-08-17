from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.mercadolivre.com.br/samsung-galaxy-a05s-128gb-dual-sim-tela-infinita-de-67-cor-prata-6gb-ram/p/MLB37699141?pdp_filters=item_id:MLB4019476025#wid=MLB4019476025&sid=search&is_advertising=true&searchVariation=MLB37699141&backend_model=search-backend&position=1&search_layout=stack&type=pad&tracking_id=8733baff-01b3-46da-9c2e-42d3d777ac3b&is_advertising=true&ad_domain=VQCATCORE_LST&ad_position=1&ad_click_id=NWI4Mjc1ZmMtZTk4Zi00ZmVkLWJkMjktYTllOWE0NTE2NmZk")

wait = WebDriverWait(driver, 10)
add_to_cart_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@formaction='https://www.mercadolivre.com.br/p/MLB4019476025/add-to-cart' and .//span[text()='Adicionar ao carrinho']]")))
add_to_cart_button.click()

driver.quit()