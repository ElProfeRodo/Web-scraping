from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

opts = Options()
opts.add_experimental_option('excludeSwitches', ['enable-automation'])
opts.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

driver.get('https://the-internet.herokuapp.com/login')

username = driver.find_element(By.ID, 'username')
password = driver.find_element(By.ID, 'password')
button = driver.find_element(By.XPATH, '//button[@type="submit"]')

username.send_keys('tomsmith')
password.send_keys('SuperSecretPassword!')
button.click()

sleep(10)

driver.quit()