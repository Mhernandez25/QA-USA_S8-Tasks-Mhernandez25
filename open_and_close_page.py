from selenium import webdriver

def test_open_urban_routes():
    # Create a new browser instance
    driver = webdriver.Chrome()

    try:
        # 1. Open the Urban Routes homepage
        driver.get("https://urban-routes.tripleten-services.com/")

        # 2. Verify that the URL contains 'tripleten-services.com'
        assert "tripleten-services.com" in driver.current_url, \
            f"URL check failed. Current URL: {driver.current_url}"

        print("✅ Test passed: URL contains 'tripleten-services.com'")

    finally:
        # 3. Close the browser
        driver.quit()

if __name__ == "__main__":
    test_open_urban_routes()

