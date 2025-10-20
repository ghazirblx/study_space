from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

try:
    # Open YouTube
    driver.get("https://www.youtube.com/")
    driver.maximize_window()

    # Wait for search box to appear
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "search_query"))
    )

    # Find search box and type channel name
    search_box = driver.find_element(By.NAME, "search_query")
    search_box.clear()
    search_box.send_keys("ghazigamerz456")
    search_box.send_keys(Keys.RETURN)

    # Wait for search results to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "contents"))
    )

    time.sleep(2)  # small delay to let YouTube load results fully

    # Try to locate the channel element
    channels = driver.find_elements(By.XPATH, "//a[@href and contains(@href, '/@')]")
    for ch in channels:
        channel_name = ch.text.strip().lower()
        if "ghazigamerz456" in channel_name:
            print("✅ Channel found:", ch.text)
            print("🔗 Channel URL:", ch.get_attribute("href"))
            ch.click()
            break
    else:
        print("❌ Channel not found in search results.")

    time.sleep(5)

finally:
    driver.quit()
