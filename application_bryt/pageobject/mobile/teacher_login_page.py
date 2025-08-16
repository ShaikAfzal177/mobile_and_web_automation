import time
from appium.webdriver.common.appiumby import AppiumBy
from ...pageobject.base_page_mobile import BasePageMobile

class TeacherLoginPage(BasePageMobile):

    notification_allow_btn = "com.android.permissioncontroller:id/permission_allow_button"
    mobile_input ="//android.widget.EditText"
    continue_btn = "//android.widget.Button[@content-desc='Continue']"
    otp_field = "//android.widget.EditText"
    tara_next_btn = "//android.widget.Button[contains(@content-desc, 'Next')]"
    open_settings_btn = "//android.widget.Button[@content-desc='Open Settings']"
    mode_access_app_entry_text = "//android.widget.TextView[@resource-id='android:id/title' and @text='Bryt Teacher']"
    toggle_switch_id = "com.android.settings:id/switchWidget"
    allow_btn_popup_id = "android:id/button1"
    back_btn = "//android.widget.ImageButton[@content-desc='Navigate up']"
    audio_icon = "//android.widget.FrameLayout[@resource-id='android:id/content']/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[6]"
    audio_yes_btn_ui = 'new UiSelector().description("Yes")'
    audio_yes_view_ui = "new UiSelector().className(\'android.view.View\').instance(6)"
    media_permission_btn_id = "com.android.permissioncontroller:id/permission_allow_foreground_only_button"
    personalize_screen = "//android.view.View[@content-desc=\"Personalise your account\"]"
    next_btn_home = "//android.widget.Button[@content-desc='Next']"
    home_screen_check = "//android.view.View[@content-desc='Prepare for Class']"


    def allow_notification_if_prompted(self):
        self.appium_helper.verify_element_and_click(locator=self.notification_allow_btn, by=AppiumBy.ID)

    def enter_mobile_number(self, mobile):
        self.appium_helper.verify_element_and_click(locator=self.mobile_input, by=AppiumBy.XPATH)
        self.appium_helper.user_input_text(locator=self.mobile_input, by=AppiumBy.XPATH, text=mobile)
        self.appium_helper.verify_element_and_click(self.continue_btn)
        time.sleep(15)

    def enter_otp(self, otp):
        self.appium_helper.verify_element_and_click(self.otp_field)
        self.appium_helper.user_input_text(self.otp_field, otp)

    def wait_for_and_click_tara_next(self):
        self.appium_helper.verify_element_and_click(self.tara_next_btn)

    def open_mode_access_settings(self):
        self.appium_helper.verify_element_and_click(self.open_settings_btn)

    def enable_mode_access_toggle(self):
        self.appium_helper.is_element_present(self.mode_access_app_entry_text)
        self.appium_helper.scroll_using_text(visible_text="Bryt Teacher")
        self.appium_helper.verify_element_and_click(self.toggle_switch_id, by=AppiumBy.ID)
        self.appium_helper.verify_element_and_click(self.allow_btn_popup_id, by=AppiumBy.ID)
        self.appium_helper.user_clicks(self.back_btn)
        self.appium_helper.user_clicks(self.back_btn)

    def confirm_audio_test(self):
        self.appium_helper.verify_element_and_click(self.audio_icon)
        self.appium_helper.user_clicks(self.audio_yes_btn_ui, by=AppiumBy.ANDROID_UIAUTOMATOR)

    def allow_media_permissions(self):
        self.appium_helper.verify_element_and_click(self.media_permission_btn_id, by=AppiumBy.ID)

    def is_personalized_screen_displayed(self):
        self.appium_helper. is_element_present(self.personalize_screen)
        return True

    def click_next_to_home(self):
        self.appium_helper.user_clicks(self.next_btn_home)

    def is_home_page_loaded(self):
        try:
            self.appium_helper.is_element_present(self.home_screen_check)
            return True
        except:
            return False