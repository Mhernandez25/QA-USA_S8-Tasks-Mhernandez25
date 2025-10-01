from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()
driver.get("https://cnt-9a99fc97-b79c-4e27-84b1-b0c23a593de7.containerhub.tripleten-services.com")   # Replace with actual Urban Routes URL

# Wait for page load
time.sleep(2)

# Locate the clear button for "From" field and click it (single statement)
driver.find_element(By.XPATH, "//button[@class='close-button input-close-button']").click()

# Pause briefly so you can see the error message before browser closes
time.sleep(2)

# Close browser
driver.quit()
