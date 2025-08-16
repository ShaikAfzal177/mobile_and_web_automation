import time
from ...tests.test_web_base import TestWebBase

class TestAdminLoginPage(TestWebBase):

    def test_login_bryt_web_admin(self):
        url = self.config_reader.get_base_url()
        print("test_login_bryt_web_admin manjeet", url)
        self.admin_login_page.load(url)
        self.admin_login_page.click_bryt_account_login()

        user_name = self.config_reader.get_username()
        self.admin_login_page.enter_username(user_name)

        password = self.config_reader.get_password()
        self.admin_login_page.enter_password(password)
        time.sleep(5)

        dashboard_title = self.config_reader.get_dashboard_title()
        assert dashboard_title in self.driver.current_url
