import helpers
from selenium import webdriver
from selenium.webdriver import DesiredCapabilities


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # do not modify - we need additional logging enabled in order to retrieve phone confirmation code
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome(desired_capabilities=capabilities)

        # Move the URL check here
        if not helpers.is_url_reachable("https://cnt-4c27f27a-a780-4929-a40b-84cc8d615c84.containerhub.tripleten-services.com"):
            raise Exception("Urban Routes URL is not reachable!")

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
