from ..utilities.selenium_helper import SeleniumHelper

class BasePageWeb:
    def __init__(self, driver):
        self.driver = driver
        self.selenium_helper = SeleniumHelper(driver)