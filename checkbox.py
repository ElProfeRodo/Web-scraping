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

driver.get('https://the-internet.herokuapp.com/checkboxes')

sleep(2)

check1 = driver.find_element(By.XPATH, '//input[@type="checkbox"][1]')

if not check1.is_selected():
    check1.click()
