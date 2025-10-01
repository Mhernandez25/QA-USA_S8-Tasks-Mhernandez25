import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://urban-routes.tripleten-services.com/")  # replace SERVER URL

# Pause execution for 2 seconds to allow the page to load fully
time.sleep(2)

# Find the FROM field and fill it in
from_field = driver.find_element(By.ID, "from")
from_field.send_keys("Times Square")

# Find the TO field and fill it in
to_field = driver.find_element(By.ID, "to")
to_field.send_keys("Central Park")

time.sleep(2)

# Find the "Call a taxi" button and click on it
call_button = driver.find_element(By.ID, "call-taxi")
call_button.click()

# Add an explicit wait for the comment field to load
comment_field = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "comment"))
)

# Write a comment to the driver
comment_field.send_keys("Please hurry, I’m late!")

time.sleep(2)

# Check that your comment is what you expect it to be
assert comment_field.get_attribute("value") == "Please hurry, I’m late!"

driver.quit()
