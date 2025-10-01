from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open browser
driver = webdriver.Chrome()
driver.get("https://cnt-7d26cd58-361a-45ec-ae3f-c978d4343740.containerhub.tripleten-services.com")   # Replace with actual Urban Routes URL

# Wait for page load
time.sleep(2)

# Step 1: Fill in the "From" and "To" fields
driver.find_element(By.ID, "from").send_keys("East 2nd Street, 601")
driver.find_element(By.ID, "to").send_keys("1300 1st St")

# Step 2: Click the "Call a taxi" button
driver.find_element(By.XPATH, "//button[@class='button round']").click()

# Step 3: Wait up to 3 seconds until the comment field is visible
comment_field = WebDriverWait(driver, 3).until(
    EC.visibility_of_element_located((By.ID, "comment"))
)

# Step 4: Write a comment for the driver
expected_comment = "Please call me when you arrive."
comment_field.send_keys(expected_comment)

# Step 5: Verify that the comment was entered correctly
assert driver.find_element(By.ID, "comment").get_attribute("value") == expected_comment, \
    "Comment text does not match expected!"

print("Test passed: Comment entered and verified successfully.")

# Close browser
driver.quit()
