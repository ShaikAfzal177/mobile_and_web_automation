import pytest
from ..config.config_reader_moblie import ConfigReaderMobile
from ..pageobject.mobile.school_login_page import SchoolLoginPage
from ..pageobject.mobile.teacher_login_page import TeacherLoginPage
from ..utilities.appium_helper import AppiumHelper
from ..utilities.selenium_helper import SeleniumHelper

@pytest.mark.usefixtures("driver")
class TestMobileBase:

    @pytest.fixture(autouse=True)
    def setup_mobile_env(self, driver):
        self.driver = driver
        self.config = ConfigReaderMobile()
        self.appium_helper = AppiumHelper(self.driver)
        self.selenium_helper = SeleniumHelper(self.driver)
        self.school_login_page = SchoolLoginPage(self.driver)
        self.teacher_login_page=TeacherLoginPage(self.driver)