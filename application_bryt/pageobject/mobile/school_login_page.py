import time

from appium.webdriver.common.appiumby import AppiumBy
from ...pageobject.base_page_mobile import BasePageMobile

class SchoolLoginPage(BasePageMobile):

    allow_notification_btn = "com.android.permissioncontroller:id/permission_allow_button"
    mobile_input = "//android.widget.EditText"
    continue_button = "//android.widget.Button[@content-desc='Continue']"
    otp_field = "//android.widget.EditText"
    review_profile_text = "Review Profile Details"
    home_page_label = "//android.view.View[@content-desc='Afzal School']"

    def allow_notification_if_prompted(self):
        self.appium_helper.verify_element_and_click(self.allow_notification_btn, by=AppiumBy.ID)

    def enter_mobile_number(self, mobile):
        self.appium_helper.verify_element_and_click(self.mobile_input)
        self.appium_helper.user_input_text(self.mobile_input, mobile)
        self.appium_helper.verify_element_and_click(self.continue_button)
        time.sleep(5)

    def enter_otp(self, otp):
        self.appium_helper.verify_element_and_click(self.otp_field)
        self.appium_helper.user_input_text(self.otp_field, otp)

    def is_review_profile_screen_displayed(self):
        self.appium_helper.is_element_present(locator=self.review_profile_text, by=AppiumBy.ACCESSIBILITY_ID)
        return True

    def click_continue_to_home(self):
        self.appium_helper.verify_element_and_click(locator=self.continue_button)

    def is_home_page_loaded(self, data='Afzal School'):
        return self.appium_helper.is_element_present(locator=f"//android.view.View[@content-desc={data}]")
