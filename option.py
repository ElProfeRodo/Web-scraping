from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

opts = Options()
opts.add_experimental_option('excludeSwitches', ['enable-automation'])
opts.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

driver.get('https://the-internet.herokuapp.com/dropdown')

select_element = driver.find_element(By.ID, 'dropdown')
print(select_element.text)

dropdown = Select(select_element)

sleep(2)
dropdown.select_by_value('1')

sleep(2)
dropdown.select_by_index(2)

sleep(2)
dropdown.select_by_visible_text('Option 1')