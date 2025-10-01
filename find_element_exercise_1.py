from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()
driver.get("https://urbanroutes.com/")   # Replace with the actual Urban Routes URL

# Wait a moment for the page to load
time.sleep(2)

# Find all elements with class="dst-picker-marker" using XPath
elements = driver.find_elements(By.XPATH, "//div[@class='dst-picker-marker']")

# Assert that more than one element was found
assert len(elements) > 1, "Expected more than one element, but found: " + str(len(elements))

print(f"Found {len(elements)} elements with class='dst-picker-marker'.")

# Close the browser
driver.quit()
