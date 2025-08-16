
from ..utilities.selenium_helper import SeleniumHelper
from ..utilities.request_helper import RequestsHelper

class BasePageApi:
    def __init__(self, driver):
        # self.driver = driver
        self.selenium_helper = SeleniumHelper(driver)
        self.request_helper = RequestsHelper()
