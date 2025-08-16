import time

from ...tests.test_mobile_base import TestMobileBase

class TestLoginPage(TestMobileBase):

    def test_school_app_login_and_navigate_to_school(self):
        self.school_login_page.allow_notification_if_prompted()
        self.school_login_page.enter_mobile_number(self.config.get_mobile_number())
        self.school_login_page.enter_otp(self.config.get_otp())
        assert self.school_login_page.is_review_profile_screen_displayed()
        self.school_login_page.click_continue_to_home()
        assert self.school_login_page.is_home_page_loaded()
