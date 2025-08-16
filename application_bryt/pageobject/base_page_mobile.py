from ..utilities.appium_helper import AppiumHelper
from ..utilities.selenium_helper import SeleniumHelper

class BasePageMobile:
    def __init__(self, driver):
        self.driver = driver
        self.selenium_helper = SeleniumHelper(driver)
        self.appium_helper = AppiumHelper(driver)
