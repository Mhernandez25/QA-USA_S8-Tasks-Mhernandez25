from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()
driver.get("https://urbanroutes.com/")   # Replace with actual Urban Routes URL

# Wait for page load
time.sleep(2)

# Find "From" and "To" input fields
from_field = driver.find_element(By.ID, "from")
to_field = driver.find_element(By.ID, "to")

# Get the placeholder attributes
from_placeholder = from_field.get_attribute("placeholder")
to_placeholder = to_field.get_attribute("placeholder")

# Assert placeholders are correct
assert from_placeholder == "East 2nd Street, 601", f"Expected 'East 2nd Street, 601' but got '{from_placeholder}'"
assert to_placeholder == "1300 1st St", f"Expected '1300 1st St' but got '{to_placeholder}'"

print("Placeholders match expected values.")

# Close the browser
driver.quit()
