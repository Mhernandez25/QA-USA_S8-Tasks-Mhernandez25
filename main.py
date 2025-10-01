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
        if not helpers.is_url_reachable(" https://cnt-211f40ba-d8e0-4c5e-a2cf-5a14e2b8909b.containerhub.tripleten-services.com"):
            raise Exception("Urban Routes URL is not reachable!")

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
