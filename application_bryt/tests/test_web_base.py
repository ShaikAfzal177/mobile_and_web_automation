import pytest
from ..config.config_reader_web import ConfigReaderWeb
from ..pageobject.api.product_api import ProductAPI
from ..utilities.selenium_helper import SeleniumHelper
from ..utilities.appium_helper import AppiumHelper
from ..pageobject.web.webadmin_login_page import AdminLoginPage

@pytest.mark.usefixtures("setup")
class TestWebBase:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.config_reader = ConfigReaderWeb()
        self.product_api = ProductAPI()
        self.selenium_helper = SeleniumHelper(self.driver)
        self.appium_helper = AppiumHelper(self.driver)
        self.admin_login_page = AdminLoginPage(self.driver)

