from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()
driver.get("https://cnt-befaae68-df23-4023-b374-e1dc6aa9bd80.containerhub.tripleten-services.com")   # Replace with actual Urban Routes URL

# Wait for page load
time.sleep(2)

# Fill in the "From" and "To" fields
driver.find_element(By.ID, "from").send_keys("East 2nd Street, 601")
driver.find_element(By.ID, "to").send_keys("1300 1st St")

# Wait a little for the modes to update
time.sleep(2)

# Find the active mode and get its text
active_mode = driver.find_element(By.XPATH, "//div[@class='mode active']")
mode_text = active_mode.text

# Assert that the active mode is "Fastest"
assert mode_text == "Fastest", f"Expected 'Fastest' but got '{mode_text}'"

print("Test passed: 'Fastest' mode is selected by default.")

# Close the browser
driver.quit()
