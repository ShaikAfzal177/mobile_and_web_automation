from ...tests.test_mobile_base import TestMobileBase

class TestLoginPage(TestMobileBase):

    def test_teacher_app_login_and_navigate_to_home(self):
        self.teacher_login_page.allow_notification_if_prompted()
        self.teacher_login_page.enter_mobile_number(self.config.get_mobile_number(env="STAGE"))
        self.teacher_login_page.enter_otp(self.config.get_otp(env="STAGE"))
        self.teacher_login_page.wait_for_and_click_tara_next()
        self.teacher_login_page.open_mode_access_settings()
        self.teacher_login_page.enable_mode_access_toggle()
        self.teacher_login_page.confirm_audio_test()
        self.teacher_login_page.allow_media_permissions()
        assert self.teacher_login_page.is_personalized_screen_displayed()
        self.teacher_login_page.click_next_to_home()
        assert self.teacher_login_page.is_home_page_loaded()
