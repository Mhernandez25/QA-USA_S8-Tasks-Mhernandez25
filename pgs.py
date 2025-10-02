from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class UrbanRoutesPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    # ---------------- Locators ---------------- #
    FROM_INPUT = (By.ID, "from")       # example, check actual HTML
    TO_INPUT = (By.ID, "to")
    CALL_TAXI_BUTTON = (By.CLASS_NAME, "button.round")
    SUPPORTIVE_PLAN = (By.XPATH, "//div[contains(@class,'tcard') and text()='Supportive']")
    PHONE_INPUT = (By.ID, "phone")
    COMMENT_INPUT = (By.ID, "comment")
    PAYMENT_METHOD_BUTTON = (By.XPATH, "//button[contains(@class,'payment')]")
    ADD_CARD_BUTTON = (By.XPATH, "//button[text()='Add card']")
    BLANKET_CHECKBOX = (By.ID, "blanket")
    ICECREAM_PLUS_BUTTON = (By.XPATH, "//button[@aria-label='Add ice cream']")
    ORDER_BUTTON = (By.ID, "order")
    SEARCH_MODAL = (By.ID, "searchModal")   # check actual HTML

    # ---------------- Methods ---------------- #
    def set_from(self, text: str):
        self.driver.find_element(*self.FROM_INPUT).send_keys(text)

    def set_to(self, text: str):
        self.driver.find_element(*self.TO_INPUT).send_keys(text)

    def call_taxi(self):
        self.driver.find_element(*self.CALL_TAXI_BUTTON).click()

    def select_supportive_plan(self):
        self.driver.find_element(*self.SUPPORTIVE_PLAN).click()

    def enter_phone(self, phone: str):
        self.driver.find_element(*self.PHONE_INPUT).send_keys(phone)

    def add_comment(self, text: str):
        self.driver.find_element(*self.COMMENT_INPUT).send_keys(text)

    def open_payment_method(self):
        self.driver.find_element(*self.PAYMENT_METHOD_BUTTON).click()

    def add_card(self, card_number: str, code: str):
        self.driver.find_element(*self.ADD_CARD_BUTTON).click()
        # fill fields (check HTML IDs for card + code)
        self.driver.find_element(By.ID, "number").send_keys(card_number)
        self.driver.find_element(By.ID, "code").send_keys(code)

    def toggle_blanket(self):
        self.driver.find_element(*self.BLANKET_CHECKBOX).click()

    def add_icecreams(self, count: int):
        for _ in range(count):
            self.driver.find_element(*self.ICECREAM_PLUS_BUTTON).click()

    def confirm_order(self):
        self.driver.find_element(*self.ORDER_BUTTON).click()

    def is_car_search_modal_displayed(self) -> bool:
        return self.driver.find_element(*self.SEARCH_MODAL).is_displayed()
import helpers
from pages import UrbanRoutesPage
from selenium import webdriver
from selenium.webdriver import DesiredCapabilities


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome(desired_capabilities=capabilities)
        if not helpers.is_url_reachable("https://urban-routes.tripleten-services.com/"):
            raise Exception("URL not reachable")
        cls.page = UrbanRoutesPage(cls.driver)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

    def test_set_addresses(self):
        self.page.set_from("Central Park")
        self.page.set_to("Times Square")
        self.page.call_taxi()
        # Add assertions

    def test_select_supportive_plan(self):
        self.page.set_from("Central Park")
        self.page.set_to("Times Square")
        self.page.call_taxi()
        self.page.select_supportive_plan()
        # Example assertion: verify element active
        assert "active" in self.page.driver.find_element(*self.page.SUPPORTIVE_PLAN).get_attribute("class")
