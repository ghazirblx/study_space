from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://www.youtube.com")
assert "Python" in driver.title
elem.clear()
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)
assert "" not in driver.page_source
